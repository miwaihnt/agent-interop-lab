# Decisions

## D-001: Agent Interoperability学習を独立Projectとして管理する

- Status: accepted
- Date: 2026-12-15

### Context

ProtocolとSDKの最小実験を`threads_content_agent`内で行うと、製品Code、学習用Code、障害再現が混在する。公式SDKのForkへ学習用Exampleを置くと、Upstreamとの差分が増えて貢献作業も不明瞭になる。

### Decision

`agent_interop_lab`を独立Projectとし、最小実験、適合性確認、Issue再現をここで扱う。共通の働き方は`dev_harness`から参照する。

### Consequences

- 製品固有の制約を除いた状態でProtocolを理解・再現できる。
- Labで確認済みの技術だけを`threads_content_agent`へ適用できる。
- Project間で重複実装が生まれないよう、責務境界を継続的に確認する必要がある。

## D-002: Lab、実用Project、公式SDK Forkの責務を分離する

- Status: accepted
- Date: 2026-12-15

### Context

学習、製品開発、OSS貢献は、求められる再現性、互換性、変更範囲が異なる。

### Decision

- Labは最小実験と製品非依存の再現を扱う。
- `threads_content_agent`は実用Applicationへの適用を扱う。
- 公式SDK ForkはUpstream Issue、回帰Test、最小修正だけを扱う。

### Consequences

- 問題がApplication、利用方法、SDK、Protocolのどこにあるか切り分けやすくなる。
- Labから製品、製品からUpstreamへ移す際に、依存を明示的に除去する工程が必要になる。

## D-003: Phase 1はMCPの基本動作だけに限定する

- Status: accepted
- Date: 2026-12-15

### Context

認証、Observability、A2A、製品統合を同時に始めると、Server / Client、Capability、Transportという基礎の理解を検証しにくい。

### Decision

Phase 1はServer / Client、Tools、Resources、Structured Output、stdio、Streamable HTTP、in-memory pytestに限定する。

### Consequences

- 小さな縦切りでProtocolとSDKの基本経路を追跡できる。
- Enterprise向けの認証・監視は後続Phaseまで実装しない。

## D-004: Exampleと自動Testを一組の学習証拠とする

- Status: accepted
- Date: 2026-12-15

### Context

手動で一度動いたSampleだけでは、理解、再現性、SDK更新時の互換性を判断できない。

### Decision

各Capabilityは、目的を絞ったExample、正常系Test、関連する異常系Test、観測結果の説明を一組として作る。

### Consequences

- 初回実装にはDocumentationの手間が増える。
- SDK更新時のRegressionと理解の抜けを検出しやすくなる。
