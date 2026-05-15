# Chapter 1: AWS / Git 環境設定

## 概要

このChapterでは、AWS CLI の認証設定とリポジトリのクローンを行います。

**所要時間**: 約10分  
**前提条件**:
- Chapter 0 の前提条件がすべて満たされていること
- AWS IAM ユーザーのアクセスキーが発行済み（または IAM Identity Center が設定済み）

---

## 1-1. AWS CLI の設定

```bash
aws configure
```

対話形式で以下を入力します:

```
AWS Access Key ID [None]: <アクセスキーID>
AWS Secret Access Key [None]: <シークレットアクセスキー>
Default region name [None]: ap-northeast-1
Default output format [None]: json
```

設定を確認します:

```bash
aws sts get-caller-identity
```

期待するレスポンス例:

```json
{
    "UserId": "AIDAXXXXXXXXXXXXXXXXX",
    "Account": "123456789012",
    "Arn": "arn:aws:iam::123456789012:user/your-user"
}
```

> IAM Identity Center (SSO) を使用している場合は `aws configure sso` を使用してください。

---

## 1-2. IAM 権限の確認

このハンズオンで必要な権限を確認します:

```bash
# S3 の操作権限確認
aws s3 ls 2>&1 | head -3

# EKS の操作権限確認（エラーがなければOK）
aws eks list-clusters --region ap-northeast-1

# ECR の操作権限確認
aws ecr describe-repositories --region ap-northeast-1
```

> `AccessDeniedException` が出る場合は IAM 権限を確認してください。AdministratorAccess が推奨です。

---

## 1-3. リポジトリの準備

### Fork（推奨）

1. このリポジトリを GitHub で Fork します
2. Fork したリポジトリを clone します:

```bash
git clone https://github.com/<あなたのGitHubユーザー名>/k8s-by-helm.git
cd k8s-by-helm
```

### または直接 Clone

```bash
git clone <リポジトリURL>
cd k8s-by-helm
```

---

## 1-4. 作業ブランチの作成（任意）

```bash
git checkout -b hands-on/level-1
```

---

## 1-5. 確認チェックリスト

- [ ] `aws sts get-caller-identity` が正常に返る
- [ ] リポジトリが clone できた（`ls level-1/` でファイルが見える）
- [ ] 使用する AWS リージョンが `ap-northeast-1` に設定されている

[次へ: Chapter 2 — EKS クラスタープロビジョニング →](02-eks-provision.md)
