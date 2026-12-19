# Tests

Phase 1では外部Network、実Cloud、実業務Systemへ接続しないTestを基本とします。

最低限、次を確認します。

- Server / Clientのin-memory接続
- ToolとResourceの正常系
- Structured OutputのValidation
- 不正入力
- 存在しないCapability
- Timeout

具体的なTest構成は、現行MCP Python SDKの公式Test APIを確認してから追加します。
