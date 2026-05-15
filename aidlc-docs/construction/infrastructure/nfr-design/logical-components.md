# Logical Components — Unit 2: Infrastructure

## Component Map

```
Terraform State Layer
  ├── S3 Bucket (k8s-hands-on-tfstate-<ACCOUNT_ID>)
  │     ├── Versioning: enabled
  │     ├── Encryption: SSE-S3
  │     └── Public Access Block: all blocked
  └── DynamoDB Table (k8s-hands-on-tflock)
        ├── Hash Key: LockID (String)
        └── Billing: PAY_PER_REQUEST

Network Layer (module.vpc)
  ├── VPC (10.0.0.0/16)
  ├── Public Subnets × 3 AZ
  │     ├── 10.0.1.0/24 (ap-northeast-1a)
  │     ├── 10.0.2.0/24 (ap-northeast-1c)
  │     └── 10.0.3.0/24 (ap-northeast-1d)
  ├── Private Subnets × 3 AZ (EKSノード配置)
  │     ├── 10.0.11.0/24 (ap-northeast-1a)
  │     ├── 10.0.12.0/24 (ap-northeast-1c)
  │     └── 10.0.13.0/24 (ap-northeast-1d)
  ├── Internet Gateway (1台)
  ├── NAT Gateway (1台, ap-northeast-1a)
  │     └── Elastic IP (1個)
  └── Route Tables
        ├── Public RT → IGW
        └── Private RT → NAT GW

Container Registry Layer (module.ecr) [Stage 1]
  ├── ECR Repository: k8s-hands-on/backend
  │     ├── Lifecycle Policy: 10 tagged + untagged 1day
  │     ├── Image Scanning: scan on push
  │     └── Encryption: AES256
  └── ECR Repository: k8s-hands-on/frontend
        ├── Lifecycle Policy: 10 tagged + untagged 1day
        ├── Image Scanning: scan on push
        └── Encryption: AES256

IAM Layer (module.iam)
  ├── EKS Cluster Role
  │     └── Policy: AmazonEKSClusterPolicy
  ├── Node Group Role
  │     ├── Policy: AmazonEKSWorkerNodePolicy
  │     ├── Policy: AmazonEKS_CNI_Policy
  │     └── Policy: AmazonEC2ContainerRegistryReadOnly
  └── IRSA Role (aws-load-balancer-controller)
        ├── Trust Policy: OIDC → kube-system/aws-load-balancer-controller
        └── Policy: AWSLoadBalancerControllerIAMPolicy (Customer Managed)

Compute Layer (module.eks)
  ├── EKS Cluster
  │     ├── Version: 1.35
  │     ├── Endpoint: Public + Private
  │     ├── CloudWatch Logs: api, audit
  │     ├── OIDC Provider (IRSA用)
  │     └── Add-ons:
  │           ├── vpc-cni (most_recent)
  │           ├── coredns (most_recent)
  │           ├── kube-proxy (most_recent)
  │           └── eks-pod-identity-agent (most_recent)
  └── Managed Node Group
        ├── AMI: AL2023_x86_64_STANDARD
        ├── Instance: t3.small
        ├── Scaling: min=1, desired=1, max=2 (variables)
        ├── Subnets: Private × 3 AZ
        └── Labels/Taints: なし (Level 1シンプル構成)
```

---

## Terraform Module Dependencies

```
module.ecr    ← 独立 (Stage 1で先行適用可能)

module.vpc    ← 独立

module.iam    ← module.eks.cluster_oidc_issuer_url に依存
              ← module.eks を先に apply してから IRSA role を作成

module.eks    ← module.vpc.private_subnet_ids
              ← module.iam.cluster_role_arn
              ← module.iam.node_role_arn

★ Staged Apply 推奨順序:
  1. terraform apply -target=module.ecr          (ECR先行)
  2. terraform apply -target=module.vpc          (ネットワーク)
  3. terraform apply -target=module.eks          (クラスター、IAM cluster/nodeロールも含む)
  4. terraform apply                             (IRSA ロール完成、全リソース確認)
```

*注意: Terraform モジュール間の暗黙的な依存は `depends_on` または outputs 参照で表現する*

---

## Outputs (outputs.tf)

| Output | 用途 |
|---|---|
| `cluster_name` | `aws eks update-kubeconfig --name <cluster_name>` |
| `cluster_endpoint` | kubectl, Helm の接続先 |
| `cluster_certificate_authority_data` | kubeconfig 生成 |
| `ecr_backend_url` | Helm values.yaml の image.repository |
| `ecr_frontend_url` | Helm values.yaml の image.repository |
| `lb_controller_role_arn` | Helm install --set serviceAccount.annotations |
| `vpc_id` | 参照用 |
| `private_subnet_ids` | Unit 3 での確認用 |

---

## Security Group 設計

| SG Name | インバウンド | アウトバウンド | 用途 |
|---|---|---|---|
| eks-cluster-sg | ノードSGからTCP443 | 0.0.0.0/0 | API Serverアクセス |
| eks-node-sg | 同一SG全ポート + クラスターSGから1025-65535 | 0.0.0.0/0 | Pod間通信・ノード管理 |

*ALBのSGはAWS Load Balancer Controllerが自動作成*

---

## terraform.tfvars.example

```hcl
aws_region         = "ap-northeast-1"
cluster_name       = "k8s-hands-on"
environment        = "dev"
kubernetes_version = "1.35"

# Node Group
node_instance_type = "t3.small"
node_desired_size  = 1
node_min_size      = 1
node_max_size      = 2

# Terraform State (事前に作成したS3バケット名を設定)
terraform_state_bucket = "k8s-hands-on-tfstate-<YOUR_ACCOUNT_ID>"
terraform_lock_table   = "k8s-hands-on-tflock"
```
