# NFR Design Plan — Unit 1: Sample Application

## Plan Checklist

- [x] Q&A: NFRデザイン判断事項を確認
- [x] nfr-design-patterns.md: 適用するNFRパターンの定義
- [x] logical-components.md: 論理コンポーネントの定義

---

## NFR Design Questions

---

### Question 1
Nginxの設定ファイル(`nginx.conf`)をどのように管理しますか？
(How should nginx.conf be managed?)

A) **Kubernetes ConfigMap** — Helm chart の ConfigMap として管理し、Pod にマウント
   （K8s ConfigMap の使い方を学べる。設定変更時にイメージ再ビルド不要）
   Kubernetes ConfigMap — managed as Helm chart ConfigMap, mounted into Pod

B) **Dockerイメージに組み込み** — `COPY nginx.conf` でイメージに直接含める
   （シンプルなDockerfile。K8sの設定管理は他のリソースで学ぶ）
   Embedded in Docker image — simple COPY in Dockerfile

C) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 2
フロントエンドJavaScriptのAPIエラー時のリトライ戦略はどうしますか？
(What retry strategy should the frontend JavaScript use on API error?)

A) **次のインターバルで自動リトライ** — エラー時は何もせず、次の5秒後のインターバルで再試行
   Auto-retry on next interval — do nothing on error, retry after 5 seconds

B) **指数バックオフ** — 1秒→2秒→4秒→最大30秒と待機時間を増加させて再試行
   Exponential backoff — 1s→2s→4s up to 30s max

C) Other (please describe after [Answer]: tag below)

[Answer]: B

---

回答が完了したら「完了」とお知らせください。
