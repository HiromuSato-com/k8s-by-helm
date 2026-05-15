# Requirements Document
# Helm + Kubernetes on AWS EKS Hands-on Guide

## Intent Analysis Summary

| Item | Value |
|---|---|
| **User Request** | HelmとAWS EKSを使ったKubernetesアプリケーション実装のハンズオンを作成する |
| **Request Type** | New Project (Greenfield) |
| **Scope Estimate** | System-wide (EKSクラスター + Helmチャート + サンプルアプリ + ドキュメント一式) |
| **Complexity Estimate** | Complex (複数コンポーネント: Terraform, EKS, Helm, CI/CD, アプリケーション) |
| **Requirements Depth** | Standard |

---

## Key Design Decision: Multi-Level Progressive Structure

ユーザーの回答から、以下の設計方針が確定した:

**「まず初心者レベル（Level 1）で完成させ、将来的に中級・上級レベルへ段階的に拡張できる構造とする」**

- **Level 1 (Beginner)**: K8s/Helmを全く知らない人向け。EKS環境構築〜アプリデプロイまで一通り体験
- **Level 2 (Intermediate)**: 将来拡張 - カスタムHelmチャート作成、ストレージ、オートスケーリング
- **Level 3 (Advanced)**: 将来拡張 - CI/CD、モニタリング、高度なセキュリティ

**今回実装スコープ: Level 1 (Beginner) + Level 2/3 への拡張フック（将来のモジュール追加が容易な構造）**

---

## Functional Requirements

### FR-01: ハンズオン全体構成
- **FR-01.1**: パブリックGitHubリポジトリとして公開
- **FR-01.2**: READMEによる全体ナビゲーション（学習パス、前提条件、所要時間を明記）
- **FR-01.3**: レベル別ディレクトリ構造（level-1/, level-2/, level-3/ の拡張を想定）
- **FR-01.4**: 個人AWSアカウントを使用（コスト最小化、Free Tier活用、ハンズオン終了後のリソース削除手順を含む）

### FR-02: サンプルアプリケーション（Level 1）
- **FR-02.1**: シンプルなWebアプリケーション構成（フロントエンド + バックエンドAPI）
- **FR-02.2**: 技術スタック（AI推奨）:
  - **フロントエンド**: 静的HTML/JSをNginxコンテナで配信（シンプルさを優先）
  - **バックエンド**: Python Flask（少ないコード量、初心者に読みやすい）
  - **コンテナイメージ**: Docker使用、マルチステージビルドは使わず（初心者向け）
- **FR-02.3**: アプリの機能は最小限（ヘルスチェックエンドポイント + シンプルなAPI）
- **FR-02.4**: DockerHubまたはAmazon ECRへのイメージ公開手順を含む

### FR-03: AWSインフラ（EKSクラスター）
- **FR-03.1**: Terraformを使用してEKSクラスターをプロビジョニング
- **FR-03.2**: Terraform構成要素:
  - VPC（パブリック + プライベートサブネット）
  - EKSクラスター（マネージドノードグループ）
  - IAMロール（EKSクラスター用、ノードグループ用）
  - セキュリティグループ
- **FR-03.3**: コスト最小化の設定（最小ノード数: 2、インスタンスタイプ: t3.small または t3.medium）
- **FR-03.4**: terraform.tfvars.example ファイルを提供（環境固有の値は変数化）
- **FR-03.5**: ハンズオン終了後のリソース完全削除手順（terraform destroy）

### FR-04: Helmによるデプロイ（Level 1: 基礎）
- **FR-04.1**: Helmの基本概念説明（Chart, Release, Repository, Values）
- **FR-04.2**: 既存Helmチャートの使用方法（helm install, upgrade, rollback, uninstall）
- **FR-04.3**: values.yaml によるカスタマイズ方法
- **FR-04.4**: フロントエンドとバックエンドそれぞれのHelmチャートを作成（初心者向けカスタムチャート）
- **FR-04.5**: Helmfileは将来の拡張モジュールとして位置づけ（Level 2+）

### FR-05: ネットワーキング（Level 1必須トピック）
- **FR-05.1**: Service（ClusterIP, NodePort, LoadBalancer）の説明と実装
- **FR-05.2**: Ingress（AWS Load Balancer Controller使用）の設定
- **FR-05.3**: フロントエンド → バックエンドAPIの内部通信設定

### FR-06: セキュリティ（Level 1: 基本、段階的拡張）
- **FR-06.1**: IAMロールとEKSアクセス設定（IRSA: IAM Roles for Service Accounts）
- **FR-06.2**: KubernetesのRBAC基本設定
- **FR-06.3**: セキュリティグループの適切な設定
- **FR-06.4**: Secretsの管理方法（kubernetes secrets基礎）
- **FR-06.5**: Level 2+拡張: Network Policy, Pod Security Standards（将来モジュール）

### FR-07: CI/CDパイプライン（Level 2相当、初期実装に含める）
- **FR-07.1**: GitHub Actionsを使用
- **FR-07.2**: ワークフロー: コードプッシュ → Dockerイメージビルド → ECRプッシュ → Helmデプロイ
- **FR-07.3**: EKSへのデプロイ認証（OIDC使用）

### FR-08: ハンズオンドキュメント構成
- **FR-08.1**: 各ステップに「何をするか」「なぜするか」の説明を記載
- **FR-08.2**: コマンド実行後の期待される出力例を記載
- **FR-08.3**: トラブルシューティングセクションを各章に含める
- **FR-08.4**: 前提条件・事前準備チェックリストを提供（AWS CLI, kubectl, Helm, Terraform, Docker のインストール手順）
- **FR-08.5**: 所要時間の目安を各章に明記
- **FR-08.6**: ハンズオン完了後のリソース削除（クリーンアップ）手順

---

## Non-Functional Requirements

### NFR-01: コスト最適化
- 個人AWSアカウントを前提とした最小コスト構成
- EKSクラスターのコスト目安を明記（約$0.10/hour for cluster endpoint）
- 不要なリソースが残らないクリーンアップ手順の徹底

### NFR-02: 初心者フレンドリー
- 専門用語は初出時に必ず説明
- コマンドのコピー＆ペースト可能な形式で提供
- スクリーンショットまたは期待出力例を豊富に含める
- 前提知識: AWS基礎（コンソール操作、IAM）のみ

### NFR-03: 再現性
- 特定の環境に依存しない（macOS/Linux/Windows WSL対応）
- Terraformとアプリのバージョンを固定（バージョン管理）
- ハンズオンを独立して実施できる（外部依存を最小化）

### NFR-04: 拡張性（将来のLevel 2/3追加を容易にする設計）
- ディレクトリ構造をレベル別に分離
- Level 1のTerraformコードがLevel 2のベースになる設計
- モジュール化された説明で上位レベルへの参照が容易

### NFR-05: 保守性
- Terraform, Helm, EKSのバージョンを明記し、定期的な更新を容易にする
- コードに適切なコメントを記載

---

## Out of Scope (今回の実装対象外)
- Helmfileの使用（Level 2+拡張）
- Helmチャートのテスト（helm unittest等）（Level 2+拡張）
- サブチャート構成（Level 2+拡張）
- Prometheus/Grafanaによるモニタリング（Level 3拡張）
- Blue/Greenデプロイメント（Level 3拡張）
- マルチリージョン構成（将来検討）

---

## Extension Configuration Decisions

| Extension | Decision | Rationale |
|---|---|---|
| Security Baseline | **Enabled (Basic)** | 初心者向けでもセキュリティ基礎（IAM, RBAC）は必須。高度なブロッキング制約は適用しない |
| Property-Based Testing | **Disabled** | インフラ/デプロイ主体のハンズオンのためPBTは非適用 |

---

## Technology Stack Summary

| Component | Technology | Version/Notes |
|---|---|---|
| Infrastructure | Terraform | >= 1.5.0 |
| Container Orchestration | AWS EKS | Kubernetes 1.29+ |
| Package Manager | Helm | >= 3.12 |
| CI/CD | GitHub Actions | - |
| Frontend | Nginx + 静的HTML | nginx:alpine |
| Backend | Python Flask | Python 3.11+, Flask 3.x |
| Container Registry | Amazon ECR | - |
| IaC Provisioning | Terraform AWS Provider | >= 5.0 |
| Load Balancer | AWS Load Balancer Controller | Helm chartで導入 |

---

## GitHub Repository Structure (予定)

```
k8s-by-helm/
├── README.md                    # 全体ナビゲーション、学習パス
├── docs/
│   └── prerequisites.md         # 前提条件・事前準備
├── level-1/                     # 🎯 今回の実装スコープ
│   ├── README.md                # Level 1 ナビゲーション
│   ├── app/
│   │   ├── frontend/            # Nginx + 静的HTML
│   │   └── backend/             # Python Flask
│   ├── terraform/               # EKSクラスター構成
│   ├── helm/
│   │   ├── frontend/            # フロントエンドHelmチャート
│   │   └── backend/             # バックエンドHelmチャート
│   ├── k8s/                     # 補足YAMLマニフェスト
│   └── docs/
│       ├── 01-setup.md          # 環境セットアップ
│       ├── 02-eks-provision.md  # EKSプロビジョニング
│       ├── 03-app-build.md      # アプリのコンテナ化
│       ├── 04-helm-basics.md    # Helm基礎
│       ├── 05-deploy.md         # デプロイ
│       ├── 06-networking.md     # ネットワーキング
│       ├── 07-security.md       # セキュリティ基礎
│       ├── 08-cicd.md           # CI/CD (GitHub Actions)
│       └── 09-cleanup.md        # クリーンアップ
├── level-2/                     # 将来拡張 (placeholder)
│   └── README.md
└── level-3/                     # 将来拡張 (placeholder)
    └── README.md
```
