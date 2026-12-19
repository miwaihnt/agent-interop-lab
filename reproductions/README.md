# Reproductions

公式SDKやProtocolに関する問題を、製品固有の依存なしで再現するDirectoryです。

Issueごとに独立したDirectoryを作り、次を含めます。

- 対象SDK versionまたはCommit
- 対象Protocol version
- 最小再現手順
- 期待結果と実際の結果
- 自動Test
- OSやPython versionなど必要最小限の環境情報

Secret、実業務Data、`threads_content_agent`固有のCodeは含めません。
