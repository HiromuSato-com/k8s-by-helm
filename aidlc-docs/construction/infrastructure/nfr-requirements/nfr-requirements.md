# NFR Requirements — Unit 2: Infrastructure
# Helm + Kubernetes on AWS EKS Hands-on Guide

## Decisions Summary

| # | Question | Answer | Decision |
|---|---|---|---|
| Q1 | AWSリージョン | A | `ap-northeast-1` (東京) |
| Q2 | EKSバージョン | 1.35 (custom) | K8s `1.35` ※EKSサポート要確認 |
| Q3 | ノード構成 | A | `t3.small` min:1 max:2 |
| Q4 | Terraform State | B+C(AI) | S3+DynamoDB、AWS CLIでブートストラップ |
| Q5 | VPC CIDR | C(AI) | `10.0.0.0/16`、3AZ 公開/プライベートサブネット |
| Q6 | NAT Gateway | C(AI) | シングルNAT Gateway（コスト最適化） |
| Q7 | EKS APIエンドポイント | D(AI) | パブリック+プライベート |
| Q8 | IRSA | D | LB Controller のみ実装、拡張手順をdocsに記載 |
| Q9 | バージョン固定 | C(AI) | Terraform `>= 1.9.0`、AWS Provider `~> 5.0` |
| Q10 | ノード管理 | A | Managed Node Group |

---

## 1. コスト最適化 (NFR-01)

### 要件
- 個人AWSアカウント向け最小コスト構成
- ハンズオン終了後の完全削除を前提

### 設計決定
| リソース | 設定 | 月額目安 |
|---|---|---|
| EKS Cluster | 1クラスター | ~$73 (cluster endpoint) |
| Worker Nodes | t3.small × 1〜2台 | ~$15〜30 |
| NAT Gateway | シングル (1AZ) | ~$32 |
| ALB | 1台 (使用時のみ) | ~$16〜 |
| ECR | 500MB以下 | ~$0 (Free Tier) |
| **合計目安** | | **~$136〜151/月** |

> ⚠️ **コスト注意**: EKSクラスターは起動しているだけで課金されます。ハンズオン後は `terraform destroy` で必ず削除してください。

### Staged Apply 戦略 (コスト段階化)
```
Stage 1: terraform apply -target=module.ecr   → ECRのみ作成 (~$0)
Stage 2: terraform apply                       → VPC+EKS+IAM作成 (課金開始)
```
学習者がStage 2を適用するタイミングを意識できる構成。

---

## 2. セキュリティ (NFR-02, FR-06)

### IAM最小権限原則
- EKSクラスターロール: `AmazonEKSClusterPolicy` のみ
- ノードグループロール: `AmazonEKSWorkerNodePolicy` + `AmazonEKS_CNI_Policy` + `AmazonEC2ContainerRegistryReadOnly`
- IRSA (LB Controller用): `elasticloadbalancing:*` + `ec2:Describe*` 等（最小スコープ）

### セキュリティグループ設計
| SG | インバウンド | 用途 |
|---|---|---|
| EKS Cluster SG | ノードSGからのみ | API Serverアクセス |
| ノードSG | クラスターSG + ノード間通信 | Pod間通信 |
| ALB SG | 0.0.0.0/0 port 80/443 | 外部公開 |

### EKS APIエンドポイント
- **パブリック + プライベート**: `cluster_endpoint_public_access = true` + `cluster_endpoint_private_access = true`
- パブリックエンドポイントのCIDR制限: 推奨（学習者のIPに制限可能）、今回はデフォルト（0.0.0.0/0）

### Terraform State セキュリティ
- S3バケット: バージョニング有効、暗号化(SSE-S3)有効、パブリックアクセスブロック
- DynamoDB: state lock用、PAY_PER_REQUEST課金

---

## 3. 再現性・冪等性 (NFR-03)

### バージョン固定
```hcl
terraform {
  required_version = ">= 1.9.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}
```

### EKSバージョン
- `cluster_version = "1.35"` で固定
- ⚠️ ハンズオン実施時にEKS 1.35サポート状況を確認すること

### 冪等性
- すべてのTerraformリソースは `terraform apply` を複数回実行しても同じ結果になること
- `terraform plan` で差分ゼロを確認できること

---

## 4. 拡張性 (NFR-04)

### モジュール分割
```
modules/
├── ecr/   → 独立して適用可能 (Stage 1)
├── vpc/   → EKSの前提
├── eks/   → VPC/IAMの後
└── iam/   → EKSと同時 or 先行
```

### 変数化
- リージョン、クラスター名、ノード設定はすべて `variables.tf` で管理
- `terraform.tfvars.example` で環境固有値をテンプレート化

---

## 5. 保守性 (NFR-05)

### terraform.tfvars.example
```hcl
aws_region    = "ap-northeast-1"
cluster_name  = "k8s-hands-on"
environment   = "dev"
```

### outputs.tf
EKSクラスター名、エンドポイント、ECR URI等をoutputとして公開し、後続の `kubectl` / `helm` コマンドで参照可能にする。

---

## 6. Terraform Stateブートストラップ手順

S3バケットとDynamoDBテーブルをAWS CLIで作成（`docs/02-eks-provision.md` に手順を記載）:

```bash
# S3バケット作成 (バケット名はグローバルユニーク)
aws s3api create-bucket \
  --bucket k8s-hands-on-tfstate-<ACCOUNT_ID> \
  --region ap-northeast-1 \
  --create-bucket-configuration LocationConstraint=ap-northeast-1

# バージョニング有効化
aws s3api put-bucket-versioning \
  --bucket k8s-hands-on-tfstate-<ACCOUNT_ID> \
  --versioning-configuration Status=Enabled

# 暗号化有効化
aws s3api put-bucket-encryption \
  --bucket k8s-hands-on-tfstate-<ACCOUNT_ID> \
  --server-side-encryption-configuration \
  '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]}'

# DynamoDBテーブル作成
aws dynamodb create-table \
  --table-name k8s-hands-on-tflock \
  --attribute-definitions AttributeName=LockID,AttributeType=S \
  --key-schema AttributeName=LockID,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --region ap-northeast-1
```

---

## VPC設計 (AI推奨)

```
VPC: 10.0.0.0/16

Public Subnets (各AZ):
  ap-northeast-1a: 10.0.1.0/24
  ap-northeast-1c: 10.0.2.0/24
  ap-northeast-1d: 10.0.3.0/24

Private Subnets (各AZ - EKSノード配置):
  ap-northeast-1a: 10.0.11.0/24
  ap-northeast-1c: 10.0.12.0/24
  ap-northeast-1d: 10.0.13.0/24

NAT Gateway: ap-northeast-1a (シングル、コスト最適化)
Internet Gateway: 1台
```

**EKS Subnet タグ**:
- パブリック: `kubernetes.io/role/elb = 1`
- プライベート: `kubernetes.io/role/internal-elb = 1`
