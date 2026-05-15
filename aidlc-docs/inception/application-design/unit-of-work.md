# Unit of Work Definitions
# Helm + Kubernetes on AWS EKS Hands-on Guide

## Decomposition Summary

| # | Unit Name | Scope | Sequence | Docs Timing |
|---|---|---|---|---|
| 1 | Sample Application | app/frontend + app/backend | 1st | Parallel |
| 2 | Infrastructure | terraform/ (ECR先行 → VPC+EKS+IAM) | 2nd | Parallel |
| 3 | Kubernetes Deployment | helm/ + .github/workflows/ | 3rd | Parallel |
| 4 | Hands-on Documentation | level-1/docs/ (9章) | Parallel with 1-3 | — |

**Implementation Order**: Unit 1 → Unit 2 → Unit 3 → Unit 4 (documentation woven throughout)

---

## Unit 1: Sample Application

### Identity
- **Unit Name**: `sample-application`
- **Type**: Application Code
- **Sequence**: 1st (ローカルでビルド・テストが可能なため先行)

### Scope
| Item | Included |
|---|---|
| `level-1/app/frontend/` | Yes — Nginx + 静的HTML/JS |
| `level-1/app/backend/` | Yes — Python Flask REST API |
| Docker イメージビルド | Yes |
| ECRへのプッシュ手順 | Yes (手動手順、CI/CD自動化はUnit 3) |

### Responsibilities
- Python Flask アプリケーションの実装
  - `GET /health` — ヘルスチェックエンドポイント
  - `GET /api/hello` — EKS環境情報レスポンス（pod名、namespace含む）
- Nginx 静的HTMLフロントエンドの実装
  - `index.html` — `/api/hello` を呼び出してPod情報を表示
- 各コンポーネントの `Dockerfile` 作成
- ローカルビルド・動作確認手順

### Construction Phase Plan
| Stage | Execute? | Rationale |
|---|---|---|
| Functional Design | YES | Flask APIエンドポイント設計、Nginxコンフィグ定義が必要 |
| NFR Requirements | YES | Dockerベストプラクティス、リソース見積もり |
| NFR Design | YES | コンテナセキュリティ、イメージサイズ最適化 |
| Infrastructure Design | NO | インフラはUnit 2で担当 |
| Code Generation | YES (always) | |

### Key Deliverables
```
level-1/app/
├── frontend/
│   ├── Dockerfile
│   ├── nginx.conf
│   └── html/
│       └── index.html
└── backend/
    ├── Dockerfile
    ├── requirements.txt
    └── app.py
```

---

## Unit 2: Infrastructure

### Identity
- **Unit Name**: `infrastructure`
- **Type**: Infrastructure as Code
- **Sequence**: 2nd (サンプルアプリのコンテナイメージをECRにプッシュするため)

### Scope
| Item | Included |
|---|---|
| `level-1/terraform/modules/ecr/` | Yes — Stage 1 (先行適用) |
| `level-1/terraform/modules/vpc/` | Yes — Stage 2 |
| `level-1/terraform/modules/eks/` | Yes — Stage 2 |
| `level-1/terraform/modules/iam/` | Yes — Stage 2 |
| `level-1/terraform/main.tf` | Yes — ルートモジュール |
| `level-1/terraform/variables.tf` | Yes |
| `level-1/terraform/outputs.tf` | Yes |
| `level-1/terraform/terraform.tfvars.example` | Yes |

### Staged Apply Strategy
```
Stage 1: terraform apply -target=module.ecr
  → ECRリポジトリが作成される
  → Unit 1のDockerイメージをECRにプッシュ可能になる

Stage 2: terraform apply
  → VPC、EKS、IAMが作成される
  → EKSクラスターにkubectlでアクセス可能になる
```

### Responsibilities
- Terraform モジュール分割構成の実装
- ECR リポジトリ（frontend, backend）のプロビジョニング
- VPC（パブリック/プライベートサブネット、NAT Gateway）のプロビジョニング
- EKS クラスター + マネージドノードグループのプロビジョニング
- IAMロール（クラスター用、ノード用、IRSA用）のプロビジョニング
- コスト最適化設定（最小ノード構成）
- `terraform.tfvars.example` による環境変数テンプレート提供

### Construction Phase Plan
| Stage | Execute? | Rationale |
|---|---|---|
| Functional Design | NO | ビジネスロジックなし（純粋なインフラ定義） |
| NFR Requirements | YES | コスト最適化、セキュリティ（IAM最小権限）、冪等性 |
| NFR Design | YES | Terraformベストプラクティス、state管理 |
| Infrastructure Design | YES | AWSリソース設計（VPC CIDR、EKSバージョン等） |
| Code Generation | YES (always) | |

### Key Deliverables
```
level-1/terraform/
├── main.tf
├── variables.tf
├── outputs.tf
├── terraform.tfvars.example
└── modules/
    ├── ecr/
    │   ├── main.tf
    │   ├── variables.tf
    │   └── outputs.tf
    ├── vpc/
    │   ├── main.tf
    │   ├── variables.tf
    │   └── outputs.tf
    ├── eks/
    │   ├── main.tf
    │   ├── variables.tf
    │   └── outputs.tf
    └── iam/
        ├── main.tf
        ├── variables.tf
        └── outputs.tf
```

---

## Unit 3: Kubernetes Deployment

### Identity
- **Unit Name**: `kubernetes-deployment`
- **Type**: K8s Configuration + CI/CD
- **Sequence**: 3rd (EKSクラスターが必要なため)

### Scope
| Item | Included |
|---|---|
| `level-1/helm/frontend/` | Yes — Nginx Helmチャート |
| `level-1/helm/backend/` | Yes — Flask Helmチャート |
| AWS Load Balancer Controller Helm設定 | Yes |
| Kubernetes Namespace設定 | Yes (`handson`) |
| Ingress設定 | Yes (パスベースルーティング) |
| `.github/workflows/build-push.yml` | Yes — Docker ビルド & ECRプッシュ |
| `.github/workflows/deploy.yml` | Yes — Helm デプロイ |
| GitHub Actions OIDC設定 | Yes |

### Responsibilities
- `helm/frontend/` チャート実装
  - Deployment, Service, ConfigMap
  - values.yaml によるカスタマイズ
- `helm/backend/` チャート実装
  - Deployment, Service
  - values.yaml によるカスタマイズ
- AWS Load Balancer Controller のインストール設定
- Ingress リソース定義（パスベースルーティング）
- GitHub Actions ワークフロー実装
  - OIDC による AWS 認証
  - Docker ビルド → ECR プッシュ → Helm デプロイ

### Construction Phase Plan
| Stage | Execute? | Rationale |
|---|---|---|
| Functional Design | NO | デプロイ設定のみ、ビジネスロジックなし |
| NFR Requirements | YES | リソース制限、ヘルスチェック、セキュリティ（RBAC） |
| NFR Design | NO | NFR要件が明確なため設計フェーズ不要 |
| Infrastructure Design | NO | インフラはUnit 2で定義済み |
| Code Generation | YES (always) | |

### Key Deliverables
```
level-1/helm/
├── frontend/
│   ├── Chart.yaml
│   ├── values.yaml
│   └── templates/
│       ├── deployment.yaml
│       ├── service.yaml
│       └── ingress.yaml
└── backend/
    ├── Chart.yaml
    ├── values.yaml
    └── templates/
        ├── deployment.yaml
        └── service.yaml

.github/workflows/
├── build-push.yml
└── deploy.yml
```

---

## Unit 4: Hands-on Documentation

### Identity
- **Unit Name**: `documentation`
- **Type**: Learning Content
- **Sequence**: Parallel with Units 1-3 (各ユニットのコード生成と同時に対応章を作成)

### Scope
| Item | Included |
|---|---|
| `README.md` (root) | Yes — 全体ナビゲーション |
| `docs/prerequisites.md` | Yes — 前提条件・ツールインストール |
| `level-1/README.md` | Yes — Level 1 ナビゲーション |
| `level-1/docs/01-setup.md` | Yes — 環境セットアップ |
| `level-1/docs/02-eks-provision.md` | Yes — EKSプロビジョニング (Unit 2対応) |
| `level-1/docs/03-app-build.md` | Yes — アプリのコンテナ化 (Unit 1対応) |
| `level-1/docs/04-helm-basics.md` | Yes — Helm基礎 (Unit 3対応) |
| `level-1/docs/05-deploy.md` | Yes — デプロイ (Unit 3対応) |
| `level-1/docs/06-networking.md` | Yes — ネットワーキング (Unit 3対応) |
| `level-1/docs/07-security.md` | Yes — セキュリティ基礎 (Unit 2+3対応) |
| `level-1/docs/08-cicd.md` | Yes — CI/CD (Unit 3対応) |
| `level-1/docs/09-cleanup.md` | Yes — クリーンアップ |
| `level-2/README.md` | Yes — 将来拡張 placeholder |
| `level-3/README.md` | Yes — 将来拡張 placeholder |

### Documentation per Code Unit Mapping
| Code Unit | Documentation Chapter(s) |
|---|---|
| Unit 1 (App) | 03-app-build.md |
| Unit 2 (Infra) | 02-eks-provision.md, 07-security.md (部分) |
| Unit 3 (K8s Deploy) | 04-helm-basics.md, 05-deploy.md, 06-networking.md, 07-security.md (部分), 08-cicd.md |
| 共通 | README.md, prerequisites.md, 01-setup.md, 09-cleanup.md |

### Construction Phase Plan
| Stage | Execute? | Rationale |
|---|---|---|
| Functional Design | YES | 9章構成のコンテンツアウトライン、各章の教育目標定義が必要 |
| NFR Requirements | NO | ドキュメントにNFR設計は不要 |
| NFR Design | NO | 同上 |
| Infrastructure Design | NO | 同上 |
| Code Generation | YES (always) | |

### Key Deliverables
```
README.md
docs/
└── prerequisites.md
level-1/
├── README.md
└── docs/
    ├── 01-setup.md
    ├── 02-eks-provision.md
    ├── 03-app-build.md
    ├── 04-helm-basics.md
    ├── 05-deploy.md
    ├── 06-networking.md
    ├── 07-security.md
    ├── 08-cicd.md
    └── 09-cleanup.md
level-2/README.md
level-3/README.md
```

---

## Code Organization Strategy (Greenfield)

```
k8s-by-helm/                          ← リポジトリルート
├── README.md                          ← Unit 4
├── docs/
│   └── prerequisites.md               ← Unit 4
├── level-1/
│   ├── README.md                      ← Unit 4
│   ├── app/                           ← Unit 1
│   │   ├── frontend/
│   │   └── backend/
│   ├── terraform/                     ← Unit 2
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   ├── outputs.tf
│   │   ├── terraform.tfvars.example
│   │   └── modules/
│   ├── helm/                          ← Unit 3
│   │   ├── frontend/
│   │   └── backend/
│   └── docs/                          ← Unit 4
│       └── 01〜09-*.md
├── level-2/README.md                  ← Unit 4 (placeholder)
├── level-3/README.md                  ← Unit 4 (placeholder)
└── .github/
    └── workflows/                     ← Unit 3
        ├── build-push.yml
        └── deploy.yml
```
