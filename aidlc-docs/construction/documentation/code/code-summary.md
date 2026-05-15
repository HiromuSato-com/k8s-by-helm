# Code Summary — Unit 4: Hands-on Documentation

## Generated Files (11 total)

| # | File Path | 内容 |
|---|---|---|
| 1 | `README.md` | リポジトリ root README — プロジェクト概要・レベル構成・コスト目安 |
| 2 | `level-1/README.md` | Level 1 ハンズオン概要 — 章一覧・ディレクトリ構成・学習ポイント |
| 3 | `level-1/docs/00-prerequisites.md` | 前提条件 — ツール一覧・バージョン確認・インストール手順 |
| 4 | `level-1/docs/01-aws-setup.md` | AWS CLI 設定・IAM 権限確認・リポジトリ準備 |
| 5 | `level-1/docs/04-helm-deploy.md` | AWS LBC + backend + frontend の Helm デプロイ |
| 6 | `level-1/docs/05-cicd.md` | GitHub Actions OIDC 設定・ワークフロー実行確認 |
| 7 | `level-1/docs/06-verification.md` | curl / ブラウザ / kubectl によるエンドツーエンド確認 |
| 8 | `level-1/docs/07-cleanup.md` | helm uninstall → terraform destroy → S3/DynamoDB 手動削除 |
| 9 | `level-2/README.md` | Level 2 プレースホルダー (Observability / HPA / コスト最適化) |
| 10 | `level-3/README.md` | Level 3 プレースホルダー (GitOps / Service Mesh / マルチクラスター) |
| 11 | `aidlc-docs/construction/documentation/code/code-summary.md` | このファイル |

## 既存ファイル（他 Unit で作成済み）

| File Path | 作成 Unit |
|---|---|
| `level-1/docs/02-eks-provision.md` | Unit 2 (Infrastructure) |
| `level-1/docs/03-app-build.md` | Unit 1 (Sample Application) |

## ドキュメント構成サマリー

```
k8s-by-helm/
├── README.md                       ← Level 全体の入口
├── level-1/
│   ├── README.md                   ← Level 1 概要・章一覧
│   └── docs/
│       ├── 00-prerequisites.md     ← ツール準備
│       ├── 01-aws-setup.md         ← AWS CLI・Git 準備
│       ├── 02-eks-provision.md     ← Terraform EKS 構築 (Unit 2)
│       ├── 03-app-build.md         ← Docker build → ECR (Unit 1)
│       ├── 04-helm-deploy.md       ← Helm デプロイ
│       ├── 05-cicd.md              ← GitHub Actions CI/CD
│       ├── 06-verification.md      ← 動作確認
│       └── 07-cleanup.md           ← リソース削除
├── level-2/
│   └── README.md                   ← Coming Soon プレースホルダー
└── level-3/
    └── README.md                   ← Coming Soon プレースホルダー
```

## 全 Unit 完了 — 生成ファイル総計

| Unit | Files |
|---|---|
| Unit 1: Sample Application | 11 |
| Unit 2: Infrastructure | 18 |
| Unit 3: Kubernetes Deployment | 17 |
| Unit 4: Hands-on Documentation | 11 |
| **合計** | **57** |
