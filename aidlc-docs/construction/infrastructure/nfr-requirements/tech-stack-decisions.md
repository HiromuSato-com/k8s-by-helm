# Tech Stack Decisions — Unit 2: Infrastructure

## IaC ツール

| Component | Technology | Version | Rationale |
|---|---|---|---|
| IaC Tool | Terraform | `>= 1.9.0` | 業界標準、HCL構文が読みやすく初心者向け |
| AWS Provider | hashicorp/aws | `~> 5.0` | EKS 1.35サポート、最新API対応 |
| State Backend | S3 + DynamoDB | - | 本番ベストプラクティスを初心者から学習 |

## AWSリソース

| Resource | Specification | Rationale |
|---|---|---|
| Region | ap-northeast-1 (Tokyo) | 日本語ハンズオン向け、低レイテンシ |
| EKS Version | 1.35 | ユーザー指定（最新版） |
| Node Type | t3.small (2vCPU, 2GB) | 最低コスト、Level 1ワークロードに十分 |
| Node Count | min:1, max:2 | 通常1台、ハンズオン完了後の削除コスト最小化 |
| Node Management | Managed Node Group | AWS管理、自動アップデート、初心者向け |
| VPC CIDR | 10.0.0.0/16 | 標準的なサイズ、EKS PodIPに十分な空間 |
| NAT Gateway | Single (1AZ) | コスト最適化 (~$32/月)、HA不要なハンズオン用途 |
| EKS Endpoint | Public + Private | セキュリティと利便性のバランス |

## Terraform モジュール構成

| Module | Resources | Dependency |
|---|---|---|
| `ecr` | ECR repositories (frontend, backend) | なし (Stage 1で先行適用) |
| `vpc` | VPC, Subnets, IGW, NAT GW, Route Tables | なし |
| `iam` | Cluster role, Node role, IRSA role (LB Controller) | EKS cluster (OIDC URL) |
| `eks` | EKS Cluster, Managed Node Group, aws-auth | vpc, iam |

## IRSA設計

| Service Account | IAM Role | Policy |
|---|---|---|
| `aws-load-balancer-controller` (kube-system) | `k8s-hands-on-aws-lb-controller` | AWSLoadBalancerControllerIAMPolicy |

**将来拡張 (Level 2+)**:
- `external-dns` → Route53操作権限
- `cluster-autoscaler` → EC2 Auto Scaling権限

## セキュリティ設計原則

- **IAM最小権限**: 各ロールに必要最小限のポリシーのみ付与
- **ECRプライベート**: パブリックアクセスなし、IAM認証必須
- **Terraform State暗号化**: S3 SSE-S3、DynamoDBはマネージド暗号化
- **セキュリティグループ**: ポート最小開放、ノード間通信はSG参照
