# Chapter 5: GitHub Actions CI/CD

## 概要

このChapterでは、GitHub Actions を使って Docker イメージのビルド・ECR へのプッシュ・EKS へのデプロイを自動化します。AWS との認証は OIDC（OpenID Connect）を使い、長期的なシークレットを使用しません。

**所要時間**: 約20分  
**前提条件**:
- Chapter 2〜4 が完了していること
- リポジトリが GitHub に Fork/Push されていること
- Terraform で OIDC プロバイダーと IAM ロールが作成済みであること

---

## 5-1. GitHub Actions OIDC の仕組み

```
GitHub Actions ──OIDC トークン──▶ AWS STS
                                    │
                    IAM 信頼ポリシーで ──▶ AssumeRoleWithWebIdentity
                    このリポジトリを許可         │
                                          IAM ロール（一時クレデンシャル）
                                               │
                                    ECR push / EKS deploy
```

- **AWS_ROLE_ARN**: Terraform が作成した GitHub Actions 用 IAM ロール
- 長期的なアクセスキーは不要 — セキュアで管理コスト低

---

## 5-2. GitHub Secrets の設定

1. GitHub リポジトリページを開く
2. **Settings** → **Secrets and variables** → **Actions** → **New repository secret**

| Secret 名 | 値 | 取得方法 |
|---|---|---|
| `AWS_ROLE_ARN` | `arn:aws:iam::123456789012:role/...` | `terraform output iam_github_actions_role_arn` |

```bash
# Terraform で値を確認
cd level-1/terraform
terraform output iam_github_actions_role_arn
```

---

## 5-3. ワークフローファイルの環境変数設定

`.github/workflows/build-push.yml` と `.github/workflows/deploy.yml` の `env:` セクションを編集します。

### build-push.yml

```yaml
env:
  AWS_REGION: ap-northeast-1          # 使用リージョン
  ECR_BACKEND_REPO: "123456789012.dkr.ecr.ap-northeast-1.amazonaws.com/k8s-hands-on/backend"
  ECR_FRONTEND_REPO: "123456789012.dkr.ecr.ap-northeast-1.amazonaws.com/k8s-hands-on/frontend"
```

```bash
# ECR URI の確認
cd level-1/terraform
terraform output ecr_backend_url
terraform output ecr_frontend_url
```

### deploy.yml

```yaml
env:
  AWS_REGION: ap-northeast-1
  EKS_CLUSTER_NAME: k8s-hands-on      # terraform output cluster_name で確認
  ECR_BACKEND_REPO: "123456789012.dkr.ecr.ap-northeast-1.amazonaws.com/k8s-hands-on/backend"
  ECR_FRONTEND_REPO: "123456789012.dkr.ecr.ap-northeast-1.amazonaws.com/k8s-hands-on/frontend"
```

---

## 5-4. 変更のプッシュ（初回ワークフロー実行）

```bash
git add .github/workflows/build-push.yml .github/workflows/deploy.yml
git commit -m "ci: configure GitHub Actions environment variables"
git push origin main
```

---

## 5-5. ワークフロー実行の確認

1. GitHub リポジトリページで **Actions** タブを開く
2. **Build and Push to ECR** ワークフローが実行中または完了していることを確認
3. 完了後、**Deploy to EKS** ワークフローが自動的にトリガーされることを確認

### ワークフロー完了後の Pod 確認

```bash
# 新しい image tag の Pod が起動していることを確認
kubectl get pods -o wide
kubectl describe pod <backend-pod名> | grep Image
# Image: 123456789012.dkr.ecr.ap-northeast-1.amazonaws.com/k8s-hands-on/backend:<7文字のSHA>
```

---

## 5-6. ワークフローが失敗した場合

| エラー | 原因 | 対処 |
|---|---|---|
| `Could not assume role` | IAM ロールの信頼ポリシーのリポジトリ名が不一致 | Terraform の `github_repo` 変数を確認 |
| `not authorized to perform: ecr:GetAuthorizationToken` | IAM ロールに ECR 権限がない | `module.iam` の IAM ポリシーを確認 |
| `helm: command not found` | deploy.yml で Helm がインストールされていない | `azure/setup-helm` ステップを確認 |
| `Error: UPGRADE FAILED` | Helm の前回リリースが壊れている | `helm uninstall <name>` してから再実行 |

---

## 5-7. 確認チェックリスト

- [ ] `AWS_ROLE_ARN` が GitHub Secrets に設定されている
- [ ] `build-push.yml` の ECR URI が正しく設定されている
- [ ] `deploy.yml` の EKS_CLUSTER_NAME が正しく設定されている
- [ ] GitHub Actions の両ワークフローが `success` で完了している
- [ ] `kubectl get pods` で新しい image tag の Pod が動いている

[次へ: Chapter 6 — 動作確認 →](06-verification.md)
