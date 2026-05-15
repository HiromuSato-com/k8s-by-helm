# Application Design (Consolidated)
# Helm + Kubernetes on AWS EKS Hands-on Guide

---

## Overview

このドキュメントはプロジェクトの全設計ドキュメントを統合したサマリーです。
詳細は各専用ファイルを参照してください。

### Design Decisions Summary

| Decision | Choice |
|---|---|
| **Helmチャート構成** | Level 1=個別チャート、Level 2+=アンブレラチャート |
| **コンテナレジストリ** | Amazon ECR |
| **Terraformモジュール構成** | モジュール分割 (vpc/eks/iam/ecr) |
| **フロントエンド〜バックエンド通信** | 単一Ingress + パスベースルーティング (AWS ALB) |
| **Kubernetesネームスペース** | カスタム (`handson`) |
| **Backend APIレベル** | Level 1=GET /health + /api/hello、Level 2+=CRUD |
| **Frontend役割** | 静的HTML配信のみ (IngressがAPI振り分けを担当) |

---

## Architecture Overview

```
+----------------------------------------------------------+
|                    GitHub Repository                      |
|  level-1/                                                 |
|  +-- app/frontend/    (Nginx静的HTML)                     |
|  +-- app/backend/     (Python Flask)                      |
|  +-- terraform/       (EKSインフラ - モジュール分割)       |
|  +-- helm/            (frontend chart, backend chart)     |
|  +-- docs/            (9章構成ハンズオン)                  |
|  .github/workflows/   (GitHub Actions CI/CD)              |
+----------------------------------------------------------+
          |                           |
     [terraform apply]          [GitHub Actions]
          |                           |
          v                           v
+-------------------+      +--------------------+
|    AWS Account     |      |    Amazon ECR       |
|                   |      |  k8s-handson/       |
|  VPC              |      |  +-- frontend:SHA   |
|  +-- Public Subnets|     |  +-- backend:SHA    |
|  +-- Private Subnets    +--------------------+
|                   |              |
|  EKS Cluster      |<--[helm upgrade --install]
|  +-- Node Group   |
|  |                |
|  |  Namespace: handson
|  |  +-- frontend Pod (Nginx)
|  |  +-- backend Pod (Flask)
|  |  +-- Ingress (→ AWS ALB)
|  |
|  +-- kube-system
|       +-- aws-lb-controller
|
|  AWS ALB (created by aws-lb-controller)
|  +-- /     → frontend Service
|  +-- /api  → backend Service
+-------------------+
          ^
          |  HTTP
          |
     [Internet Users]
```

---

## Component Responsibilities (Summary)

| Component | Primary Responsibility | Technology |
|---|---|---|
| **frontend** | 静的HTML配信 | nginx:alpine |
| **backend** | REST API (Level 1: hello/health) | Python Flask |
| **ECR** | コンテナイメージ保管 | Amazon ECR |
| **vpc module** | ネットワーク基盤 | Terraform |
| **eks module** | Kubernetesクラスター | Terraform + EKS |
| **iam module** | アクセス制御 | Terraform + IAM |
| **ecr module** | レジストリ管理 | Terraform |
| **helm/frontend** | frontendのK8sデプロイ定義 | Helm chart |
| **helm/backend** | backendのK8sデプロイ定義 | Helm chart |
| **aws-lb-controller** | ALBのプロビジョニング | Helm chart (AWS公式) |
| **ALB Ingress** | 外部トラフィックルーティング | AWS ALB |
| **GitHub Actions** | CI/CDパイプライン | GitHub Actions |
| **documentation** | ステップバイステップ手順書 | Markdown |

---

## Repository Structure (Final)

```
k8s-by-helm/                          # Public GitHub repository root
├── README.md                         # 全体ナビゲーション
├── docs/
│   └── prerequisites.md              # 前提条件・ツールインストール
│
├── level-1/                          # 🎯 実装スコープ (Beginner)
│   ├── README.md                     # Level 1 ナビゲーション
│   ├── app/
│   │   ├── frontend/
│   │   │   ├── Dockerfile
│   │   │   ├── nginx.conf
│   │   │   └── html/
│   │   │       └── index.html
│   │   └── backend/
│   │       ├── Dockerfile
│   │       ├── requirements.txt
│   │       └── app.py
│   ├── terraform/
│   │   ├── main.tf                   # Root: moduleの呼び出し
│   │   ├── variables.tf
│   │   ├── outputs.tf
│   │   ├── terraform.tfvars.example
│   │   └── modules/
│   │       ├── vpc/
│   │       ├── eks/
│   │       ├── iam/
│   │       └── ecr/
│   ├── helm/
│   │   ├── frontend/                 # Helm chart: frontend
│   │   │   ├── Chart.yaml
│   │   │   ├── values.yaml
│   │   │   └── templates/
│   │   │       ├── deployment.yaml
│   │   │       ├── service.yaml
│   │   │       └── ingress.yaml
│   │   └── backend/                  # Helm chart: backend
│   │       ├── Chart.yaml
│   │       ├── values.yaml
│   │       └── templates/
│   │           ├── deployment.yaml
│   │           └── service.yaml
│   └── docs/
│       ├── 01-setup.md
│       ├── 02-eks-provision.md
│       ├── 03-app-build.md
│       ├── 04-helm-basics.md
│       ├── 05-deploy.md
│       ├── 06-networking.md
│       ├── 07-security.md
│       ├── 08-cicd.md
│       └── 09-cleanup.md
│
├── level-2/                          # 将来拡張 (placeholder)
│   └── README.md
├── level-3/                          # 将来拡張 (placeholder)
│   └── README.md
│
└── .github/
    └── workflows/
        ├── build-push.yml            # ビルド & ECRプッシュ
        └── deploy.yml                # Helmデプロイ
```

---

## Design References

- **Components**: `aidlc-docs/inception/application-design/components.md`
- **Component Methods**: `aidlc-docs/inception/application-design/component-methods.md`
- **Services**: `aidlc-docs/inception/application-design/services.md`
- **Dependencies**: `aidlc-docs/inception/application-design/component-dependency.md`
