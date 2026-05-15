# Level 1: EKS + Helm + GitHub Actions CI/CD ハンズオン

Amazon EKS クラスターを Terraform で構築し、Flask バックエンドと Nginx フロントエンドを Helm でデプロイ、GitHub Actions で CI/CD パイプラインを組み立てる入門〜中級ハンズオンです。

**所要時間**: 約3〜4時間（全章完了）  
**コスト目安**: 約 $0.30/時間（EKS + EC2 × 2 + NAT GW + ALB）

---

## 章一覧

| Chapter | タイトル | 内容 |
|---|---|---|
| [00](docs/00-prerequisites.md) | 前提条件 | ツールインストール・バージョン確認 |
| [01](docs/01-aws-setup.md) | AWS / Git 環境設定 | AWS CLI 設定・リポジトリ準備 |
| [02](docs/02-eks-provision.md) | EKS クラスタープロビジョニング | Terraform で VPC / EKS / ECR / IAM を作成 |
| [03](docs/03-app-build.md) | アプリのコンテナ化と ECR へのプッシュ | Docker build → ECR push |
| [04](docs/04-helm-deploy.md) | Helm チャートでのデプロイ | AWS LBC + backend + frontend を Helm で展開 |
| [05](docs/05-cicd.md) | GitHub Actions CI/CD | OIDC 認証 + 自動ビルド & デプロイ |
| [06](docs/06-verification.md) | 動作確認 | curl / ブラウザ / kubectl でエンドツーエンド確認 |
| [07](docs/07-cleanup.md) | クリーンアップ | リソース全削除（コスト防止） |

---

## ディレクトリ構成

```
level-1/
├── README.md               # このファイル
├── app/
│   ├── backend/            # Flask アプリ (Python)
│   │   ├── app.py
│   │   ├── requirements.txt
│   │   ├── Dockerfile
│   │   └── tests/
│   └── frontend/           # Nginx + 静的HTML
│       ├── html/index.html
│       ├── nginx.conf
│       └── Dockerfile
├── terraform/              # インフラ定義 (IaC)
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── modules/
│       ├── ecr/
│       ├── vpc/
│       ├── iam/
│       └── eks/
├── helm/                   # Helm チャート
│   ├── backend/
│   └── frontend/
└── docs/                   # 章別ドキュメント
    ├── 00-prerequisites.md
    ├── 01-aws-setup.md
    ├── 02-eks-provision.md
    ├── 03-app-build.md
    ├── 04-helm-deploy.md
    ├── 05-cicd.md
    ├── 06-verification.md
    └── 07-cleanup.md
```

---

## 学習のポイント

- **Terraform**: Community モジュールを使わず raw リソースで書くことで、各リソースの関係を理解する
- **Helm**: Chart.yaml / values.yaml / templates の役割を理解し、カスタムチャートを作成できる
- **IRSA**: IAM Roles for Service Accounts により Pod 単位で最小権限の AWS アクセスを付与する
- **GitHub Actions OIDC**: 永続的なシークレットを使わず AWS にアクセスするセキュアな方法を学ぶ

[始める →](docs/00-prerequisites.md)
