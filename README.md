# Agent Interoperability Lab

MCPを中心に、AgentとTool・Data・他のAgentを安全かつ観測可能に接続するための技術を、最小構成で理解・再現する学習Projectです。

このProjectは、実用ProjectとOSS貢献の間にある検証環境として使います。

```text
Agent Interoperability Lab
  ├─ 最小実験とProtocol理解
  ├─ SDK Issueの障害再現
  └─ 適合性・異常系Test
              ↓
threads_content_agent
  └─ 実用Applicationへの安全な適用
              ↓
Official SDK fork
  └─ Upstream Issue / Test / Pull Request
```

## Start here

1. `STATUS.md`で現在地と次の一手を確認する。
2. `ROADMAP.md`で現在PhaseのScopeと完了条件を確認する。
3. `TASKS.md`から一つの縦切りを選ぶ。
4. ExampleとTestを同時に作り、観測結果を記録する。
5. 作業終了時に`STATUS.md`と`TASKS.md`を更新する。

## Current focus

Phase 1ではMCP Python SDKの基本動作に限定します。

- ServerとClient
- Tools、Resources、Structured Output
- stdio
- Streamable HTTP
- pytestによるin-memory Test

認証認可、OpenTelemetry、A2A、`threads_content_agent`への組み込み、OSSへのPRは後続Phaseで扱います。

## Development workflow

初回のRepository bootstrapを除き、`main`への変更はPull Request経由を基本とします。

1. 最新の`main`から作業Branchを作成する。
2. Scopeを絞って変更し、関連するTest、Lint、差分を確認する。
3. Pull Requestへ変更内容、検証結果、残る制約を記載する。
4. 人間が内容をReviewし、問題がなければ`main`へMergeする。

AgentはBranchの変更とPull Request作成までを行い、明示的な依頼なしにMergeしません。

## Repository map

```text
.
├── AGENTS.md
├── README.md
├── ROADMAP.md
├── STATUS.md
├── TASKS.md
├── docs/
│   └── DECISIONS.md
├── examples/
│   └── README.md
├── reproductions/
│   └── README.md
└── tests/
    └── README.md
```

実行環境と依存関係は、Phase 1の最初のTaskで公式MCP Python SDKの現行要件を確認してから追加します。
