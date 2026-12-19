# AGENTS.md — Agent Interoperability Lab

## Entry point

1. `../dev_harness/AGENTS.master.md`が存在する場合は先に読む。
2. 本ファイルのProject固有ルールを読む。矛盾時は、より固有的な本ファイルを優先する。
3. `STATUS.md`で現在地と次の一手を確認する。
4. `ROADMAP.md`で現在PhaseのScopeと完了条件を確認する。
5. 複数SessionにまたがるTaskでは、`docs/tasks/<task-id>/STATUS.md`、`DECISIONS.md`、`TASK.md`の順に読む。

## Sources of truth

- Goal and implementation strategy: `ROADMAP.md`
- Current progress: `STATUS.md`
- Work items and verification status: `TASKS.md`
- Architecture and project decisions: `docs/DECISIONS.md`
- Protocol experiments and executable evidence: `examples/` and `tests/`
- Upstream issue reproductions: `reproductions/`

## Project-specific rules

- このProjectはMCP/A2AなどAgent Interoperability技術の最小実験、障害再現、適合性確認を扱う。業務アプリケーションを実装する場所にはしない。
- 通常の変更は`main`から作業Branchを作り、Testと差分を確認してPull Requestにする。人間が内容をReviewしてMergeし、Agentは明示的な依頼なしにPRをMergeしない。
- 仕様やSDKの挙動は変化するため、実装前に公式仕様、公式SDK、Release notesを確認し、参照先と確認日を記録する。
- 読了やSampleのCopyを理解済みにしない。Explain / Trace / Reproduce / Applyの証拠を残す。
- 各Exampleは一つの学習目的に絞り、単独で起動・Testできる状態を保つ。
- Protocolの観測結果と推測を分ける。Wire message、例外、Test結果など再現可能な証拠を優先する。
- Testは既定で外部Network、実Cloud、実業務Systemへ接続しない。外部接続が必要な検証は明示的に分離する。
- Secret、Token、個人情報、`threads_content_agent`の実データをCommit、Log、Fixtureへ含めない。
- `threads_content_agent`へ適用する前に、このLabでProtocolとSDKの挙動を最小構成で確認する。
- Upstreamへ報告する問題は、製品固有の依存を除去して`reproductions/`で再現し、公式SDKの既存Test形式でも確認する。
- 公式SDKのForkはUpstream貢献専用とし、このProjectのExampleや独自機能を混在させない。

## Verification

- Python変更時は対象Testを実行し、必要に応じて全Testを実行する。
- Example追加時は、起動方法、期待結果、失敗条件を同じDirectoryのREADMEへ記録する。
- Phaseの完了は`ROADMAP.md`のCompletion criteriaと`TASKS.md`のEvidenceで判断する。
- 作業終了時に`STATUS.md`と`TASKS.md`を更新し、後続Sessionに必要な判断は`docs/DECISIONS.md`へ残す。
