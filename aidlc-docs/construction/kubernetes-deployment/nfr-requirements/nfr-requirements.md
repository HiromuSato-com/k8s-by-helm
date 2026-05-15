# NFR Requirements — Unit 3: Kubernetes Deployment

## Decisions Summary

| # | Question | Answer | Decision |
|---|---|---|---|
| Q1 | Podレプリカ数 | A | frontend: 1, backend: 1 |
| Q2 | リソース制限 | C(AI) | Backend: 100m/300m CPU, 128Mi/256Mi Mem / Frontend: 50m/200m, 64Mi/128Mi |
| Q3 | ヘルスチェック | C(AI) | HTTP `/health` Probe + initialDelay設定 |
| Q4 | RBAC | C(AI) | ServiceAccountのみ (Level 2+でRole/RoleBinding追加) |
| Q5 | Ingressルーティング | C(AI) | パスベース: `/` → frontend, `/api/` → backend |
| Q6 | GitHub OIDC | A | プレースホルダーで生成 |
| Q7 | Rolling Update | C(AI) | ゼロダウンタイム: maxSurge=1, maxUnavailable=0 |
| Q8 | Helmバージョン | C(AI) | chart: 0.1.0, appVersion: "latest" |

---

## 1. Scalability (NFR-01 コスト最適化)

### Pod レプリカ数
| Pod | Replicas | Rationale |
|---|---|---|
| frontend | 1 | コスト最小化、t3.small × 1ノードに収まる |
| backend | 1 | 同上 |

**values.yaml で変数化**: `replicaCount: 1` → Level 2でHPA追加可能

---

## 2. Performance (NFR-03 再現性)

### リソース制限 (t3.small: 2vCPU / 2GB RAM 考慮)

| Pod | CPU Request | CPU Limit | Mem Request | Mem Limit |
|---|---|---|---|---|
| backend | 100m | 300m | 128Mi | 256Mi |
| frontend | 50m | 200m | 64Mi | 128Mi |

**設計根拠** (t3.small 2GB):
- システムオーバーヘッド: ~500MB (kube-proxy, coredns, vpc-cni, etc.)
- 利用可能: ~1.5GB
- backend + frontend 合計Mem request: 192Mi → 余裕あり
- CPU request合計: 150m / 2000m → スケジューリング問題なし

---

## 3. Availability

### Liveness / Readiness Probe

**Backend** (Flask, ポート5000):
```yaml
livenessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 10
  periodSeconds: 30
  failureThreshold: 3

readinessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 5
  periodSeconds: 10
  failureThreshold: 3
```

**Frontend** (Nginx, ポート80):
```yaml
livenessProbe:
  httpGet:
    path: /
    port: 80
  initialDelaySeconds: 5
  periodSeconds: 30
  failureThreshold: 3

readinessProbe:
  httpGet:
    path: /
    port: 80
  initialDelaySeconds: 3
  periodSeconds: 10
  failureThreshold: 3
```

---

## 4. Security (FR-06)

### RBAC 設計
- **Level 1**: ServiceAccount のみ作成（`backend`, `frontend`）
- PodはK8s APIにアクセスしないため追加権限不要
- `automountServiceAccountToken: false` で不要なトークンマウントを無効化
- **Level 2+ 拡張**: Role/RoleBinding をdocsで説明

### GitHub Actions OIDC (プレースホルダー)
```yaml
# .github/workflows内のIAMロールARNはプレースホルダーで生成
# ユーザーがワークフロー実行前に以下を設定:
#   secrets.AWS_ROLE_ARN → terraform output lb_controller_role_arn の値を参考にした専用ロール
#   secrets.AWS_REGION   → ap-northeast-1
```

**GitHub Actions用IAMロール** (Unit 2のTerraformで追加: Level 2+課題として文書化):
- Trust Policy: `token.actions.githubusercontent.com` OIDC
- Permissions: `ecr:*`, `eks:DescribeCluster`, `sts:AssumeRole`

---

## 5. Networking

### Ingress パスベースルーティング
```
Internet → ALB → Ingress
  path: /        → frontend Service (port 80) [ClusterIP]
  path: /api/    → backend Service (port 5000) [ClusterIP]
```

**Service タイプ**: ClusterIP (Ingress経由でのみ公開)

**Nginx プロキシ設定** (frontend ConfigMap):
- `location /api/` → `proxy_pass http://backend-service:5000/api/`
- これにより `index.html` の `fetch("/api/hello")` が動作

---

## 6. Reliability

### Rolling Update 戦略 (ゼロダウンタイム)
```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxSurge: 1        # 新旧Pod同時に最大2台
    maxUnavailable: 0  # 常に既存レプリカ数を維持
```

**学習価値**: `helm upgrade` 実行時に `kubectl get pods -w` で Pod の入れ替わりが観察できる

---

## 7. Maintainability

### Helm Chart バージョン管理
```yaml
# Chart.yaml
version: 0.1.0       # Chart自体のバージョン (semver)
appVersion: "latest"  # デフォルト値、values.yamlのimage.tagで上書き
```

**Image Tag 管理**:
- `values.yaml`: `image.tag: "latest"` (デフォルト)
- `helm upgrade --set image.tag=<GIT_SHA>` でCI/CDから特定バージョンをデプロイ
