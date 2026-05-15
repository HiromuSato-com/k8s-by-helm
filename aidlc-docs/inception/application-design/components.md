# Application Components
# Helm + Kubernetes on AWS EKS Hands-on Guide

## Design Decisions Summary
| Decision | Choice | Rationale |
|---|---|---|
| Helmチャート構成 | Level 1=個別チャート / Level 2+=アンブレラチャート | 段階的学習 |
| コンテナレジストリ | Amazon ECR | 本番構成に近い、IAM統合 |
| Terraform構成 | モジュール分割 (vpc/eks/iam/ecr) | 再利用性・学習効果 |
| フロントエンド通信 | 単一Ingress + パスベースルーティング | コスト最適化、L7ルーティング学習 |
| Namespace | カスタム (`handson`) | ベストプラクティス |
| Backend API | Level 1=最小構成 / Level 2+=CRUD | 段階的学習 |
| Frontend役割 | 静的HTML配信のみ (Nginxはプロキシ不要) | Ingressがルーティング担当 |

---

## Component Catalog

### 1. Frontend Component
| Attribute | Value |
|---|---|
| **Name** | `frontend` |
| **Type** | Webコンテナ |
| **Technology** | nginx:alpine |
| **Port** | 80 |
| **Namespace** | `handson` |

**Responsibilities:**
- 静的HTML/CSS/JSページの配信
- K8sのReadiness/Livenessプローブへの応答
- Helmチャートによるデプロイ設定（Level 1: 個別チャート）

**What it does NOT do:**
- バックエンドAPIへのプロキシ（IngressがALBレベルで処理）
- セッション管理
- データ永続化

---

### 2. Backend Component
| Attribute | Value |
|---|---|
| **Name** | `backend` |
| **Type** | API コンテナ |
| **Technology** | Python 3.11 + Flask |
| **Port** | 5000 |
| **Namespace** | `handson` |

**Responsibilities:**
- REST APIエンドポイントの提供
- ヘルスチェックエンドポイントの応答
- K8sのReadiness/Livenessプローブへの応答
- Helmチャートによるデプロイ設定（Level 1: 個別チャート）

**Level 1エンドポイント:**
- `GET /health` → ヘルスチェック
- `GET /api/hello` → シンプルなレスポンス（ポッド名、バージョン含む）

**Level 2+エンドポイント（将来拡張）:**
- `GET/POST/PUT/DELETE /api/todos` → TODOリストCRUD

---

### 3. Amazon ECR (Container Registry)
| Attribute | Value |
|---|---|
| **Name** | `container-registry` |
| **Type** | AWSマネージドサービス |
| **Technology** | Amazon Elastic Container Registry |
| **Managed by** | Terraform (ecr module) |

**Responsibilities:**
- frontendコンテナイメージの保存・管理
- backendコンテナイメージの保存・管理
- IAMベースのアクセス制御
- イメージのライフサイクルポリシー管理

**ECRリポジトリ:**
- `k8s-handson/frontend`
- `k8s-handson/backend`

---

### 4. Terraform Infrastructure Modules
| Attribute | Value |
|---|---|
| **Name** | `terraform-infra` |
| **Type** | Infrastructure as Code |
| **Technology** | Terraform >= 1.5.0 |
| **Structure** | モジュール分割 |

**Sub-modules:**

#### 4a. vpc module
- **責務**: VPC、パブリック/プライベートサブネット、Internet Gateway、NAT Gateway
- **出力**: vpc_id、subnet_ids

#### 4b. eks module
- **責務**: EKSクラスター、マネージドノードグループ、クラスターアドオン
- **依存**: vpc module
- **出力**: cluster_name、cluster_endpoint、kubeconfig

#### 4c. iam module
- **責務**: EKSサービスロール、ノードグループロール、IRSA (IAM Roles for Service Accounts)
- **依存**: eks module
- **出力**: role_arns

#### 4d. ecr module
- **責務**: ECRリポジトリ（frontend、backend）
- **依存**: なし（独立モジュール）
- **出力**: repository_urls

---

### 5. Helm Charts
| Attribute | Value |
|---|---|
| **Name** | `helm-charts` |
| **Type** | Kubernetes Package Manager |
| **Technology** | Helm >= 3.12 |
| **Level 1** | 個別チャート（frontend, backend） |
| **Level 2+** | アンブレラチャート（myapp） |

**Level 1チャート構成:**
- `helm/frontend/` — Nginxデプロイ用チャート
- `helm/backend/` — Flask APIデプロイ用チャート

**共通チャート（全レベル）:**
- `helm/aws-lb-controller/` — AWS Load Balancer Controller (公式チャート使用)

**Level 2+チャート（将来拡張）:**
- `helm/myapp/` — アンブレラチャート（frontend/backendをサブチャートとして含む）

---

### 6. AWS Application Load Balancer (Ingress)
| Attribute | Value |
|---|---|
| **Name** | `alb-ingress` |
| **Type** | AWSマネージドロードバランサー |
| **Technology** | AWS ALB + AWS Load Balancer Controller |
| **Routing** | パスベースルーティング |

**Responsibilities:**
- `/` → frontend Service（ClusterIP）へルーティング
- `/api` → backend Service（ClusterIP）へルーティング
- TLS終端（Level 2+で追加予定）
- ヘルスチェック

---

### 7. GitHub Actions CI/CD Pipeline
| Attribute | Value |
|---|---|
| **Name** | `cicd-pipeline` |
| **Type** | CI/CDパイプライン |
| **Technology** | GitHub Actions |
| **Trigger** | mainブランチへのpush |

**Responsibilities:**
- Dockerイメージのビルド（frontend、backend）
- Amazon ECRへのプッシュ
- EKSへのHelmデプロイ（helm upgrade --install）
- OIDCによるAWS認証（シークレット不要）

**Workflow files:**
- `.github/workflows/build-push.yml` — ビルド&プッシュ
- `.github/workflows/deploy.yml` — デプロイ (or 統合)

---

### 8. Hands-on Documentation
| Attribute | Value |
|---|---|
| **Name** | `documentation` |
| **Type** | 学習コンテンツ |
| **Technology** | Markdown |
| **Location** | `level-1/docs/` |

**Responsibilities:**
- ステップバイステップの手順書（9章構成）
- コマンド実行例と期待出力の提供
- トラブルシューティングガイド
- コスト計算とクリーンアップ手順

---

## Component Inventory Summary

| # | Component | Type | Technology | Namespace/Scope |
|---|---|---|---|---|
| 1 | frontend | Web Container | nginx:alpine | K8s: handson |
| 2 | backend | API Container | Python Flask | K8s: handson |
| 3 | container-registry | AWS Service | Amazon ECR | AWS Account |
| 4 | terraform-infra | IaC | Terraform | AWS Account |
| 5 | helm-charts | K8s Packaging | Helm 3.x | K8s Cluster |
| 6 | alb-ingress | Load Balancer | AWS ALB | AWS/K8s |
| 7 | cicd-pipeline | CI/CD | GitHub Actions | GitHub |
| 8 | documentation | Content | Markdown | Repository |
