# Agent Interoperability Lab Roadmap

## Goal

MCP/A2AのAPIを利用できるだけでなく、Protocol、Transport、型、非同期処理、認証認可、可観測性、障害時の挙動を説明・再現し、実用Projectへの適用とUpstream貢献ができる状態になる。

長期的には、企業SystemとAI Agentを安全・観測可能・運用可能な形で接続するEnterprise Agent Interoperabilityを専門領域とする。

## Project roles

### Agent Interoperability Lab

- 最小構成で仕様とSDKの挙動を確認する。
- 正常系だけでなく、異常系、互換性、失敗条件を再現する。
- 製品固有の依存を除去したIssue再現を作る。

### `threads_content_agent`

- Labで確認した技術を実用Applicationへ適用する。
- Human approval、権限、監査、外部API障害を含む現実的な制約を検証する。
- MCPの都合でDomain logicを複製せず、既存Application ServiceへAdapterとして接続する。

### Official SDK fork

- Upstream Issueの調査、回帰Test、最小修正、Pull Requestだけを扱う。
- Lab固有のExampleや製品都合の機能を持ち込まない。

## Working loop

```text
公式仕様・SDKを読む
        ↓
Labで最小実験する
        ↓
Testと観測結果で説明する
        ↓
threads_content_agentへ適用する
        ↓
実用上の失敗をLabで最小再現する
        ↓
Upstream Issue / Test / Pull Requestへ還元する
```

一方向に学習して終わるのではなく、このLoopを繰り返す。

## Learning evidence

各Topicは次の証拠で完了を判断する。

1. **Explain**: Componentの責務と境界を自分の言葉で説明できる。
2. **Trace**: ClientからServer、Handler、Responseまでの実行経路を追跡できる。
3. **Reproduce**: Sampleを見ずに最小構成を再現できる。
4. **Apply**: Transportや失敗条件を変えて設計判断を説明できる。

## Phase 1 — MCP fundamentals

### Scope

- MCP Python SDKで最小ServerとClientを実装する。
- Toolの登録、Discovery、呼び出し、結果返却を追跡する。
- Resourceの登録、一覧、読み取りを追跡する。
- Structured OutputをSchemaで定義し、成功・Validation失敗を確認する。
- stdio TransportでProcess境界を確認する。
- Streamable HTTPでHTTP境界とLifecycleを確認する。
- pytestで外部Networkを使わないin-memory Testを作る。

### Out of scope

- OAuth/OIDC、JWT、Workload Identity
- OpenTelemetryや外部Observability Backend
- A2A
- `threads_content_agent`への組み込み
- Public CloudへのDeploy
- Upstream Pull Requestの件数目標

### Completion criteria

- [ ] ServerとClientをSampleのCopyなしで再構築できる。
- [ ] Tools、Resources、Structured Outputの責務とWire上の差を説明できる。
- [ ] 同じCapabilityをstdioとStreamable HTTPの両方で呼び出せる。
- [ ] 正常系に加えて、不正入力、存在しないCapability、TimeoutのTestがある。
- [ ] 外部Networkなしで実行できるpytest Suiteがある。
- [ ] ClientからHandler、ResponseまでのSequenceと主要なSDK Code pathを説明した記録がある。

### Recommended order

1. 現行の公式仕様、SDK version、Python要件、開発手順を確認する。
2. in-memoryのServer / Client Testを作る。
3. ToolとStructured Outputを追加する。
4. Resourceを追加する。
5. stdioで別Processとして実行する。
6. Streamable HTTPで実行する。
7. 異常系とTimeoutを追加する。
8. Sampleを見ずに最小構成を再現し、PhaseをReviewする。

## Later phases

### Phase 2 — SDK internals and failure handling

- Protocol engine、JSON-RPC、例外変換
- asyncio / AnyIO、Cancellation、Timeout
- Transport failureと互換性
- Open Issueの最小再現

### Phase 3 — Secure and observable connectivity

- OAuth/OIDC、JWT、Identity delegation
- Tool単位の認可と監査
- OpenTelemetry Context propagation
- Retry、Idempotency、Long-running task

### Phase 4 — Product application

- `threads_content_agent`への読み取り専用MCP Adapter
- Application Service境界の再利用
- Human approvalを迂回しない権限制御
- 実運用に近いFailure catalog

### Phase 5 — OSS contribution and A2A

- Issue調査、回帰Test、最小修正
- MCP Python SDKへの継続的貢献
- MCPとA2Aの責務比較
- Agent間のIdentity、Trace、Task delegation
