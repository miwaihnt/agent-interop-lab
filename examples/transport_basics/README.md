# Transport basics

同じMCP ServerとToolを、in-memory、stdio、Streamable HTTPの3種類の接続方法で呼び出す最小Exampleです。

## 学習目的

- MCPのCapability定義とTransportを分離する。
- `Client(...)`の生成時と`async with client`へ入った時の違いを確認する。
- in-memoryでは同一Process内、stdioでは別Process間、Streamable HTTPではHTTP境界を越えてMCPメッセージが処理されることを確認する。
- Transportを変更しても、ServerとToolの定義を変更する必要がないことを確認する。

## 構成

```text
transport_basics/
├── README.md
├── server.py
├── in_memory_client.py
├── stdio_client.py
├── http_server.py
└── http_client.py
```

- `server.py`: `add` Tool、固定Resource、Resource Templateを持つ共通Server
- `in_memory_client.py`: Serverオブジェクトを`Client`へ直接渡すClient
- `stdio_client.py`: ServerをSubprocessとして起動するClient
- `http_server.py`: 共通ServerをStreamable HTTPで配信する起動Entry point
- `http_client.py`: URLを`Client`へ渡すStreamable HTTP Client

in-memory ClientではToolに加え、固定ResourceとResource TemplateのDiscovery、Templateから生成したResourceの読み取りを確認します。

## 前提

- Python 3.11以上
- MCP Python SDK 2.3.0
- `uv`

Project rootで依存関係を同期します。

```bash
uv sync
```

## in-memory

### 起動方法

Project rootから実行します。

```bash
uv run python examples/transport_basics/in_memory_client.py
```

### 実行経路

```text
in_memory_client.py
  -> Client(mcp)
  -> async with clientでin-memory接続を開く
  -> list_tools()
  -> call_tool("add", {"a": 10, "b": 20})
  -> server.pyのadd Handler
  -> CallToolResult
```

ServerオブジェクトとClientは同一Process内にあります。Subprocess、Port、Networkは使用しません。ただし、Handlerを直接呼ぶのではなく、MCP ClientとProtocol処理を経由します。

### 期待結果

- Tool一覧に`add`が含まれる。
- `add(10, 20)`のStructured Outputが`{"result": 30}`になる。
- 固定Resource一覧に`app/config`が含まれる。
- Resource Template一覧に`greeting://{name}`が含まれる。
- `greeting://shuhei`の内容が`Hello shuhei!`になる。
- `async with`を抜けるとin-memory接続が閉じる。

## ToolとResource

このExampleでは、操作とContextの境界を次のように確認します。

| Capability | 識別子 | Discovery | 呼び出し／読み取り | 主な制御主体 |
| --- | --- | --- | --- | --- |
| Tool | `add` | `list_tools()` | `call_tool("add", arguments)` | Model |
| 固定Resource | `app/config` | `list_resources()` | `read_resource(uri)` | Host Application / User |
| Resource Template | `greeting://{name}` | `list_resource_templates()` | `read_resource("greeting://shuhei")` | Host Application / User |

Toolはモデルが選ぶ操作で、名前と引数を使って呼び出します。ResourceはHost Applicationや利用者が選択し、モデルのContextとして利用するデータで、URIを使って読み取ります。

固定Resourceは具体的なURIを持つため`resources/list`に現れます。`{name}`のような変数を含むResource Templateは`resources/templates/list`に現れ、具体値を埋めたURIを`resources/read`へ渡すとHandlerが実行されます。ResourceのHandlerは一覧取得時ではなく、内容を読み取った時に実行されます。

実用上は、文書、設定、Database Schema、Record、画像、生成済みArtifactなどがResource候補です。計算、検索、作成、更新、送信などはTool候補です。たとえば文書検索をTool、検索結果の各文書をResourceに分けることで、操作とContextを分離できます。

Resourceは読み取り用であっても自動的に安全・公開情報になるわけではありません。URIを検証し、呼び出し元が対象データを読めるか確認する必要があります。

## stdio

### 起動方法

Project rootから実行します。

```bash
uv run python examples/transport_basics/stdio_client.py
```

### 実行経路

```text
stdio_client.py
  -> StdioServerParametersを作成
  -> Client(server)を作成
  -> async with clientでserver.pyをSubprocessとして起動
  -> ClientがServerのstdinへJSON-RPCを書き込む
  -> ClientがServerのstdoutからJSON-RPCを読み取る
  -> server.pyのadd Handler
  -> CallToolResult
  -> async withを抜けてSubprocessを終了
```

`StdioServerParameters`は起動済みServerではなく、Server Processを起動するための設定です。`command=sys.executable`により、Clientと同じPython環境で`server.py`を実行します。

### 期待結果

- `async with`へ入った時点でServer Processが起動する。
- Tool一覧に`add`が含まれる。
- `add(10, 20)`のStructured Outputが`{"result": 30}`になる。
- `async with`を抜けるとstdioとServer Processが閉じる。

## Streamable HTTP

### 起動方法

Terminalを2つ使用します。1つ目のTerminalでServerを起動します。

```bash
uv run python examples/transport_basics/http_server.py
```

Serverは`127.0.0.1:8100`で待ち受けます。起動したまま、2つ目のTerminalでClientを実行します。

```bash
uv run python examples/transport_basics/http_client.py
```

終了時はServer側のTerminalで`Ctrl+C`を入力します。

### 実行経路

```text
http_server.py
  -> server.pyから共通のmcpオブジェクトをimport
  -> mcp.run(transport="streamable-http", host="127.0.0.1", port=8100)
  -> http://127.0.0.1:8100/mcpで待受

http_client.py
  -> Client("http://127.0.0.1:8100/mcp")を作成
  -> async with clientでStreamable HTTP接続を開く
  -> list_tools()
  -> call_tool("add", {"a": 10, "b": 20})
  -> server.pyのadd Handler
  -> HTTP ResponseとしてCallToolResultを受信
  -> async withを抜けてClient接続を閉じる
```

URL文字列を`Client`へ渡すと、SDKがStreamable HTTP Transportを選択します。stdioと異なり、ClientはServer Processを起動・終了しません。

### 期待結果

- Tool一覧に`add`が含まれる。
- `add(10, 20)`のStructured Outputが`{"result": 30}`になる。
- Clientを終了してもHTTP Serverは動作を継続する。
- Server側で`Ctrl+C`を入力するとApplicationとSession managerが終了する。

## 比較

| 観点 | in-memory | stdio | Streamable HTTP |
| --- | --- | --- | --- |
| Clientへ渡す値 | `MCPServer`オブジェクト | `StdioServerParameters` | MCP endpointのURL |
| Process数 | 1 | 2 | 2 |
| Server起動 | Clientと同じProcess | ClientがSubprocessを起動 | Clientとは別に起動 |
| Network / Port | なし | なし | `127.0.0.1:8100` |
| 通信経路 | Process内 | Serverのstdin / stdout | Streamable HTTP |
| Client終了時のServer | 同時に終了 | Clientが終了 | 動作を継続 |
| 共通部分 | `server.py`、Tool定義、MCPの呼び出し方 | `server.py`、Tool定義、MCPの呼び出し方 | `server.py`、Tool定義、MCPの呼び出し方 |

## 失敗条件と注意点

- `ListToolsResult`の一覧属性は`tools`であり、`tool`ではない。
- `server.py`の`mcp.run()`は`if __name__ == "__main__":`の内側に置く。そうしないとin-memory ClientがimportしただけでServerが起動する。
- stdio ServerのstdoutはProtocol message用として扱い、Application logはstderrへ出す。
- `server.py`のPathやPython Interpreterが不正だと、stdioのServer Processを起動できない。
- HTTP ServerのPortが別Processに使用されていると、`address already in use`で起動に失敗する。ServerとClientには同じPortを設定する。
- HTTP Clientを実行する前にServerが起動していない場合、接続エラーになる。
- `raise_exceptions=True`はin-memory TestでServer内部の例外を確認するために使用し、Remote接続のProduction設定とは分ける。
- `async with`の内側で例外が発生すると、AnyIOのTaskGroupによって`ExceptionGroup`として報告される場合がある。最も内側の例外と、自分のCodeの行を先に確認する。

## 対応するTest

in-memoryのTool discoveryとTool callを自動Testで確認します。

```text
tests/transport_basics/
└── test_in_memory.py
```

Project rootから実行します。

```bash
uv run pytest tests/transport_basics/test_in_memory.py -v
```

`pyproject.toml`の`pythonpath = ["."]`により、Project rootにある`examples`をTestからimportできます。

stdioとStreamable HTTPの自動Test、存在しないTool、不正な引数、Server Process終了は未追加です。

## 参照資料

2026-12-19確認。

- [MCP Python SDK: Testing](https://py.sdk.modelcontextprotocol.io/get-started/testing/)
- [MCP Python SDK: Client transports](https://py.sdk.modelcontextprotocol.io/client/transports/)
- [MCP Python SDK: Resources](https://py.sdk.modelcontextprotocol.io/servers/resources/)
- [MCP Python SDK: Client](https://py.sdk.modelcontextprotocol.io/client/)
