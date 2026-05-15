# Functional Design Plan — Unit 1: Sample Application

## Unit Context
- **Unit**: sample-application
- **Components**: app/backend (Python Flask) + app/frontend (Nginx + HTML)
- **Level**: Level 1 (Beginner)

## Plan Checklist

- [x] Q&A: 機能設計上の判断事項を確認
- [x] business-logic-model.md: ビジネスロジックモデルの生成
- [x] business-rules.md: バリデーション・ビジネスルールの定義
- [x] domain-entities.md: ドメインエンティティとデータ構造の定義
- [x] frontend-components.md: フロントエンドコンポーネント設計の定義

---

## Functional Design Questions

以下の質問に回答してください。各 `[Answer]:` タグの後に選択肢の英字を記入してください。

---

### Question 1
フロントエンドページはバックエンドAPIを定期的に自動リフレッシュしますか？
EKSでレプリカ数を増やした際に、異なるPodから応答が返ることをデモできると教育効果が高いです。
(Should the frontend page auto-refresh the backend API call periodically?)

A) **自動リフレッシュあり** — 5〜10秒ごとに `/api/hello` を呼び出し、Pod名の変化を可視化（スケーリングのデモに最適）
   Auto-refresh every 5-10 seconds — shows Pod name rotation when scaled

B) **手動リフレッシュのみ** — ページロード時のみ1回呼び出し。ボタンで再取得可能
   Manual refresh only — call once on page load, button to re-fetch

C) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 2
Flaskアプリをローカル環境（K8sなし）で実行した場合、Pod情報はどのように返しますか？
CI/CDのビルドテストやローカル開発時の動作を定義します。
(How should Flask respond when running locally without Kubernetes environment variables?)

A) **プレースホルダー値を返す** — `pod_name: "local-dev"`, `namespace: "local"` など固定値でフォールバック
   Return placeholder values — fixed fallback like "local-dev", "local"

B) **エラーレスポンスを返す** — K8s環境変数がない場合は `{"error": "not running in Kubernetes"}` を返す
   Return error response — `{"error": "not running in Kubernetes"}`

C) Other (please describe after [Answer]: tag below)

[Answer]: C. ベストプラクティスに従う

---

### Question 3
Flaskアプリの実装構成はどうしますか？
(How should the Flask application code be structured?)

A) **シングルファイル** — `app.py` 1ファイルに全ロジック（初心者向け、最もシンプル）
   Single file — all logic in one app.py (beginner-friendly, simplest)

B) **パッケージ構成** — `app/__init__.py` + ルート別ファイル（Blueprints）（実務に近い構成）
   Package structure — app/__init__.py + Blueprint files (more production-like)

C) Other (please describe after [Answer]: tag below)

[Answer]: C. ベストプラクティスに従う

---

### Question 4
フロントエンドHTMLページのデザインテーマはどのようにしますか？
(What design theme should the frontend HTML page use?)

A) **AWS風デザイン** — AWSカラー（オレンジ/グレー）を使ったシンプルなページ
   AWS-themed — simple page with AWS colors (orange/gray)

B) **Kubernetes風デザイン** — K8sカラー（ブルー）とK8sロゴ的な要素を取り入れたページ
   Kubernetes-themed — page with K8s colors (blue) and K8s-inspired elements

C) **ニュートラル** — 特定ブランドに依存しないシンプルなページ（白/グレー）
   Neutral — simple page not tied to any brand (white/gray)

D) Other (please describe after [Answer]: tag below)

[Answer]: D. モダンでおしゃれなデザイン。ただし、特定のブランドに依存しない

---

回答が完了したら「完了」とお知らせください。
