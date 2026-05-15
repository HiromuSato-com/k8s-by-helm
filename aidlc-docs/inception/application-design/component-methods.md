# Component Methods & Interfaces
# Helm + Kubernetes on AWS EKS Hands-on Guide

---

## 1. Backend Component (Python Flask)

### HTTP API Endpoints

#### Level 1 (Beginner)

| Method | Path | Request | Response | Description |
|---|---|---|---|---|
| GET | `/health` | - | `{"status":"ok","service":"backend"}` | Liveness/Readiness probe |
| GET | `/api/hello` | - | See below | 動作確認用エンドポイント |

**GET /api/hello レスポンス例:**
```json
{
  "message": "Hello from EKS!",
  "version": "1.0.0",
  "pod_name": "backend-7d4f9b-xkp2m",
  "namespace": "handson",
  "node": "ip-10-0-1-42.ap-northeast-1.compute.internal"
}
```

#### Level 2+ (Intermediate/Advanced - 将来拡張)

| Method | Path | Request Body | Response | Description |
|---|---|---|---|---|
| GET | `/api/todos` | - | `[{"id":1,"title":"..","done":false}]` | TODO一覧取得 |
| POST | `/api/todos` | `{"title":"..."}` | `{"id":2,"title":"..","done":false}` | TODO作成 |
| PUT | `/api/todos/<id>` | `{"done":true}` | `{"id":1,"title":"..","done":true}` | TODO更新 |
| DELETE | `/api/todos/<id>` | - | `{"message":"deleted"}` | TODO削除 |

### Python Functions (Internal)

| Function | Signature | Description |
|---|---|---|
| `create_app()` | `() -> Flask` | Flaskアプリインスタンス生成 |
| `health_check()` | `() -> dict` | ヘルスチェックレスポンス生成 |
| `hello()` | `() -> dict` | EKS環境情報レスポンス生成 |
| `get_pod_info()` | `() -> dict` | K8s環境変数からPod情報取得 |

---

## 2. Frontend Component (Nginx)

### HTTP Endpoints (Nginx配信)

| Method | Path | Response | Description |
|---|---|---|---|
| GET | `/` | `index.html` | メインページ |
| GET | `/static/*` | Static files | CSS/JS/画像 |

### HTML/JS Interface (Level 1)

**`index.html` の機能:**
- バックエンドの `/api/hello` をfetchして結果を表示
- ページ上に以下を表示: message、pod_name、namespace

**JavaScript関数:**
| Function | Signature | Description |
|---|---|---|
| `fetchHello()` | `async () -> void` | `/api/hello` を呼び出しDOMに結果を表示 |
| `displayError()` | `(error: Error) -> void` | エラーメッセージの表示 |

---

## 3. Terraform Module Interfaces

### module "vpc"

**Input Variables:**
| Variable | Type | Required | Default | Description |
|---|---|---|---|---|
| `aws_region` | string | yes | - | AWSリージョン |
| `cluster_name` | string | yes | - | EKSクラスター名（タグ用） |
| `vpc_cidr` | string | no | `"10.0.0.0/16"` | VPC CIDR |
| `azs` | list(string) | no | 2 AZs | 使用するAvailability Zones |

**Outputs:**
| Output | Type | Description |
|---|---|---|
| `vpc_id` | string | VPC ID |
| `private_subnet_ids` | list(string) | プライベートサブネットID |
| `public_subnet_ids` | list(string) | パブリックサブネットID |

---

### module "eks"

**Input Variables:**
| Variable | Type | Required | Default | Description |
|---|---|---|---|---|
| `cluster_name` | string | yes | - | EKSクラスター名 |
| `cluster_version` | string | no | `"1.29"` | Kubernetesバージョン |
| `vpc_id` | string | yes | - | VPC ID (from vpc module) |
| `subnet_ids` | list(string) | yes | - | サブネットIDs (from vpc module) |
| `node_instance_type` | string | no | `"t3.small"` | ノードインスタンスタイプ |
| `node_min_size` | number | no | `1` | 最小ノード数 |
| `node_max_size` | number | no | `3` | 最大ノード数 |
| `node_desired_size` | number | no | `2` | 希望ノード数 |

**Outputs:**
| Output | Type | Description |
|---|---|---|
| `cluster_name` | string | EKSクラスター名 |
| `cluster_endpoint` | string | EKS APIエンドポイント |
| `cluster_ca` | string | クラスターCA証明書 |
| `oidc_provider_arn` | string | OIDC Provider ARN (IRSA用) |

---

### module "iam"

**Input Variables:**
| Variable | Type | Required | Description |
|---|---|---|---|
| `cluster_name` | string | yes | EKSクラスター名 |
| `oidc_provider_arn` | string | yes | OIDC Provider ARN |
| `aws_lb_controller_namespace` | string | no | AWS LB Controller用namespace |

**Outputs:**
| Output | Type | Description |
|---|---|---|
| `eks_cluster_role_arn` | string | EKSクラスターIAMロール |
| `eks_node_role_arn` | string | EKSノードグループIAMロール |
| `aws_lb_controller_role_arn` | string | AWS LB Controller用IRSAロール |

---

### module "ecr"

**Input Variables:**
| Variable | Type | Required | Default | Description |
|---|---|---|---|---|
| `repository_names` | list(string) | yes | - | ECRリポジトリ名のリスト |
| `image_tag_mutability` | string | no | `"MUTABLE"` | タグの変更可否 |
| `scan_on_push` | bool | no | `true` | プッシュ時スキャン |

**Outputs:**
| Output | Type | Description |
|---|---|---|
| `repository_urls` | map(string) | リポジトリ名 → URL のマップ |

---

## 4. Helm Chart Values Interfaces

### helm/frontend/values.yaml

| Key | Type | Default | Description |
|---|---|---|---|
| `image.repository` | string | - | ECR frontend リポジトリURL |
| `image.tag` | string | `"latest"` | イメージタグ |
| `replicaCount` | int | `1` | レプリカ数 |
| `service.type` | string | `"ClusterIP"` | Serviceタイプ |
| `service.port` | int | `80` | Serviceポート |
| `resources.requests.cpu` | string | `"50m"` | CPU要求 |
| `resources.requests.memory` | string | `"64Mi"` | メモリ要求 |
| `resources.limits.cpu` | string | `"200m"` | CPU上限 |
| `resources.limits.memory` | string | `"128Mi"` | メモリ上限 |

### helm/backend/values.yaml

| Key | Type | Default | Description |
|---|---|---|---|
| `image.repository` | string | - | ECR backend リポジトリURL |
| `image.tag` | string | `"latest"` | イメージタグ |
| `replicaCount` | int | `1` | レプリカ数 |
| `service.type` | string | `"ClusterIP"` | Serviceタイプ |
| `service.port` | int | `5000` | Serviceポート |
| `resources.requests.cpu` | string | `"100m"` | CPU要求 |
| `resources.requests.memory` | string | `"128Mi"` | メモリ要求 |
| `resources.limits.cpu` | string | `"500m"` | CPU上限 |
| `resources.limits.memory` | string | `"256Mi"` | メモリ上限 |

---

## 5. GitHub Actions Workflow Interface

### build-push.yml

**Inputs (triggers):**
- Push to `main` branch
- Push tags matching `v*`

**Steps:**
| Step | Action | Description |
|---|---|---|
| `checkout` | `actions/checkout@v4` | コードチェックアウト |
| `configure-aws` | `aws-actions/configure-aws-credentials@v4` | OIDC認証でAWS認証 |
| `login-ecr` | `aws-actions/amazon-ecr-login@v2` | ECRログイン |
| `build-push-frontend` | `docker build + push` | frontendイメージビルド&プッシュ |
| `build-push-backend` | `docker build + push` | backendイメージビルド&プッシュ |

**Environment Variables/Secrets:**
| Name | Type | Description |
|---|---|---|
| `AWS_REGION` | var | AWSリージョン |
| `AWS_ACCOUNT_ID` | var | AWSアカウントID |
| `EKS_CLUSTER_NAME` | var | EKSクラスター名 |
| `AWS_ROLE_ARN` | secret | OIDC GitHub Actions用IAMロール |

### deploy.yml

**Steps:**
| Step | Action | Description |
|---|---|---|
| `setup-kubectl` | `azure/setup-kubectl@v4` | kubectlインストール |
| `setup-helm` | `azure/setup-helm@v4` | Helmインストール |
| `update-kubeconfig` | `aws eks update-kubeconfig` | EKSアクセス設定 |
| `helm-deploy-frontend` | `helm upgrade --install` | frontendデプロイ |
| `helm-deploy-backend` | `helm upgrade --install` | backendデプロイ |
