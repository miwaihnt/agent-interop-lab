# Structured Output

Pydantic modelをToolの戻り値として宣言し、MCP Python SDKが生成する出力Schema、正常なStructured Output、Schemaに適合しない戻り値の失敗を確認する最小Exampleです。

## 学習目的

- Toolの戻り値の型注釈から`output_schema`が生成されることを確認する。
- `content`と`structured_content`の用途の違いを確認する。
- Toolの戻り値がServerから出る前に、宣言したSchemaで検証されることを確認する。
- Pydantic model生成時の検証と、MCP SDKによる戻り値変換時の検証を区別する。

## 構成

```text
structured_output/
├── README.md
├── server.py
└── client.py
```

- `server.py`: Pydantic modelと、正常・異常の2つのToolを定義する。
- `client.py`: Toolの出力Schemaを取得し、2つのToolの実行結果を表示する。

このExampleはServerオブジェクトをClientへ直接渡すin-memory接続を使用します。Subprocess、Port、外部Networkは使用しません。

## 前提

- Python 3.11以上
- MCP Python SDK 2.3.0
- `uv`

Project rootで依存関係を同期します。

```bash
uv sync
```

## 起動方法

Project rootから実行します。

```bash
uv run python examples/structured_output/client.py
```

## 正常系

`add_details`は戻り値を`AdditionResult`として宣言し、そのinstanceを返します。

```python
@mcp.tool()
def add_details(a: int, b: int) -> AdditionResult:
    return AdditionResult(
        operation="add",
        left=a,
        right=b,
        result=a + b,
    )
```

SDKは戻り値の型注釈から、次のfieldを必須とする`output_schema`を生成します。

```text
operation: string
left: integer
right: integer
result: integer
```

呼び出し結果には同じ値を表す2つの経路があります。

| Field | 主な利用者 | このExampleでの値 |
| --- | --- | --- |
| `content` | Model | JSONを表す`TextContent` |
| `structured_content` | Host Application | Pythonから扱える辞書 |

期待される`structured_content`は次のとおりです。

```python
{
    "operation": "add",
    "left": 10,
    "right": 20,
    "result": 30,
}
```

実行経路は次のとおりです。

```text
client.list_tools()
  -> AdditionResultから生成されたoutput_schemaを取得
  -> client.call_tool("add_details", {"a": 10, "b": 20})
  -> add_details Handlerを実行
  -> AdditionResult instanceを生成
  -> MCP SDKが戻り値を検証・変換
  -> contentとstructured_contentを持つCallToolResult
```

## Validation失敗

`broken_add_details`は戻り値を`AdditionResult`と宣言しながら、必須の`result`を含まないPythonの`dict`を意図的に返します。

```python
@mcp.tool()
def broken_add_details(a: int, b: int) -> AdditionResult:
    return {
        "operation": "add",
        "left": a,
        "right": b,
    }
```

この時点の値はJSON文字列ではなく、通常のPythonの`dict`です。`dict`自体は生成できるためHandlerは`return`まで到達します。その後、MCP SDKの戻り値変換で`AdditionResult`として検証され、`result`不足による`ValidationError`になります。

```text
broken_add_details Handler
  -> 不完全なdictをreturn
  -> MCP SDKのconvert_result()
  -> AdditionResultとしてvalidate_python()
  -> resultがないためValidationError
  -> Tool Errorへ変換
  -> Clientへis_error=Trueを返す
```

Client側の期待結果は次のとおりです。

```text
is_error: True
content: Error executing tool broken_add_details
structured_content: None
```

field名を含む詳細な`ValidationError`はServer側のlogへ出ます。Clientには内部例外の詳細ではなく、Toolの実行が失敗したことを示す結果が返ります。

## Pydantic modelを直接返す場合との違い

次のように不完全な`AdditionResult`を作ろうとすると、Pydantic modelのinstance生成時に検証が走ります。

```python
return AdditionResult(
    operation="add",
    left=a,
    right=b,
)
```

この場合、instanceを生成できないため`return`まで到達しません。一方、不完全な`dict`は関数から返せるため、MCP SDKが出力Schemaに従って検証する段階を観察できます。

| 戻り値の作り方 | Validationが起きる場所 | Handlerは値を返せるか |
| --- | --- | --- |
| `AdditionResult(...)` | Pydantic modelのinstance生成時 | 返せない |
| `{...}` | MCP SDKの戻り値変換時 | 返した後に失敗する |

どちらもPydanticによるSchema検証ですが、検証を呼び出すタイミングと責務の境界が異なります。

## 失敗条件と注意点

- 戻り値の型注釈がSchemaの契約になる。実際の戻り値が適合しなければTool Errorになる。
- `content`と`structured_content`は同じ値を異なる利用者向けに表現したもので、どちらか一方の別名ではない。
- Pythonの`dict`を返した時点では、まだTransport上のJSON-RPC messageではない。SDKが検証・serializeした後にWireへ送られる。
- `broken_add_details`の型注釈と実際の戻り値の不一致は、出力検証を観察するための意図的な実装である。
- Toolの失敗は常にClient側のPython例外になるとは限らない。このExampleでは`CallToolResult.is_error`で確認する。

## 対応するTest

次のTestで、Schema公開、正常な実行結果、Validation失敗をin-memory Clientから確認します。

```text
tests/structured_output/
└── test_structured_output.py
```

Project rootから実行します。

```bash
uv run pytest tests/structured_output/test_structured_output.py -v
```

Testする内容は次のとおりです。

- `add_details`が期待するfieldと型を持つ`output_schema`を公開すること
- `add_details(10, 20)`が正常な`structured_content`を返すこと
- `broken_add_details`が`is_error=True`かつ`structured_content=None`を返すこと

TestはAnyIOのpytest pluginを使い、Backendを`asyncio`に固定します。Validation失敗のTestでは`raise_exceptions=True`を指定せず、Server内部の例外ではなくClientへ返されるTool Error Resultを検証します。

## 参照資料

2026-12-21確認。

- [MCP Python SDK: Structured Output](https://py.sdk.modelcontextprotocol.io/servers/structured-output/)
- [MCP Python SDK: Tools](https://py.sdk.modelcontextprotocol.io/servers/tools/)
