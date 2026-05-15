# NFR Requirements Plan — Unit 3: Kubernetes Deployment

## Unit Context
- **Unit**: kubernetes-deployment
- **Scope**: Helm charts (frontend + backend), AWS LB Controller, Ingress, GitHub Actions CI/CD
- **Functional Design**: SKIPPED (デプロイ設定のみ)
- **NFR Design**: SKIPPED (要件が明確なため)
- **Infrastructure Design**: SKIPPED (Unit 2で定義済み)
- **Reference**: requirements.md FR-04, FR-05, FR-06, FR-07, NFR-01〜NFR-05

---

## NFR Assessment Steps

- [x] Step 1: Analyze unit scope
- [x] Step 2: Identify NFR categories
- [x] Step 3: Ask clarifying questions
- [x] Step 4: Generate NFR requirements artifacts

---

## NFR Clarifying Questions

各 `[Answer]:` の後に回答を記入し、「完了しました」と送信してください。

---

### Q1: [Scalability] Pod レプリカ数
frontend と backend の通常時のレプリカ数を教えてください。

A. frontend: 1, backend: 1（最低コスト、学習用）
B. frontend: 2, backend: 2（ローリングアップデート体験のため最低2推奨）
C. AI推奨

[Answer]:　A

---

### Q2: [Performance] Pod リソース制限
各 Pod の CPU/Memory の requests と limits を教えてください。

A. 最小設定（requests: cpu=50m/mem=64Mi, limits: cpu=200m/mem=128Mi）
B. 標準設定（requests: cpu=100m/mem=128Mi, limits: cpu=500m/mem=256Mi）
C. AI推奨（t3.small の容量を考慮した適切な値に決定）

[Answer]: C

---

### Q3: [Availability] ヘルスチェック設定
Liveness/Readiness Probe の設定方針を教えてください。

A. HTTP Probe のみ（/health エンドポイントを使用）
B. HTTP Probe + 適切な initialDelaySeconds/periodSeconds 設定
C. AI推奨

[Answer]: C

---

### Q4: [Security] RBAC 設定
Kubernetes RBAC の実装範囲を教えてください。

A. ServiceAccount のみ作成（デフォルト権限）
B. ServiceAccount + 専用 RBAC ロール定義（読み取り専用権限等）
C. AI推奨（Level 1 の学習目的として適切なスコープに決定）

[Answer]: C

---

### Q5: [Networking] Ingress パスルーティング
フロントエンドとバックエンドのIngress パスルーティングを教えてください。

A. `/` → frontend, `/api/` → backend（同一ドメインでパス分割）
B. サブドメイン分割（frontend.example.com / api.example.com）
C. AI推奨

[Answer]: C

---

### Q6: [Security] GitHub Actions OIDC — GitHubリポジトリ情報
GitHub Actions から AWS に OIDC 認証するために必要な情報を教えてください。

A. 後で設定する（今はプレースホルダーで生成）
B. 今すぐ指定する（GitHubユーザー名/組織名とリポジトリ名を記入）

[Answer]: A

---

### Q7: [Reliability] Rolling Update 戦略
Helm デプロイ時のローリングアップデート設定を教えてください。

A. Kubernetes デフォルト（maxSurge: 25%, maxUnavailable: 25%）
B. ゼロダウンタイム設定（maxSurge: 1, maxUnavailable: 0）
C. AI推奨

[Answer]: C

---

### Q8: [Maintainability] Helm Chart バージョン管理
Helm Chart のバージョン管理方針を教えてください（Chart.yaml の version/appVersion）。

A. `version: 0.1.0`, `appVersion: "latest"`（シンプル）
B. `version: 0.1.0`, `appVersion: "1.0.0"`（固定バージョン）
C. AI推奨（ハンズオン向けベストプラクティス）

[Answer]: C
