# Code Generation Plan — Unit 4: Hands-on Documentation

## Unit Context
- **Unit**: documentation
- **Workspace Root**: C:\Users\hs124084\Desktop\Tasks\k8s-by-helm
- **Application Code Location**: README.md, level-1/, level-2/, level-3/ (NEVER aidlc-docs/)
- **Stages Skipped**: Functional Design, NFR Requirements, NFR Design, Infrastructure Design
- **Approved**: 2026-05-15T00:00:00Z

## Existing Files (Already Created)
- `level-1/docs/02-eks-provision.md` ✓ (Unit 2)
- `level-1/docs/03-app-build.md` ✓ (Unit 1)

## Format Pattern
- # Chapter N: Title
- ## 概要 with 所要時間・コスト・前提条件
- ## N-X. 節 headers
- Code blocks (bash), Tables

---

## Generation Steps

### Step 1: ディレクトリ確認
- [x] `level-2/` 確認
- [x] `level-3/` 確認
- [x] `aidlc-docs/construction/documentation/code/` 確認

### Step 2: `README.md` (root)
- [x] プロジェクト概要
- [x] レベル構成 (Level 1 / 2 / 3)
- [x] 前提条件リスト
- [x] 始め方リンク

### Step 3: `level-1/README.md`
- [x] Level 1 ハンズオン概要
- [x] 章一覧 (Chapter 0〜7)
- [x] アーキテクチャ概要
- [x] コスト目安

### Step 4: `level-1/docs/00-prerequisites.md`
- [x] AWS アカウント要件
- [x] CLI ツール (AWS CLI v2, Terraform, Docker, kubectl, Helm, git)
- [x] バージョン確認コマンド

### Step 5: `level-1/docs/01-aws-setup.md`
- [x] AWS CLI configure
- [x] IAM 権限確認
- [x] GitHub リポジトリ fork/clone
- [x] git clone 手順

### Step 6: `level-1/docs/04-helm-deploy.md`
- [x] AWS Load Balancer Controller インストール
- [x] helm upgrade --install backend
- [x] helm upgrade --install frontend
- [x] Pod/Service/Ingress 確認

### Step 7: `level-1/docs/05-cicd.md`
- [x] GitHub Secrets 設定 (AWS_ROLE_ARN)
- [x] build-push.yml 環境変数置き換え手順
- [x] deploy.yml 環境変数置き換え手順
- [x] 初回 git push → ワークフロー実行確認

### Step 8: `level-1/docs/06-verification.md`
- [x] ALB DNS 名取得
- [x] curl /api/hello 確認
- [x] ブラウザアクセス確認
- [x] Downward API 情報確認
- [x] kubectl コマンド集

### Step 9: `level-1/docs/07-cleanup.md`
- [x] helm uninstall
- [x] AWS Load Balancer Controller アンインストール
- [x] terraform destroy
- [x] S3 / DynamoDB 手動削除

### Step 10: `level-2/README.md`
- [x] Level 2 プレースホルダー

### Step 11: `level-3/README.md`
- [x] Level 3 プレースホルダー

### Step 12: `aidlc-docs/construction/documentation/code/code-summary.md`
- [x] 生成ファイル一覧
- [x] ドキュメント構成サマリー

---

## File Manifest

| # | File Path | Type |
|---|---|---|
| 1 | `README.md` | Documentation |
| 2 | `level-1/README.md` | Documentation |
| 3 | `level-1/docs/00-prerequisites.md` | Documentation |
| 4 | `level-1/docs/01-aws-setup.md` | Documentation |
| 5 | `level-1/docs/04-helm-deploy.md` | Documentation |
| 6 | `level-1/docs/05-cicd.md` | Documentation |
| 7 | `level-1/docs/06-verification.md` | Documentation |
| 8 | `level-1/docs/07-cleanup.md` | Documentation |
| 9 | `level-2/README.md` | Documentation |
| 10 | `level-3/README.md` | Documentation |
| 11 | `aidlc-docs/construction/documentation/code/code-summary.md` | Summary |

**Total: 11 files**
