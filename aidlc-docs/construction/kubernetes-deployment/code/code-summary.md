# Code Summary — Unit 3: Kubernetes Deployment

## Generated Files (17 total)

### Backend Helm Chart (`level-1/helm/backend/`)

| File | Description |
|---|---|
| `Chart.yaml` | Chart metadata — apiVersion: v2, version: 0.1.0 |
| `values.yaml` | Default values — resources, probes, service, serviceAccount |
| `templates/_helpers.tpl` | Named templates — fullname, labels, selectorLabels, serviceAccountName |
| `templates/serviceaccount.yaml` | ServiceAccount — automountServiceAccountToken: false |
| `templates/deployment.yaml` | Deployment — Downward API env vars, HTTP probes, rolling update |
| `templates/service.yaml` | Service — ClusterIP, port 5000 |

### Frontend Helm Chart (`level-1/helm/frontend/`)

| File | Description |
|---|---|
| `Chart.yaml` | Chart metadata — apiVersion: v2, version: 0.1.0 |
| `values.yaml` | Default values — resources, probes, ingress annotations, backendServiceName |
| `templates/_helpers.tpl` | Named templates — fullname, labels, selectorLabels, serviceAccountName |
| `templates/serviceaccount.yaml` | ServiceAccount — automountServiceAccountToken: false |
| `templates/configmap.yaml` | nginx.conf — gzip, proxy_pass /api/ → backend service |
| `templates/deployment.yaml` | Deployment — ConfigMap volume mount, HTTP probes, rolling update |
| `templates/service.yaml` | Service — ClusterIP, port 80 |
| `templates/ingress.yaml` | Ingress — ALB annotations, path-based routing |

### GitHub Actions (`.github/workflows/`)

| File | Description |
|---|---|
| `build-push.yml` | Push to main → OIDC auth → Docker build → ECR push (backend + frontend) |
| `deploy.yml` | workflow_run 完了後 → OIDC auth → kubeconfig → helm upgrade --install |

---

## Helm Chart Design Summary

### Backend Chart
- **Service**: ClusterIP on port 5000 — クラスター内部からのみアクセス可能
- **Downward API**: POD_NAME / POD_NAMESPACE / POD_IP / NODE_NAME を環境変数として注入
  - `/api/hello` レスポンスにデプロイ確認情報として含まれる
- **Health check**: HTTP GET `/health` on port 5000
- **Security**: ServiceAccount with `automountServiceAccountToken: false`
- **Rolling update**: maxSurge=1, maxUnavailable=0 — ダウンタイムゼロ

### Frontend Chart
- **Service**: ClusterIP on port 80 — Ingress 経由でのみ外部公開
- **nginx.conf**: ConfigMap でマウント — `/api/` へのリクエストを backend Service へ proxy_pass
  - `backendServiceName` / `backendServicePort` は values.yaml で上書き可能
- **Ingress**: ALB (internet-facing, ip target-type)
  - `/api/` → backend Service (port 5000)
  - `/` → frontend Service (port 80)
  - `ingressClassName: alb` + annotations で AWS Load Balancer Controller が制御
- **Health check**: HTTP GET `/` on port 80

### Rolling Update Strategy (両チャート共通)
```
maxSurge: 1        # 最大で1 Pod 余分に起動
maxUnavailable: 0  # Pod の停止は0 (ゼロダウンタイム)
```

---

## GitHub Actions 設定手順 — プレースホルダー置き換え箇所

`build-push.yml` および `deploy.yml` の `env:` セクションを環境に合わせて設定する。

### 1. GitHub Secrets の設定

| Secret Name | 値 | 取得方法 |
|---|---|---|
| `AWS_ROLE_ARN` | IRSA ロールの ARN | `terraform output iam_github_actions_role_arn` |

### 2. 環境変数の設定 (両ファイル共通)

| 変数 | 説明 | 取得方法 |
|---|---|---|
| `AWS_REGION` | AWS リージョン | `terraform.tfvars` の `aws_region` |
| `ECR_BACKEND_REPO` | Backend ECR URL | `terraform output ecr_backend_url` |
| `ECR_FRONTEND_REPO` | Frontend ECR URL | `terraform output ecr_frontend_url` |

### 3. `deploy.yml` 追加設定

| 変数 | 説明 | 取得方法 |
|---|---|---|
| `EKS_CLUSTER_NAME` | EKS クラスター名 | `terraform output cluster_name` |

### 4. GitHub OIDC Provider 設定

GitHub Actions が AWS OIDC 認証を使うには IAM OIDC プロバイダーと信頼ポリシーが必要。
Terraform `module.iam` がこれを自動作成する。
信頼ポリシーのリポジトリ名は `terraform.tfvars` の `github_repo` 変数に設定する。

---

## Unit 4 (Documentation) への引き継ぎ情報

Unit 4 で作成するドキュメント (`level-1/docs/`) に以下を含める:

### Chapter 04: Helm チャートのデプロイ
- `helm upgrade --install` コマンド例
- `--set image.repository` / `--set image.tag` の使い方
- `kubectl get pods`, `kubectl logs` での確認方法
- Ingress ALB DNS 名の確認 (`kubectl get ingress`)

### Chapter 05: CI/CD パイプライン
- GitHub Secrets 設定手順 (`AWS_ROLE_ARN`)
- `build-push.yml` の環境変数置き換え手順
- `deploy.yml` の環境変数置き換え手順
- GitHub Actions OIDC: AWS コンソールでの信頼ポリシー確認方法

### Chapter 06: 動作確認
- `curl http://<ALB-DNS>/api/hello` でのレスポンス確認
- ブラウザでの frontend アクセス確認
- Downward API 情報 (Pod名/IP) がレスポンスに含まれることの確認
