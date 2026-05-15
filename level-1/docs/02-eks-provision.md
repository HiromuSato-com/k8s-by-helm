# Chapter 2: EKS クラスターのプロビジョニング

## 概要

このChapterでは、Terraform を使って Amazon EKS クラスターを構築します。

**所要時間**: 約20分（操作）+ 約15分（AWS側のクラスター作成待機）  
**コスト**: EKSクラスターは起動中 $0.10/時間の課金が発生します。ハンズオン終了後は Chapter 9 のクリーンアップ手順を実行してください。

**前提条件**:
- AWS CLI v2 がセットアップ済み（`aws configure` 完了）
- Terraform `>= 1.9.0` がインストール済み
- 適切なIAM権限（AdministratorAccess またはEKS/VPC/IAM操作権限）

---

## 2-1. Terraform State ブートストラップ

> 初回のみ実行します。S3バケットとDynamoDBテーブルを作成します。

```bash
# AWSアカウントIDを取得
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
BUCKET_NAME="k8s-hands-on-tfstate-${ACCOUNT_ID}"
REGION="ap-northeast-1"

echo "State Bucket: ${BUCKET_NAME}"
```

### S3 バケット作成

```bash
aws s3api create-bucket \
  --bucket ${BUCKET_NAME} \
  --region ${REGION} \
  --create-bucket-configuration LocationConstraint=${REGION}

# バージョニング有効化
aws s3api put-bucket-versioning \
  --bucket ${BUCKET_NAME} \
  --versioning-configuration Status=Enabled

# 暗号化有効化
aws s3api put-bucket-encryption \
  --bucket ${BUCKET_NAME} \
  --server-side-encryption-configuration \
  '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]}'

# パブリックアクセスをすべてブロック
aws s3api put-public-access-block \
  --bucket ${BUCKET_NAME} \
  --public-access-block-configuration \
  "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true"
```

### DynamoDB テーブル作成

```bash
aws dynamodb create-table \
  --table-name k8s-hands-on-tflock \
  --attribute-definitions AttributeName=LockID,AttributeType=S \
  --key-schema AttributeName=LockID,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --region ${REGION}
```

**確認**:
```bash
aws s3 ls | grep k8s-hands-on-tfstate
aws dynamodb list-tables --region ${REGION} | grep k8s-hands-on-tflock
```

---

## 2-2. terraform.tfvars の作成

```bash
cd level-1/terraform

cp terraform.tfvars.example terraform.tfvars
```

`terraform.tfvars` を開き、以下の値を設定してください:

```hcl
terraform_state_bucket = "k8s-hands-on-tfstate-<YOUR_ACCOUNT_ID>"
# 例: terraform_state_bucket = "k8s-hands-on-tfstate-123456789012"
```

その他の値はデフォルトのままで問題ありません。

---

## 2-3. Terraform 初期化

```bash
terraform init \
  -backend-config="bucket=${BUCKET_NAME}" \
  -backend-config="dynamodb_table=k8s-hands-on-tflock"
```

**期待される出力**:
```
Initializing the backend...
Successfully configured the backend "s3"!

Initializing modules...
...

Terraform has been successfully initialized!
```

---

## 2-4. Stage 1: ECR リポジトリの先行作成

> ECRリポジトリを先に作成することで、Chapter 3 のイメージプッシュが可能になります。

```bash
terraform plan -target=module.ecr
```

**確認**: `Plan: 4 to add, 0 to change, 0 to destroy.` が表示されること

```bash
terraform apply -target=module.ecr
```

プロンプトに `yes` と入力します。

**確認**:
```bash
aws ecr describe-repositories --region ap-northeast-1 \
  --query 'repositories[*].repositoryName' --output table
```

```
------------------------------------
|      DescribeRepositories        |
+----------------------------------+
|  k8s-hands-on/backend            |
|  k8s-hands-on/frontend           |
+----------------------------------+
```

---

## 2-5. Stage 2: VPC + EKS + IAM の作成

> この操作は約15〜20分かかります。

```bash
terraform plan
```

**確認**: `Plan: XX to add, 0 to change, 0 to destroy.` が表示されること（ECR分を除き約30リソース）

```bash
terraform apply
```

プロンプトに `yes` と入力します。

**期待される出力** (最後の数行):
```
Apply complete! Resources: XX added, 0 changed, 0 destroyed.

Outputs:

cluster_name           = "k8s-hands-on"
cluster_endpoint       = "https://XXXX.gr7.ap-northeast-1.eks.amazonaws.com"
ecr_backend_url        = "123456789012.dkr.ecr.ap-northeast-1.amazonaws.com/k8s-hands-on/backend"
ecr_frontend_url       = "123456789012.dkr.ecr.ap-northeast-1.amazonaws.com/k8s-hands-on/frontend"
lb_controller_role_arn = "arn:aws:iam::123456789012:role/k8s-hands-on-lb-controller"
kubeconfig_command     = "aws eks update-kubeconfig --region ap-northeast-1 --name k8s-hands-on"
```

> Outputsの値は後のChapterで使用するためメモしておいてください。

---

## 2-6. kubeconfig の更新と動作確認

```bash
# kubeconfig を更新
aws eks update-kubeconfig --region ap-northeast-1 --name k8s-hands-on
```

**期待される出力**:
```
Added new context arn:aws:eks:ap-northeast-1:123456789012:cluster/k8s-hands-on to /home/user/.kube/config
```

```bash
# ノードの確認
kubectl get nodes
```

**期待される出力**:
```
NAME                                                STATUS   ROLES    AGE   VERSION
ip-10-0-11-xxx.ap-northeast-1.compute.internal     Ready    <none>   2m    v1.35.x
```

```bash
# クラスター情報の確認
kubectl cluster-info
```

---

## 2-7. トラブルシューティング

### `Error: error configuring S3 Backend` — バケットが存在しない
→ 2-1 のブートストラップ手順を実行してください。

### `terraform apply` が途中で失敗した場合
1. エラーメッセージを確認します
2. `terraform plan` を実行して現在の差分を確認します
3. 問題がなければ `terraform apply` を再実行します（冪等性により安全）

### `kubectl get nodes` でノードが表示されない
EKSクラスター作成後、ノードが `Ready` 状態になるまで3〜5分かかります。しばらく待ってから再実行してください。

### `Error: Unauthorized` — kubectl アクセスエラー
`aws eks update-kubeconfig` を再実行してください。認証情報の期限切れの場合は `aws configure` で再設定します。

---

## 次のステップ

Chapter 3 では、Chapter 3 でビルドしたDockerイメージをECRにプッシュします。

**Outputsのメモ** (次章以降で必要):
```
ECR Backend URL:   <ecr_backend_url の値>
ECR Frontend URL:  <ecr_frontend_url の値>
LB Controller ARN: <lb_controller_role_arn の値>
Cluster Name:      k8s-hands-on
```
