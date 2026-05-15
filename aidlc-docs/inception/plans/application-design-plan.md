# Application Design Plan
# Helm + Kubernetes on AWS EKS Hands-on Guide

## Design Scope
このプロジェクトは以下の5つの主要コンポーネント群で構成される:
1. **Sample Application** — Python Flask (Backend) + Nginx Static HTML (Frontend)
2. **Container Infrastructure** — Amazon ECR / Docker イメージ管理
3. **AWS Infrastructure** — Terraform による EKS クラスター (VPC, EKS, IAM)
4. **Helm Charts** — Kubernetes デプロイ設定
5. **CI/CD Pipeline** — GitHub Actions ワークフロー

---

## Design Plan Checklist

- [ ] Q&A: 設計上の重要な判断事項をユーザーと確認
- [ ] components.md: 主要コンポーネントと責務を定義
- [ ] component-methods.md: コンポーネントのメソッド/関数シグネチャを定義
- [ ] services.md: サービスレイヤーとオーケストレーションパターンを定義
- [ ] component-dependency.md: コンポーネント間の依存関係とデータフローを定義
- [ ] application-design.md: 全設計ドキュメントの統合版を作成

---

## Design Questions

以下の質問に回答してください。各 `[Answer]:` タグの後に選択肢の英字を記入してください。

---

### Question 1
Helmチャートの構成はどのようにしますか？
(How should the Helm chart structure be organized?)

A) **個別チャート** — frontendチャートとbackendチャートを独立して管理
   Separate charts — independent frontend chart and backend chart
   (初心者向け: 各チャートがシンプルで理解しやすい)

B) **アンブレラチャート** — 1つの親チャートがfrontend/backendをサブチャートとして含む
   Umbrella chart — one parent chart with frontend/backend as subcharts
   (中上級向け: Helmの依存関係管理を学べる)

C) Other (please describe after [Answer]: tag below)

[Answer]: C. 初級者から上級者向けまで幅を持たせたい

---

### Question 2
コンテナレジストリは何を使用しますか？
(Which container registry should be used?)

A) **Amazon ECR** — AWSのマネージドレジストリ（本番運用に近い構成、IAM統合）
   Amazon ECR — AWS managed registry (production-like, IAM integration)

B) **Docker Hub** — パブリックレジストリ（セットアップが簡単、AWSアカウント不要な部分がある）
   Docker Hub — public registry (easier setup, simpler for beginners)

C) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 3
Terraformのモジュール構成はどのようにしますか？
(How should the Terraform code be structured?)

A) **フラット構成** — ルートモジュールに全リソースを定義（初心者向け、シンプル）
   Flat structure — all resources in root module (beginner-friendly, simple)

B) **モジュール分割** — VPC、EKS、IAM、ECRを別々のモジュールとして分割（再利用性が高い）
   Modular structure — separate modules for VPC, EKS, IAM, ECR (reusable)

C) **ハイブリッド** — ルートに基本構成、複雑な部分のみモジュール化（バランス型）
   Hybrid — basic in root, complex parts modularized (balanced)

D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 4
フロントエンドとバックエンドAPIの通信経路はどのようにしますか？
(How should frontend-to-backend API communication be routed?)

A) **単一Ingress + パスベースルーティング** — 1つのALBで `/` → frontend、`/api` → backendへルーティング
   Single Ingress with path-based routing — one ALB routing `/` to frontend and `/api` to backend

B) **個別LoadBalancer** — frontendとbackendそれぞれにAWSのLoadBalancerを持つ
   Separate LoadBalancers — each service has its own AWS LoadBalancer

C) Other (please describe after [Answer]: tag below)

[Answer]: A

---

### Question 5
Kubernetesのnamespace戦略はどうしますか？
(What Kubernetes namespace strategy should be used?)

A) **defaultネームスペース** — 最もシンプル（初心者に混乱が少ない）
   Default namespace — simplest approach (less confusion for beginners)

B) **カスタムネームスペース** — `handson` や `myapp` などの専用ネームスペースを作成（ベストプラクティス）
   Custom namespace — create dedicated namespace like `handson` or `myapp` (best practice)

C) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 6
バックエンドFlask APIが公開するエンドポイントはどのような構成にしますか？
(What endpoints should the Flask backend API expose?)

A) **最小構成** — `GET /health`（ヘルスチェック）と `GET /api/hello`（簡単なレスポンス）のみ
   Minimal — only `GET /health` and `GET /api/hello` (simple response)

B) **CRUD構成** — シンプルなTODOリストなど、作成・読み取り・更新・削除を含むAPI
   CRUD — simple TODO list with create/read/update/delete operations

C) Other (please describe after [Answer]: tag below)

[Answer]: 初級者から上級者まで幅を持たせたい

---

### Question 7
フロントエンドのNginxコンテナはどのような役割を担いますか？
(What role should the Nginx frontend container serve?)

A) **静的HTMLのみ** — シンプルなHTMLページをNginxで配信（Javascriptなし or 最小限）
   Static HTML only — simple HTML page served by Nginx (no or minimal JS)

B) **リバースプロキシ兼フロントエンド** — NginxがフロントエンドHTMLを配信しつつ、backendへのAPIコールをプロキシ
   Reverse proxy + frontend — Nginx serves frontend HTML and proxies API calls to backend

C) Other (please describe after [Answer]: tag below)

[Answer]: C. 今までのユーザーの回答から適切な対応をしてください。

---

回答が完了したら「完了」とお知らせください。
