# Tasks

## Phase 1 — MCP fundamentals

### Environment and baseline

- [ ] 公式仕様、MCP Python SDKの現行Branch、Release、Python要件を確認する
- [x] Package管理方法を決め、`pyproject.toml`とLock fileを追加する
- [ ] Test、Lint、Formatの最小Commandを定義する
- [ ] Secret、仮想環境、Cacheを除外する`.gitignore`を確認する

### Server and client

- [x] 最小MCP Serverを実装する
- [x] 最小MCP Clientを実装する
- [x] Capability discoveryから呼び出しまでを追跡する
- [ ] Sampleを見ずにServerとClientを再構築する

### Capabilities

- [x] Toolを登録して正常系を確認する
- [x] Pydantic Schemaを使ったStructured Outputを確認する
- [x] Structured OutputのValidation失敗を確認する
- [x] Resourceを登録して一覧と読み取りを確認する

### Transports

- [x] stdioでClientとServerを別Processとして接続する
- [ ] stdioの標準出力とProtocol messageを混在させないことを確認する
- [x] Streamable HTTPで同じCapabilityを呼び出す
- [x] Transport差分とApplication logicの共通部分を説明する

### Testing and evidence

- [x] 外部Networkなしのin-memory pytestを作る
- [x] Structured Outputの`output_schema`をTestする
- [x] Structured Outputの正常な`structured_content`をTestする
- [x] Structured OutputのValidation失敗をTestする
- [x] 不正入力のTestを作る
- [x] 存在しないTool / ResourceのClient APIでの挙動をTestする
- [x] TimeoutのTestを作る。`tests/failure_cases/test_tool_timeout.py`でClient例外、Handlerのキャンセル、SQLiteのコミット前後を確認
- [x] ClientからResponseまでのSequenceを記録する
- [ ] 主要なSDK Code pathを記録する
- [ ] Explain / Trace / Reproduce / ApplyのPhase reviewを行う

## Later

- [ ] MCP Python SDKのIssue分析と最小再現
- [ ] OAuth / Identity
- [ ] OpenTelemetry
- [ ] `threads_content_agent`への読み取り専用MCP Adapter
- [ ] A2Aとの責務比較
- [ ] UpstreamへのIssue / Test / Pull Request
