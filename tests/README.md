# Tests

Phase 1では外部Network、実Cloud、実業務Systemへ接続しないTestを基本とします。

最低限、次を確認します。

- Server / Clientのin-memory接続
- ToolとResourceの正常系
- Structured OutputのValidation
- 不正入力
- 存在しないCapability
- Timeout

## TimeoutとSQLiteトランザクション

`uv run pytest tests/failure_cases/test_tool_timeout.py` で単独実行できます。in-memoryのMCP接続とpytestの一時ディレクトリに作るSQLite DBを使います。Handlerはイベントで応答を止め、Tool呼び出しの期限を超えるとSDK v2.3.0のClientが `MCPError(code=-32001)` を投げます。Clientのコンテキスト内でHandlerがキャンセルされ終了したことを確認します。

別のSQLite接続で、コミット前のキャンセルでは在庫が10のまま、コミット後のキャンセルでは9に減ったままであることを確認します。Clientの例外、Handlerのキャンセル、DBの状態のいずれかが期待と異なると失敗します。
