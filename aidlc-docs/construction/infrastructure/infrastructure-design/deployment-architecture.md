# Deployment Architecture — Unit 2: Infrastructure

## Terraform ファイル構成

```
level-1/terraform/
├── main.tf                    # ルートモジュール (module呼び出し + backend設定)
├── variables.tf               # 入力変数定義
├── outputs.tf                 # 出力値定義
├── terraform.tfvars.example   # 環境変数テンプレート
└── modules/
    ├── ecr/
    │   ├── main.tf            # ECR repositories + lifecycle policies
    │   ├── variables.tf
    │   └── outputs.tf         # repository_url (backend/frontend)
    ├── vpc/
    │   ├── main.tf            # VPC, Subnets, IGW, NAT GW, Route Tables
    │   ├── variables.tf
    │   └── outputs.tf         # vpc_id, private_subnet_ids, public_subnet_ids
    ├── iam/
    │   ├── main.tf            # Cluster role, Node role, OIDC, IRSA role
    │   ├── variables.tf       # cluster_oidc_issuer_url (eks moduleから受け取る)
    │   └── outputs.tf         # cluster_role_arn, node_role_arn, lb_controller_role_arn
    └── eks/
        ├── main.tf            # EKS cluster, Node group, Add-ons, Security Groups
        ├── variables.tf       # vpc_id, subnet_ids, cluster_role_arn, node_role_arn
        └── outputs.tf         # cluster_name, cluster_endpoint, cluster_ca, oidc_issuer_url
```

---

## main.tf 構成概要

```hcl
terraform {
  required_version = ">= 1.9.0"
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
  backend "s3" {
    bucket         = "<terraform_state_bucket>"  # tfvars で上書き
    key            = "level-1/terraform.tfstate"
    region         = "ap-northeast-1"
    dynamodb_table = "<terraform_lock_table>"
    encrypt        = true
  }
}

provider "aws" {
  region = var.aws_region
  default_tags { tags = { Project = var.cluster_name, ManagedBy = "terraform" } }
}

module "ecr" {
  source       = "./modules/ecr"
  cluster_name = var.cluster_name
}

module "vpc" {
  source       = "./modules/vpc"
  cluster_name = var.cluster_name
  aws_region   = var.aws_region
}

module "eks" {
  source           = "./modules/eks"
  cluster_name     = var.cluster_name
  cluster_version  = var.kubernetes_version
  vpc_id           = module.vpc.vpc_id
  private_subnet_ids = module.vpc.private_subnet_ids
  cluster_role_arn = module.iam.cluster_role_arn
  node_role_arn    = module.iam.node_role_arn
  node_instance_type = var.node_instance_type
  node_desired_size  = var.node_desired_size
  node_min_size      = var.node_min_size
  node_max_size      = var.node_max_size
}

module "iam" {
  source                    = "./modules/iam"
  cluster_name              = var.cluster_name
  cluster_oidc_issuer_url   = module.eks.cluster_oidc_issuer_url
  cluster_oidc_provider_arn = module.eks.cluster_oidc_provider_arn
  depends_on = [module.eks]
}
```

---

## Apply 手順（Staged Apply）

### 前提: Terraform State ブートストラップ

```bash
# 1. S3バケット作成 (グローバルユニークな名前)
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
BUCKET_NAME="k8s-hands-on-tfstate-${ACCOUNT_ID}"

aws s3api create-bucket \
  --bucket ${BUCKET_NAME} \
  --region ap-northeast-1 \
  --create-bucket-configuration LocationConstraint=ap-northeast-1

aws s3api put-bucket-versioning \
  --bucket ${BUCKET_NAME} \
  --versioning-configuration Status=Enabled

aws s3api put-bucket-encryption \
  --bucket ${BUCKET_NAME} \
  --server-side-encryption-configuration \
  '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]}'

aws s3api put-public-access-block \
  --bucket ${BUCKET_NAME} \
  --public-access-block-configuration \
  "BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true"

# 2. DynamoDB テーブル作成
aws dynamodb create-table \
  --table-name k8s-hands-on-tflock \
  --attribute-definitions AttributeName=LockID,AttributeType=S \
  --key-schema AttributeName=LockID,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --region ap-northeast-1
```

### Stage 1: ECRのみ先行作成 (Unit 1 イメージプッシュのため)

```bash
cd level-1/terraform

# terraform.tfvars を作成
cp terraform.tfvars.example terraform.tfvars
# → バケット名・アカウントID等を編集

terraform init
terraform plan -target=module.ecr
terraform apply -target=module.ecr
```

**確認**:
```bash
aws ecr describe-repositories --region ap-northeast-1
# → k8s-hands-on/backend, k8s-hands-on/frontend が表示されること
```

### Stage 2: 全リソース作成 (VPC + EKS + IAM)

```bash
terraform plan
terraform apply
# → 約15〜20分かかります（EKSクラスター作成）
```

**確認**:
```bash
# kubeconfig 更新
aws eks update-kubeconfig \
  --region ap-northeast-1 \
  --name $(terraform output -raw cluster_name)

# ノード確認
kubectl get nodes
# → NAME                                STATUS   ROLES    AGE   VERSION
# → ip-10-0-11-xxx.ap-northeast-1...   Ready    <none>   2m    v1.35.x
```

---

## outputs.tf 定義

```hcl
output "cluster_name" {
  value = module.eks.cluster_name
}
output "cluster_endpoint" {
  value = module.eks.cluster_endpoint
}
output "cluster_certificate_authority_data" {
  value     = module.eks.cluster_certificate_authority_data
  sensitive = true
}
output "ecr_backend_url" {
  value = module.ecr.backend_repository_url
}
output "ecr_frontend_url" {
  value = module.ecr.frontend_repository_url
}
output "lb_controller_role_arn" {
  value = module.iam.lb_controller_role_arn
  description = "Unit 3 の helm install --set serviceAccount.annotations に使用"
}
output "vpc_id" {
  value = module.vpc.vpc_id
}
output "private_subnet_ids" {
  value = module.vpc.private_subnet_ids
}
```

---

## Unit 3 (Helm) へのハンドオーバー情報

| 項目 | 参照方法 |
|---|---|
| EKS クラスター名 | `terraform output cluster_name` |
| ECR Backend URL | `terraform output ecr_backend_url` |
| ECR Frontend URL | `terraform output ecr_frontend_url` |
| LB Controller IAM Role ARN | `terraform output lb_controller_role_arn` |
| kubeconfig 更新コマンド | `aws eks update-kubeconfig --name <cluster_name> --region ap-northeast-1` |

---

## コスト試算（ハンズオン期間）

| リソース | 時間単価 | 8時間ハンズオン | 1日放置 |
|---|---|---|---|
| EKS Cluster | $0.10/h | $0.80 | $2.40 |
| t3.small × 1 | $0.023/h | $0.18 | $0.55 |
| NAT Gateway | $0.062/h + データ転送 | $0.50 | $1.49 |
| ALB (使用時) | $0.008/h + LCU | ~$0.10 | ~$0.19 |
| **合計** | | **~$1.58** | **~$4.63** |

> **重要**: ハンズオン終了後は必ず `terraform destroy` を実行してください。

```bash
# クリーンアップ
terraform destroy
# → 確認プロンプトに "yes" と入力
```
