# NFR Design Patterns — Unit 2: Infrastructure

## 1. Resilience Patterns

### 1.1 Terraform State Locking (DynamoDB)
```
Problem: Concurrent terraform apply による state 破損
Solution: DynamoDB テーブルによる排他ロック

Flow:
  terraform apply開始
    → DynamoDB に LockID を書き込み（ロック取得）
    → apply実行
    → 完了/失敗問わず LockID を削除（ロック解放）

Benefit: 複数人が同時にapplyしても state が壊れない
```

### 1.2 Staged Apply パターン (Blast Radius 最小化)
```
Stage 1: terraform apply -target=module.ecr
  → ECRリポジトリのみ作成（コスト: $0）
  → Unit 1 のイメージを先行プッシュ可能
  → 失敗してもVPC/EKSに影響なし

Stage 2: terraform apply
  → VPC + EKS + IAM を一括作成
  → Stage 1 完了前提
```

### 1.3 Terraform Apply 失敗時リカバリ手順
```
1. エラーメッセージを確認（aws / terraform エラー分類）
2. terraform plan で現在の差分を確認
3. 問題がなければ terraform apply を再実行（冪等性により安全）
4. state が不整合な場合: terraform state list でリソース確認
5. 手動削除が必要なリソースがあれば terraform state rm で除外
```
*この手順は `level-1/docs/02-eks-provision.md` のトラブルシューティングセクションに記載*

---

## 2. Scalability Patterns

### 2.1 変数化されたノードスケーリング設定
```hcl
# variables.tf
variable "node_desired_size" { default = 1 }
variable "node_min_size"     { default = 1 }
variable "node_max_size"     { default = 2 }
variable "node_instance_type" { default = "t3.small" }
```

**Level 2+ 拡張パス**:
- `node_max_size` を増やすだけで手動スケールアップ可能
- Cluster Autoscaler 追加時: 変数そのまま流用、IAMポリシーを追加するだけ

### 2.2 Managed Node Group + Auto Scaling Group
```
EKS Managed Node Group
  └── Auto Scaling Group (min:1, desired:1, max:2)
        └── EC2 Launch Template (AL2023 AMI, t3.small)
              └── UserData (EKS bootstrap script 自動注入)
```

---

## 3. Performance Patterns

### 3.1 CloudWatch ログ戦略 (api + audit のみ)
```
有効ログ:
  ✅ api           - APIサーバーへのリクエスト（デバッグに必須）
  ✅ audit         - セキュリティ監査（誰がどのリソースを操作したか）
  ❌ authenticator - 認証トークン検証（Level 1では不要）
  ❌ controllerManager - コントローラー動作（上級者向け）
  ❌ scheduler     - Pod配置決定（上級者向け）

コスト: ~$1-2/月（CloudWatch Logs ingestion）
トレードオフ: トラブルシューティング可能性 vs コスト最小化
```

### 3.2 シングルNAT Gateway のパフォーマンス考慮
```
ボトルネック: 全AZのプライベートサブネットトラフィックが1台のNAT GWを通過
対策: 
  - Level 1 (ハンズオン用途): 帯域制限は実質問題なし
  - Level 2+ 本番移行時: AZごとNAT GWに変更（variables.tf で制御）

Terraform 実装:
  enable_single_nat_gateway = true
  enable_nat_gateway        = true
```

---

## 4. Security Patterns

### 4.1 IAM 最小権限 ロール設計
```
EKS Cluster Role
  └── AmazonEKSClusterPolicy (AWS Managed)

Node Group Role
  └── AmazonEKSWorkerNodePolicy (AWS Managed)
  └── AmazonEKS_CNI_Policy     (AWS Managed)
  └── AmazonEC2ContainerRegistryReadOnly (AWS Managed)

IRSA Role (aws-load-balancer-controller)
  └── AWSLoadBalancerControllerIAMPolicy (Customer Managed)
       ├── elasticloadbalancing:* (ALB/NLB管理)
       ├── ec2:Describe* (VPC/SG参照)
       ├── iam:CreateServiceLinkedRole
       └── ... (LB Controller必要権限のみ)
```

### 4.2 IRSA (IAM Roles for Service Accounts) パターン
```
フロー:
  Pod (ServiceAccount: aws-load-balancer-controller)
    → OIDC Provider (EKS cluster)
      → AssumeRoleWithWebIdentity
        → IAM Role (k8s-hands-on-aws-lb-controller)
          → AWS API (ELB, EC2, etc.)

キーポイント:
  - EC2インスタンスプロファイルに広い権限を付与しない
  - ServiceAccountレベルで最小権限を実現
  - 信頼ポリシーで system:serviceaccount:kube-system:aws-load-balancer-controller に限定
```

### 4.3 EKS Add-ons 管理 (cluster_addons ブロック)
```hcl
cluster_addons = {
  vpc-cni = {
    most_recent = true
    configuration_values = jsonencode({
      env = { ENABLE_PREFIX_DELEGATION = "true" }
    })
  }
  coredns = {
    most_recent = true
  }
  kube-proxy = {
    most_recent = true
  }
  eks-pod-identity-agent = {
    most_recent = true
  }
}
```
*`most_recent = true` で EKS推奨バージョンを自動選択*

### 4.4 ノードAMI: Amazon Linux 2023 (AL2023)
```
選択理由:
  - EKS 1.29+ 推奨AMI
  - AL2 よりもセキュアなデフォルト設定 (SELinux等)
  - 2025年以降のEKSバージョンで標準サポート
  - amazon-ssm-agent 標準搭載（SSM経由のノードアクセス可能）

Terraform設定:
  ami_type = "AL2023_x86_64_STANDARD"
```

### 4.5 EKS Endpoint 設計
```
Public Endpoint:  enabled  (外部からの kubectl アクセス)
Private Endpoint: enabled  (VPC内部からのアクセス、GitHub Actions等)

パブリックエンドポイントのCIDR制限:
  Level 1 (hands-on): 0.0.0.0/0 (シンプル)
  Level 2+ (本番):    自分のIPに制限可能 (public_access_cidrs variable)
```

---

## 5. ECR ライフサイクルポリシー

```json
{
  "rules": [
    {
      "rulePriority": 1,
      "description": "Keep last 10 images",
      "selection": {
        "tagStatus": "tagged",
        "tagPrefixList": ["v"],
        "countType": "imageCountMoreThan",
        "countNumber": 10
      },
      "action": { "type": "expire" }
    },
    {
      "rulePriority": 2,
      "description": "Remove untagged images after 1 day",
      "selection": {
        "tagStatus": "untagged",
        "countType": "sinceImagePushed",
        "countUnit": "days",
        "countNumber": 1
      },
      "action": { "type": "expire" }
    }
  ]
}
```
