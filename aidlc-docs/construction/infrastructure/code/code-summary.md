# Code Summary — Unit 2: Infrastructure

## Generated Files

| # | Path | Type | Description |
|---|---|---|---|
| 1 | `level-1/terraform/variables.tf` | Config | 10変数定義（region, cluster_name, node設定, state bucket等） |
| 2 | `level-1/terraform/main.tf` | IaC Root | S3 backend, provider, 4モジュール呼び出し |
| 3 | `level-1/terraform/outputs.tf` | Config | 9 outputs (cluster_name, ECR URLs, LB ARN, kubeconfig_command等) |
| 4 | `level-1/terraform/terraform.tfvars.example` | Config | 環境変数テンプレート（コメント付き） |
| 5 | `level-1/terraform/modules/ecr/variables.tf` | Config | cluster_name |
| 6 | `level-1/terraform/modules/ecr/main.tf` | IaC | 2 ECR repos (for_each) + lifecycle policies |
| 7 | `level-1/terraform/modules/ecr/outputs.tf` | Config | backend/frontend repository URLs |
| 8 | `level-1/terraform/modules/vpc/variables.tf` | Config | CIDR設定、AZリスト |
| 9 | `level-1/terraform/modules/vpc/main.tf` | IaC | VPC + 6 subnets + IGW + NAT GW + 2 route tables |
| 10 | `level-1/terraform/modules/vpc/outputs.tf` | Config | vpc_id, public/private subnet IDs |
| 11 | `level-1/terraform/modules/iam/variables.tf` | Config | cluster_name, OIDC URL/ARN |
| 12 | `level-1/terraform/modules/iam/main.tf` | IaC | Cluster role, Node role, OIDC trust, LB Controller IRSA+policy |
| 13 | `level-1/terraform/modules/iam/outputs.tf` | Config | cluster_role_arn, node_role_arn, lb_controller_role_arn |
| 14 | `level-1/terraform/modules/eks/variables.tf` | Config | cluster設定、node設定、subnet IDs |
| 15 | `level-1/terraform/modules/eks/main.tf` | IaC | 2 SGs + EKS cluster + Node Group + 4 Add-ons + OIDC provider |
| 16 | `level-1/terraform/modules/eks/outputs.tf` | Config | cluster_name, endpoint, CA, OIDC URL/ARN |
| 17 | `level-1/docs/02-eks-provision.md` | Documentation | Chapter 2ハンズオン（ブートストラップ〜動作確認） |
| 18 | `aidlc-docs/construction/infrastructure/code/code-summary.md` | Summary | このファイル |

**Total: 18 files**

## Key Design Decisions

### Terraform 構成
- **Raw resources** (コミュニティモジュール非使用): 初心者が「何が作られているか」を学べる教育的構成
- **Staged Apply**: `terraform apply -target=module.ecr` (Stage 1) → `terraform apply` (Stage 2)
- **S3 + DynamoDB backend**: `terraform init -backend-config=...` でブートストラップ値を渡す方式
- **tls プロバイダー**: OIDC用のTLS証明書フィンガープリント取得に使用

### ECR Module
- `for_each = toset(["backend", "frontend"])` で2リポジトリをDRYに管理
- ライフサイクルポリシー: tagged 最新10枚 + untagged 1日後削除

### VPC Module
- `count` を使ったサブネット作成 (3 public + 3 private = 6サブネット)
- EKS required tags を `kubernetes.io/role/elb` 等で付与
- シングルNAT GW (public subnet[0] = ap-northeast-1a)

### IAM Module
- `local.oidc_host` でOIDC URLからhttps://を除去し、trust policyの条件キーに使用
- LB Controllerポリシー: AWS公式ポリシー (v2.x) を inline jsonencode で管理
- IRSA: `system:serviceaccount:kube-system:aws-load-balancer-controller` に限定

### EKS Module
- `aws_security_group_rule` で細粒度のSG管理（cluster ↔ node間の通信）
- `ami_type = "AL2023_x86_64_STANDARD"` (EKS 1.35推奨)
- 4 Add-ons全て `resolve_conflicts_on_update = "OVERWRITE"` でアップグレード対応
- `data.tls_certificate.eks` でOIDCサムプリントを自動取得

## Unit 3 (Helm) Handover

| 項目 | 取得方法 |
|---|---|
| EKS クラスター名 | `terraform output cluster_name` |
| ECR Backend URL | `terraform output ecr_backend_url` |
| ECR Frontend URL | `terraform output ecr_frontend_url` |
| LB Controller Role ARN | `terraform output lb_controller_role_arn` |
| kubeconfig 更新 | `terraform output -raw kubeconfig_command \| bash` |
