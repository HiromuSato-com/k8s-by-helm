# Code Generation Plan — Unit 2: Infrastructure

## Unit Context
- **Unit**: infrastructure
- **Workspace Root**: C:\Users\hs124084\Desktop\Tasks\k8s-by-helm
- **Application Code Location**: level-1/terraform/ (NEVER aidlc-docs/)
- **Documentation Location**: level-1/docs/ + aidlc-docs/construction/infrastructure/code/

## Stories / FR Coverage
- FR-03.1: Terraform を使った EKS クラスタープロビジョニング
- FR-03.2: VPC + EKS + IAM の Terraform 構成要素
- FR-03.3: コスト最小化設定 (t3.small, min1, terraform.tfvars.example)
- FR-03.4: terraform.tfvars.example ファイル
- FR-03.5: terraform destroy によるクリーンアップ（docs記載）
- FR-06.1: IAMロールと EKS アクセス設定 (IRSA)
- FR-06.3: セキュリティグループの適切な設定

## Key Decisions
- Raw resources (no community modules) — 教育的価値優先
- Staged Apply: ECR先行 → フル適用
- State: S3 + DynamoDB (AWS CLIブートストラップ)
- Naming: `{cluster_name}-{resource}`
- CloudWatch: api + audit ログのみ
- AL2023 AMI, cluster_addons ブロック

---

## Generation Steps

### Step 1: ディレクトリ構造セットアップ
- [x] `level-1/terraform/modules/ecr/` 確認
- [x] `level-1/terraform/modules/vpc/` 確認
- [x] `level-1/terraform/modules/iam/` 確認
- [x] `level-1/terraform/modules/eks/` 確認
- [x] `level-1/docs/` 確認
- [x] `aidlc-docs/construction/infrastructure/code/` 確認

### Step 2: Root — `level-1/terraform/variables.tf`
- [x] 10変数定義完了

### Step 3: Root — `level-1/terraform/main.tf`
- [x] S3 backend + tls provider + 4 module calls

### Step 4: Root — `level-1/terraform/outputs.tf`
- [x] 9 outputs定義完了

### Step 5: Root — `level-1/terraform/terraform.tfvars.example`
- [x] テンプレート生成完了

### Step 6: ECR Module — `level-1/terraform/modules/ecr/variables.tf`
- [x] 生成完了

### Step 7: ECR Module — `level-1/terraform/modules/ecr/main.tf`
- [x] for_each + lifecycle policies 生成完了

### Step 8: ECR Module — `level-1/terraform/modules/ecr/outputs.tf`
- [x] 生成完了

### Step 9: VPC Module — `level-1/terraform/modules/vpc/variables.tf`
- [x] 生成完了

### Step 10: VPC Module — `level-1/terraform/modules/vpc/main.tf`
- [x] VPC + 6 subnets + IGW + NAT GW + 2 route tables 生成完了

### Step 11: VPC Module — `level-1/terraform/modules/vpc/outputs.tf`
- [x] 生成完了

### Step 12: IAM Module — `level-1/terraform/modules/iam/variables.tf`
- [x] 生成完了

### Step 13: IAM Module — `level-1/terraform/modules/iam/main.tf`
- [x] Cluster/Node roles + IRSA + LBC policy 生成完了

### Step 14: IAM Module — `level-1/terraform/modules/iam/outputs.tf`
- [x] 生成完了

### Step 15: EKS Module — `level-1/terraform/modules/eks/variables.tf`
- `cluster_name`, `cluster_version`, `vpc_id`
- `private_subnet_ids`, `public_subnet_ids`
- `cluster_role_arn`, `node_role_arn`
- `node_instance_type`, `node_desired_size`, `node_min_size`, `node_max_size`

### Step 16: EKS Module — `level-1/terraform/modules/eks/main.tf`
- `aws_security_group` × 2 (cluster-sg, node-sg) + rules
- `aws_eks_cluster` (v1.35, Public+Private endpoint, api+audit logs, cluster-sg)
- `aws_eks_node_group` (AL2023, t3.small, private subnets, scaling config)
- `aws_eks_addon` × 4 (vpc-cni, coredns, kube-proxy, eks-pod-identity-agent)

### Step 17: EKS Module — `level-1/terraform/modules/eks/outputs.tf`
- `cluster_name`, `cluster_endpoint`, `cluster_certificate_authority_data`
- `cluster_oidc_issuer_url`, `cluster_oidc_provider_arn` (IAM moduleへ)

### Step 18: Documentation — `level-1/docs/02-eks-provision.md`
ハンズオン Chapter 2: EKSクラスターのプロビジョニング
- 前提条件・所要時間（約20分操作 + 15分待機）
- Terraform Stateブートストラップ (AWS CLI コマンド)
- terraform.tfvars 作成
- terraform init + plan + apply (Stage 1: ECR)
- terraform apply (Stage 2: Full)
- kubeconfig 更新・動作確認
- トラブルシューティング
- コスト情報

### Step 19: Code Summary — `aidlc-docs/construction/infrastructure/code/code-summary.md`
- 生成ファイル一覧 (19ファイル)
- 重要設計決定事項のサマリー
- Unit 3 (Helm) への引き継ぎ情報

---

## File Manifest

| # | File Path | Type | Status |
|---|---|---|---|
| 1 | `level-1/terraform/variables.tf` | Config | ✅ Generated |
| 2 | `level-1/terraform/main.tf` | IaC Root | ✅ Generated |
| 3 | `level-1/terraform/outputs.tf` | Config | ✅ Generated |
| 4 | `level-1/terraform/terraform.tfvars.example` | Config | ✅ Generated |
| 5 | `level-1/terraform/modules/ecr/variables.tf` | Config | ✅ Generated |
| 6 | `level-1/terraform/modules/ecr/main.tf` | IaC | ✅ Generated |
| 7 | `level-1/terraform/modules/ecr/outputs.tf` | Config | ✅ Generated |
| 8 | `level-1/terraform/modules/vpc/variables.tf` | Config | ✅ Generated |
| 9 | `level-1/terraform/modules/vpc/main.tf` | IaC | ✅ Generated |
| 10 | `level-1/terraform/modules/vpc/outputs.tf` | Config | ✅ Generated |
| 11 | `level-1/terraform/modules/iam/variables.tf` | Config | ✅ Generated |
| 12 | `level-1/terraform/modules/iam/main.tf` | IaC | ✅ Generated |
| 13 | `level-1/terraform/modules/iam/outputs.tf` | Config | ✅ Generated |
| 14 | `level-1/terraform/modules/eks/variables.tf` | Config | ✅ Generated |
| 15 | `level-1/terraform/modules/eks/main.tf` | IaC | ✅ Generated |
| 16 | `level-1/terraform/modules/eks/outputs.tf` | Config | ✅ Generated |
| 17 | `level-1/docs/02-eks-provision.md` | Documentation | ✅ Generated |
| 18 | `aidlc-docs/construction/infrastructure/code/code-summary.md` | Summary | ✅ Generated |

**Total: 18 files — ALL COMPLETE**
