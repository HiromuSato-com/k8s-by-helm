# Chapter 7: クリーンアップ

## 概要

このChapterでは、ハンズオンで作成した全リソースを削除してコストを防止します。**必ず実施してください。**

**所要時間**: 約20分  
**注意**: 削除は取り消せません。学習内容を残したい場合は先にスクリーンショットやメモを取ってください。

---

## クリーンアップの順序

Kubernetes リソース → Helm → AWS Load Balancer Controller → Terraform（EKS/VPC/IAM/ECR）→ S3/DynamoDB（手動）

> 順序が重要です。Terraform を先に削除すると、ALB などの Kubernetes リソースが孤立して残る場合があります。

---

## 7-1. Helm リリースの削除

```bash
# Frontend の削除（ALB も自動削除される）
helm uninstall frontend --namespace default

# Backend の削除
helm uninstall backend --namespace default
```

ALB が削除されたことを確認します（1〜2 分かかります）:

```bash
kubectl get ingress
# No resources found in default namespace.

# AWS CLI で確認
aws elbv2 describe-load-balancers \
  --query 'LoadBalancers[?contains(LoadBalancerName, `k8s`)]' \
  --output table
```

---

## 7-2. AWS Load Balancer Controller の削除

```bash
helm uninstall aws-load-balancer-controller --namespace kube-system
```

---

## 7-3. Terraform によるインフラ削除

```bash
cd level-1/terraform
```

### 環境変数の設定（初期化に必要）

```bash
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
BUCKET_NAME="k8s-hands-on-tfstate-${ACCOUNT_ID}"

terraform init \
  -backend-config="bucket=${BUCKET_NAME}" \
  -backend-config="key=level-1/terraform.tfstate" \
  -backend-config="region=ap-northeast-1" \
  -backend-config="dynamodb_table=k8s-hands-on-tflock"
```

### Terraform Destroy

```bash
terraform destroy -var-file="terraform.tfvars"
```

プロンプトで `yes` を入力します。完了まで約10〜15分かかります。

> **重要**: EKS の削除中に `Error: deleting EKS Cluster` が出る場合は、Kubernetes リソース（特に ALB）が残っている可能性があります。7-1 を再確認してください。

---

## 7-4. ECR イメージの削除（任意）

ECR リポジトリ自体は Terraform が削除しますが、イメージが残っていると削除に失敗する場合があります。

```bash
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
REGION=ap-northeast-1

# Backend イメージ削除
aws ecr batch-delete-image \
  --repository-name k8s-hands-on/backend \
  --image-ids imageTag=latest \
  --region ${REGION}

# Frontend イメージ削除
aws ecr batch-delete-image \
  --repository-name k8s-hands-on/frontend \
  --image-ids imageTag=latest \
  --region ${REGION}
```

---

## 7-5. S3 バケットと DynamoDB テーブルの削除（手動）

Terraform の state backend（S3 + DynamoDB）は Terraform 自身では削除できないため、手動で削除します。

```bash
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
BUCKET_NAME="k8s-hands-on-tfstate-${ACCOUNT_ID}"
REGION=ap-northeast-1

# S3 バケット内のオブジェクトをすべて削除
aws s3 rm s3://${BUCKET_NAME} --recursive

# バケット自体を削除
aws s3api delete-bucket \
  --bucket ${BUCKET_NAME} \
  --region ${REGION}

# DynamoDB テーブルを削除
aws dynamodb delete-table \
  --table-name k8s-hands-on-tflock \
  --region ${REGION}
```

---

## 7-6. 削除確認

```bash
# EKS クラスターが削除されていることを確認
aws eks list-clusters --region ap-northeast-1
# {"clusters": []}

# VPC が削除されていることを確認
aws ec2 describe-vpcs \
  --filters "Name=tag:Name,Values=k8s-hands-on-vpc" \
  --query 'Vpcs[].VpcId' \
  --output text
# （空のはず）

# ECR リポジトリが削除されていることを確認
aws ecr describe-repositories \
  --query 'repositories[?contains(repositoryName, `k8s-hands-on`)]' \
  --output table
# （空のはず）
```

---

## 7-7. 確認チェックリスト

- [ ] `helm list` で backend・frontend・aws-load-balancer-controller がない
- [ ] `kubectl get ingress` でリソースがない（ALB 削除済み）
- [ ] `terraform destroy` が完了した（`Destroy complete! Resources: X destroyed.`）
- [ ] S3 バケット `k8s-hands-on-tfstate-<アカウントID>` が削除済み
- [ ] DynamoDB テーブル `k8s-hands-on-tflock` が削除済み
- [ ] AWS Billing コンソールでアクティブなリソースがないことを確認

---

お疲れ様でした！Level 1 のハンズオンはこれで完了です。

[Level 2 へ →](../../level-2/README.md) | [Level 3 へ →](../../level-3/README.md)
