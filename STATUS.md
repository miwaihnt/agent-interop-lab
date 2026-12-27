# Status

- Phase: Phase 1 — MCP fundamentals
- Updated: 2026-12-27

## Latest result

- `agent_interop_lab`を独立Projectとして作成した。
- 共通Development Harnessを参照する`AGENTS.md`を追加した。
- Lab、`threads_content_agent`、公式SDK Forkの責務を分離した。
- Phase 1のScope、対象外、完了条件、推奨順序を`ROADMAP.md`へ記録した。
- MCP Python SDK v2のトップページと`What's new in v2`を確認した。
- 初回のRecallで、第一級`Client`によるLifecycleの抽象化と、`MCPServer` / `run()`の責務分離を概ね説明できた。
- Stateless ProtocolによるLoad Balancing上の利点は説明できたが、Protocol Metadata、認証状態、業務状態の境界に混同があった。
- 復習対象を共通Harnessの`mcp-v2-client-lifecycle`と`mcp-stateless-protocol`へ登録した。初回復習日は2026-12-16。
- 2件を`ai-engineering` TrackとしてNotionの復習予定表へ同期した。
- Python 3.11とMCP Python SDK 2.3.0を使う`uv`環境を作成した。
- 同じ`MCPServer`と`add` Toolをin-memory、stdio、Streamable HTTPから呼び出した。
- stdioではClientがServerをSubprocessとして起動し、Tool discoveryとTool callが成功することを確認した。
- Streamable HTTPではServerを`127.0.0.1:8100`で起動し、別ProcessのClientからTool discoveryとTool callが成功することを確認した。
- `examples/transport_basics/README.md`へ起動方法、実行経路、期待結果、失敗条件を記録した。
- in-memoryのTool discoveryと`add` Tool callをpytest化し、正常系が通ることを確認した。
- pytestのImport PathへProject rootを追加し、`uv run pytest`を標準Test Commandにした。
- 固定ResourceとResource Templateを実装し、Discovery APIの違いとTemplate Resourceの読み取りを確認した。
- ToolをModelが選ぶ操作、ResourceをHost Applicationが選ぶContextとして整理し、復習Conceptへ登録した。
- `mcp-tools-resources-boundary`をNotionの復習予定表へ同期した。初回復習日は2026-12-20。
- GitHub Repositoryへ初回Bootstrap commitを同期した。
- 通常の変更は作業BranchとPull Requestを使い、人間がReviewしてMergeする運用にした。
- Pydantic modelを使ったStructured Outputを実装し、型注釈からの`output_schema`生成、正常な`structured_content`、不正な戻り値のValidation失敗を確認した。
- `examples/structured_output/README.md`へ実行方法、2つの出力経路、Validationのタイミング、期待結果を記録した。
- Structured Outputについて、`output_schema`、正常な`structured_content`、Validation失敗時のTool Error Resultをin-memory pytestで確認した。
- async TestをAnyIOの`asyncio` Backendで実行するためのmarkerとfixtureの役割を確認した。
- `examples/structured_output/README.md`を自動Testの配置、実行方法、3つの検証観点に合わせて更新した。
- Repository全体でpytest `4 passed`、Ruff lintとformat checkの通過を確認した。
- `add_details`へ整数に変換できない文字列を渡し、入力Schema検証が`is_error=True`かつ`structured_content=None`のTool Error Resultを返すことをTestした。
- 不正なTool引数の対象Testはpytest `1 passed`、Ruff lintとformat checkの通過を確認した。
- 未登録Toolの呼び出しで、Client APIが `is_error=True` と未登録Tool名を含むエラーメッセージを返すことをin-memory Testで確認した（PR #6）。
- 未登録Resourceの読み取りで、Client APIが `MCPError` を投げ、例外に `code=-32602` と `data={"uri": "sales/doc"}` が入ることをin-memory Testで確認した。2026-12-24に[MCP Resources仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/resources#error-handling)、[公式SDKのエラー処理](https://py.sdk.modelcontextprotocol.io/servers/handling-errors/)、[SDK v2.3.0 Release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)を確認した。
- 未登録ResourceのTestを含めてpytest `7 passed`、Ruff lint・format checkの通過を確認した。
- SDK v2.3.0のin-memory接続では、Tool呼び出しの `read_timeout_seconds` 超過時に、Clientは `MCPError(code=-32001)` を投げ、HandlerはClientを閉じる前にキャンセルされることを確認した。一時SQLite DBではコミット前の更新はロールバックされ、コミット後の更新は残った。
- 2026-12-27に[MCP Cancellation仕様](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)、[公式SDKのClientガイド](https://py.sdk.modelcontextprotocol.io/client/)、[SDK v2.3.0 Release](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)を確認した。Clientガイドと固定版でTimeout例外の型が異なるため、Testは固定版の観測結果に合わせた。

## Current focus

stdioとStreamable HTTPのLifecycle Testを追加する。

## Next actions

1. stdioとStreamable HTTPのLifecycle Testを追加する。
2. ClientからHandlerとResponseまでの主要なSDK Code pathを記録する。
3. Phase 1のExplain / Trace / Reproduce / Applyを確認する。明示的なClientタスクのキャンセルはPhase 2で扱う。

## Blockers

- なし。

## Constraints

- Phase 1では認証認可、Observability、A2A、Product統合へScopeを広げない。
- 外部Network、実Cloud、実業務Dataに依存しないTestを基本とする。
- 変化しやすい仕様とSDK APIは、実装時点の公式情報で確認する。
