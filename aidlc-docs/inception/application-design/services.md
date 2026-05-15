# Services & Orchestration
# Helm + Kubernetes on AWS EKS Hands-on Guide

---

## Service Catalog

### 1. DeploymentService (GitHub Actions CI/CD)

**Purpose**: アプリケーションのビルドからEKSデプロイまでの一連のフローをオーケストレート

**Trigger**: `main` ブランチへのpush

**Orchestration Flow:**
```
[Developer] --> git push --> [GitHub Actions]
                                    |
                    +---------------+---------------+
                    |                               |
              [Build Frontend]               [Build Backend]
              docker build -t               docker build -t
              frontend:$SHA                 backend:$SHA
                    |                               |
              [Push to ECR]                 [Push to ECR]
              frontend:$SHA                 backend:$SHA
                    |                               |
                    +---------------+---------------+
                                    |
                         [Deploy to EKS via Helm]
                         helm upgrade --install frontend
                         helm upgrade --install backend
                                    |
                         [Verify Deployment]
                         kubectl rollout status
```

**Responsibilities:**
- Docker イメージビルドの並列実行（frontend + backend）
- ECR へのイメージプッシュ
- Helm によるべき等なデプロイ（`helm upgrade --install`）
- デプロイ後のRollout確認

**Error Handling:**
- ビルド失敗 → ワークフロー停止、デプロイ不実行
- デプロイ失敗 → Helmが自動ロールバック（`--atomic` オプション）

---

### 2. IngressRoutingService (AWS ALB + K8s Ingress)

**Purpose**: 外部トラフィックをfrontend/backendサービスへパスベースでルーティング

**Managed by**: AWS Load Balancer Controller (EKSアドオン、Helmでインストール)

**Routing Rules:**
```
Internet
  |
  v
[AWS ALB: k8s-handson-ingress]
  |
  +-- Path: /     --> [frontend ClusterIP Service :80]  --> [Nginx Pod]
  |
  +-- Path: /api  --> [backend ClusterIP Service :5000] --> [Flask Pod]
```

**Kubernetes Resources:**
```yaml
Ingress (aws-load-balancer-controller)
  └── annotates ALB creation
      ├── alb.ingress.kubernetes.io/scheme: internet-facing
      ├── alb.ingress.kubernetes.io/target-type: ip
      └── alb.ingress.kubernetes.io/listen-ports: '[{"HTTP":80}]'
```

**Responsibilities:**
- ALBの作成・管理（Ingress resourceから自動プロビジョニング）
- ヘルスチェック設定（/health エンドポイントを使用）
- パスベースルーティングルール管理

---

### 3. TerraformProvisioningService

**Purpose**: AWS インフラ（VPC、EKS、IAM、ECR）の宣言的プロビジョニングとライフサイクル管理

**Execution Flow:**
```
terraform init
    |
terraform plan (変更プレビュー)
    |
terraform apply
    |
    +-- [ecr module]   → ECR repos作成（他モジュールに依存しない）
    |
    +-- [vpc module]   → VPC + サブネット作成
          |
    +-- [eks module]   → EKSクラスター作成（vpc依存）
          |
    +-- [iam module]   → IAMロール作成（eks依存）
          |
    Output: kubeconfig情報、ECR URL等
```

**State Management:**
- `terraform.tfstate`: ローカル（Level 1 簡略化）
- Level 2+: S3 + DynamoDB によるリモートstate管理

**Responsibilities:**
- インフラの宣言的定義と冪等なプロビジョニング
- モジュール間の依存関係管理
- 出力値の提供（cluster_name、ECR URLs等）

---

### 4. HelmDeploymentService

**Purpose**: Kubernetes リソースのパッケージ管理とデプロイライフサイクル管理

**Helm Release管理:**
```
[helm install / upgrade --install]
    |
    +-- Release: "frontend" (namespace: handson)
    |     └── K8s Resources: Deployment, Service, ConfigMap
    |
    +-- Release: "backend" (namespace: handson)
    |     └── K8s Resources: Deployment, Service
    |
    +-- Release: "aws-load-balancer-controller" (namespace: kube-system)
          └── K8s Resources: Deployment, ServiceAccount, RBAC, CRDs
```

**Lifecycle Operations:**
| Operation | Command | Description |
|---|---|---|
| Install | `helm install <release> <chart>` | 初回インストール |
| Upgrade | `helm upgrade <release> <chart>` | 更新 |
| Idempotent Deploy | `helm upgrade --install` | インストールまたは更新 |
| Rollback | `helm rollback <release> <revision>` | 前バージョンに戻す |
| Uninstall | `helm uninstall <release>` | 削除 |

**Responsibilities:**
- Helm チャートのレンダリングとK8sリソース適用
- リリース履歴管理
- ロールバック機能の提供
- values.yaml によるカスタマイズ

---

## Service Interaction Summary

```
+------------------+     push      +------------------+
|    Developer     |-------------->|   GitHub (repo)  |
+------------------+               +------------------+
                                          |
                                    GitHub Actions
                                    (CI/CD trigger)
                                          |
                         +----------------+----------------+
                         |                                 |
                   [Build & Push]                   [Deploy]
                   ECR frontend                   helm upgrade
                   ECR backend                    --install
                         |                                 |
                  +------+------+               +----------+----------+
                  |             |               |                     |
               [ECR]        [ECR]          [EKS frontend]      [EKS backend]
               frontend    backend          Nginx Pod            Flask Pod
                                                |                     |
                                         +------+------+              |
                                         |             |              |
                                    [ALB Ingress]      |              |
                                    /  --> frontend     |              |
                                    /api --> backend----+              |
                                         |                             |
                                     [Internet] <-------- users
```
