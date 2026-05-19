# 公開リポジトリ設定 — 要件確認質問

このファイルの各質問に対し、`[Answer]:` タグの後に選択肢の文字（A, B, C...）を記入してください。  
選択肢に該当するものがない場合は最後の「Other」を選び、その後に説明を記入してください。  
全質問への回答が完了したら「完了しました」と教えてください。

---

## Question 1
ライセンスを追加しますか？

A) MIT License（最も寛容、個人・商用利用自由）
B) Apache License 2.0（特許権の明示的な付与あり）
C) GNU GPL v3（コピーレフト、派生物もオープンソース必須）
D) ライセンスは追加しない（All Rights Reserved）
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 2
CONTRIBUTING.md（コントリビューションガイド）を追加しますか？

A) 追加する（PR の送り方・コーディング規約・ブランチ戦略を記載）
B) 追加しない
C) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 3
GitHub Issue テンプレートを追加しますか？

A) Bug Report と Feature Request の2種類を追加する
B) Bug Report のみ追加する
C) Feature Request のみ追加する
D) 追加しない
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 4
Pull Request テンプレートを追加しますか？

A) 追加する（変更概要・テスト方法・チェックリストを含む）
B) 追加しない
C) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 5
CODE_OF_CONDUCT.md（行動規範）を追加しますか？

A) 追加する（Contributor Covenant ベース）
B) 追加しない
C) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 6
SECURITY.md（セキュリティポリシー・脆弱性報告手順）を追加しますか？

A) 追加する（GitHub Private Vulnerability Reporting を使用）
B) 追加する（メールアドレスで報告を受け付ける）
C) 追加しない
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 7
ブランチ保護ルール（Branch Protection Rules）を設定しますか？  
※ GitHub コンソールまたは gh CLI での設定手順を生成します

A) 設定する（PR レビュー必須、force push 禁止）
B) 設定する（CI パス必須も追加）
C) 設定しない
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 8
GitHub Topics（リポジトリタグ）を設定しますか？  
例: `kubernetes`, `helm`, `terraform`, `aws`, `eks`, `github-actions`

A) 設定する（上記のタグをベースに提案してほしい）
B) 設定する（自分でタグを指定する → Other で記入）
C) 設定しない
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 9
GitHub Actions による自動化を追加しますか？  
※ 既存の build-push.yml / deploy.yml とは別の、リポジトリ管理用のワークフロー

A) 追加する（Dependency Review — PR 時に依存関係の脆弱性チェック）
B) 追加する（Stale Issue/PR の自動クローズ）
C) A と B 両方追加する
D) 追加しない
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 10
ドキュメントの言語について教えてください

A) 日本語メイン（現状維持）
B) 英語メインに変更したい
C) 日本語と英語の両方（バイリンガル）
D) Other (please describe after [Answer]: tag below)

[Answer]: C