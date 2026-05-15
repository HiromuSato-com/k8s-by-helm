# Infrastructure Design — Unit 2: Infrastructure

## Final Decision Summary

| # | Question | Answer | Decision |
|---|---|---|---|
| Q1 | Terraform記述方式 | B | Raw resources（教育的価値優先） |
| Q2 | LB Controllerインストール | C(AI) | 手動 helm install をdocsに記載 |
| Q3 | Namespace作成 | C(AI) | kubectl コマンドをUnit 3 docsに記載 |
| Q4 | Container Insights | C(AI) | 無効（コスト最小化、Level 2+拡張） |
| Q5 | 命名規則 | C(AI) | `{cluster_name}-{resource}` 形式 |

---

## AWS サービスマッピング

### Terraform State 管理

| 論理コンポーネント | AWSサービス | リソース名 | 設定 |
|---|---|---|---|
| State Storage | Amazon S3 | `k8s-hands-on-tfstate-<ACCOUNT_ID>` | Versioning, SSE-S3, PublicAccessBlock |
| State Lock | Amazon DynamoDB | `k8s-hands-on-tflock` | PAY_PER_REQUEST, LockID(Hash) |

### ネットワーク (module.vpc に対応する raw resources)

| 論理コンポーネント | AWSサービス | リソース名 | 設定 |
|---|---|---|---|
| VPC | `aws_vpc` | `k8s-hands-on-vpc` | CIDR: 10.0.0.0/16, enable_dns_hostnames |
| Public Subnet (1a) | `aws_subnet` | `k8s-hands-on-public-1a` | 10.0.1.0/24, map_public_ip_on_launch |
| Public Subnet (1c) | `aws_subnet` | `k8s-hands-on-public-1c` | 10.0.2.0/24 |
| Public Subnet (1d) | `aws_subnet` | `k8s-hands-on-public-1d` | 10.0.3.0/24 |
| Private Subnet (1a) | `aws_subnet` | `k8s-hands-on-private-1a` | 10.0.11.0/24 |
| Private Subnet (1c) | `aws_subnet` | `k8s-hands-on-private-1c` | 10.0.12.0/24 |
| Private Subnet (1d) | `aws_subnet` | `k8s-hands-on-private-1d` | 10.0.13.0/24 |
| Internet Gateway | `aws_internet_gateway` | `k8s-hands-on-igw` | VPC attach |
| Elastic IP | `aws_eip` | `k8s-hands-on-nat-eip` | NAT GW用 |
| NAT Gateway | `aws_nat_gateway` | `k8s-hands-on-nat` | Public subnet 1a, Single |
| Public Route Table | `aws_route_table` | `k8s-hands-on-public-rt` | 0.0.0.0/0 → IGW |
| Private Route Table | `aws_route_table` | `k8s-hands-on-private-rt` | 0.0.0.0/0 → NAT GW |

**EKS Required Subnet Tags**:
- Public: `kubernetes.io/role/elb = "1"`, `kubernetes.io/cluster/k8s-hands-on = "shared"`
- Private: `kubernetes.io/role/internal-elb = "1"`, `kubernetes.io/cluster/k8s-hands-on = "shared"`

### コンテナレジストリ (module.ecr)

| 論理コンポーネント | AWSサービス | リソース名 | 設定 |
|---|---|---|---|
| Backend Registry | `aws_ecr_repository` | `k8s-hands-on/backend` | scan_on_push, AES256 |
| Frontend Registry | `aws_ecr_repository` | `k8s-hands-on/frontend` | scan_on_push, AES256 |
| Lifecycle Policy | `aws_ecr_lifecycle_policy` | (attached) | 最新10 tagged + untagged 1日 |

### IAM (module.iam に対応する raw resources)

| 論理コンポーネント | AWSサービス | リソース名 | ポリシー |
|---|---|---|---|
| EKS Cluster Role | `aws_iam_role` | `k8s-hands-on-cluster-role` | AmazonEKSClusterPolicy |
| Node Group Role | `aws_iam_role` | `k8s-hands-on-node-role` | WorkerNode + CNI + ECRReadOnly |
| OIDC Provider | `aws_iam_openid_connect_provider` | (EKS cluster OIDC URL) | IRSA基盤 |
| LB Controller Role | `aws_iam_role` | `k8s-hands-on-lb-controller` | AWSLoadBalancerControllerIAMPolicy |

### コンピュート (module.eks に対応する raw resources)

| 論理コンポーネント | AWSサービス | リソース名 | 設定 |
|---|---|---|---|
| EKS Cluster | `aws_eks_cluster` | `k8s-hands-on` | v1.35, Public+Private endpoint |
| Node Group | `aws_eks_node_group` | `k8s-hands-on-node-group` | AL2023, t3.small, min1/max2 |
| vpc-cni Add-on | `aws_eks_addon` | `vpc-cni` | most_recent |
| coredns Add-on | `aws_eks_addon` | `coredns` | most_recent |
| kube-proxy Add-on | `aws_eks_addon` | `kube-proxy` | most_recent |
| eks-pod-identity | `aws_eks_addon` | `eks-pod-identity-agent` | most_recent |

### セキュリティグループ (module.eks に含む)

| SGリソース名 | インバウンド | アウトバウンド |
|---|---|---|
| `k8s-hands-on-cluster-sg` | ノードSGから TCP 443 | all |
| `k8s-hands-on-node-sg` | 同一SG all + クラスターSGから 1025-65535 | all |

---

## コンポーネント境界

```
Terraform管理 (Unit 2):
  ✅ VPC / Subnets / IGW / NAT GW / Route Tables
  ✅ ECR Repositories + Lifecycle Policies
  ✅ IAM Roles + Policies (Cluster, Node, IRSA)
  ✅ OIDC Provider
  ✅ EKS Cluster + Add-ons
  ✅ Managed Node Group
  ✅ Security Groups

手動 / Unit 3 管理:
  ➡️ AWS Load Balancer Controller (helm install、Unit 3 docs)
  ➡️ Kubernetes Namespace `handson` (kubectl、Unit 3 docs)
  ➡️ Helm Charts (Unit 3)
  ➡️ GitHub Actions Workflows (Unit 3)
```

---

## 命名規則

**形式**: `{var.cluster_name}-{resource-descriptor}`

| リソース | 名前例 |
|---|---|
| VPC | `k8s-hands-on-vpc` |
| パブリックサブネット | `k8s-hands-on-public-{az}` |
| プライベートサブネット | `k8s-hands-on-private-{az}` |
| NAT Gateway | `k8s-hands-on-nat` |
| EKSクラスター | `k8s-hands-on` |
| ノードグループ | `k8s-hands-on-node-group` |
| EKS Cluster Role | `k8s-hands-on-cluster-role` |
| Node Role | `k8s-hands-on-node-role` |
| LB Controller Role | `k8s-hands-on-lb-controller` |
| ECR (backend) | `k8s-hands-on/backend` |
| ECR (frontend) | `k8s-hands-on/frontend` |

**Terraform Tags** (全リソース共通):
```hcl
tags = {
  Project     = var.cluster_name
  Environment = var.environment
  ManagedBy   = "terraform"
}
```
