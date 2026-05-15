# Unit of Work — Functional Requirements Map
# Helm + Kubernetes on AWS EKS Hands-on Guide

## Mapping: Functional Requirements → Units

(User Storiesステージはスキップのため、requirements.mdの機能要件をユニットにマッピング)

### Unit 1: Sample Application

| FR ID | 要件 | 実装内容 |
|---|---|---|
| FR-02.1 | シンプルなWebアプリ（フロントエンド + バックエンドAPI） | Flask backend + Nginx frontend |
| FR-02.2 | Python Flask バックエンド + Nginx フロントエンド | app/backend/app.py, app/frontend/ |
| FR-02.3 | アプリの機能は最小限（ヘルスチェック + シンプルAPI） | GET /health, GET /api/hello |
| FR-02.4 | ECRへのイメージ公開手順 | Dockerfile + プッシュ手順（docs/03） |

**Unit 1 がカバーする教育目標:**
- Dockerを使ったコンテナ化の基礎
- マルチコンテナ構成（frontend + backend）の理解
- コンテナレジストリ（ECR）へのプッシュ方法

---

### Unit 2: Infrastructure

| FR ID | 要件 | 実装内容 |
|---|---|---|
| FR-03.1 | Terraform を使った EKS クラスター プロビジョニング | terraform/ ルートモジュール |
| FR-03.2 | VPC + EKS + IAM の Terraform 構成要素 | modules/vpc, eks, iam |
| FR-03.3 | コスト最小化の設定 | t3.small, min 1 node, terraform.tfvars.example |
| FR-03.4 | terraform.tfvars.example ファイル | 環境固有の値テンプレート |
| FR-03.5 | terraform destroy によるクリーンアップ | docs/09-cleanup.md |
| FR-06.1 | IAM ロールと EKS アクセス設定（IRSA） | modules/iam/ (IRSA for AWS LB Controller) |
| FR-06.3 | セキュリティグループの適切な設定 | modules/vpc/, modules/eks/ |

**Unit 2 がカバーする教育目標:**
- Terraform を使った AWS インフラのプロビジョニング
- EKS クラスターの構成要素（VPC、ノードグループ、IAM）
- Infrastructure as Code のベストプラクティス
- AWS コスト管理の基礎

---

### Unit 3: Kubernetes Deployment

| FR ID | 要件 | 実装内容 |
|---|---|---|
| FR-04.1 | Helm の基本概念説明 | docs/04-helm-basics.md |
| FR-04.2 | 既存 Helm チャートの使用方法 | AWS LB Controller の helm install |
| FR-04.3 | values.yaml によるカスタマイズ | helm/frontend/values.yaml, helm/backend/values.yaml |
| FR-04.4 | frontend + backend の Helm チャート | helm/frontend/, helm/backend/ |
| FR-05.1 | Service（ClusterIP, LoadBalancer）の設定 | helm/*/templates/service.yaml |
| FR-05.2 | Ingress（AWS LB Controller）の設定 | helm/frontend/templates/ingress.yaml |
| FR-05.3 | フロントエンド → バックエンド内部通信 | Ingress path-based routing |
| FR-06.2 | Kubernetes RBAC 基本設定 | ServiceAccount, ClusterRoleBinding |
| FR-06.4 | Secrets の管理方法基礎 | docs/07-security.md |
| FR-07.1 | GitHub Actions を使った CI/CD | .github/workflows/ |
| FR-07.2 | ビルド → ECR プッシュ → Helm デプロイ | build-push.yml + deploy.yml |
| FR-07.3 | OIDC による EKS 認証 | GitHub Actions OIDC + IAM role |

**Unit 3 がカバーする教育目標:**
- Helm チャートの構造と作成方法
- kubectl と Helm を使った K8s へのデプロイ
- AWS ALB Ingress による外部公開
- GitHub Actions を使った CI/CD パイプライン
- OIDC を使ったセキュアな AWS 認証

---

### Unit 4: Hands-on Documentation

| FR ID | 要件 | 実装内容 |
|---|---|---|
| FR-01.1 | パブリック GitHub リポジトリとして公開 | README.md（リポジトリ全体） |
| FR-01.2 | README による全体ナビゲーション | README.md |
| FR-01.3 | レベル別ディレクトリ構造 | level-1/, level-2/ (placeholder), level-3/ (placeholder) |
| FR-01.4 | 個人 AWS アカウント、コスト最小化 | docs/02, 09 にコスト情報記載 |
| FR-08.1 | 各ステップに「何をするか」「なぜするか」の説明 | 全 docs/*.md |
| FR-08.2 | コマンド実行後の期待出力例 | 全 docs/*.md (```expected outputブロック) |
| FR-08.3 | トラブルシューティングセクション | 各 docs/*.md の末尾 |
| FR-08.4 | 前提条件・事前準備チェックリスト | docs/prerequisites.md |
| FR-08.5 | 所要時間の目安 | 各章の冒頭 |
| FR-08.6 | クリーンアップ手順 | docs/09-cleanup.md |

**Unit 4 がカバーする教育目標:**
- ハンズオン全体を通じた学習体験の提供
- 各ステップの目的と背景の理解
- 問題発生時の自己解決能力（トラブルシューティング）
- コスト管理意識（リソース削除）

---

## Coverage Check (全機能要件のマッピング確認)

| FR ID | Unit | Status |
|---|---|---|
| FR-01.1〜01.4 | Unit 4 | ✅ |
| FR-02.1〜02.4 | Unit 1 | ✅ |
| FR-03.1〜03.5 | Unit 2 | ✅ |
| FR-04.1〜04.5 | Unit 3 | ✅ |
| FR-05.1〜05.3 | Unit 3 | ✅ |
| FR-06.1〜06.5 | Unit 2+3 | ✅ (06.5 は Level 2+ 拡張) |
| FR-07.1〜07.3 | Unit 3 | ✅ |
| FR-08.1〜08.6 | Unit 4 | ✅ |

**全機能要件が4ユニットにマッピング済み ✅**

## Non-Functional Requirements Coverage

| NFR ID | Unit | Notes |
|---|---|---|
| NFR-01 コスト最適化 | Unit 2 (Terraform設定) + Unit 4 (ドキュメント) | t3.small, min nodes, cleanup手順 |
| NFR-02 初心者フレンドリー | Unit 4 (全ドキュメント) | 用語説明、コピペ可コマンド |
| NFR-03 再現性 | 全Unit (バージョン固定) | Terraform版、Helm版、K8sバージョンを明記 |
| NFR-04 拡張性 | Unit 4 (ディレクトリ構造) | level-2/, level-3/ placeholder |
| NFR-05 保守性 | Unit 2+3 (バージョン管理) | versions.tf、Chart.yaml にバージョン明記 |
