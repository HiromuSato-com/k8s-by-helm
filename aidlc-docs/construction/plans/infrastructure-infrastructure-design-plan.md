# Infrastructure Design Plan — Unit 2: Infrastructure

## Unit Context
- **Unit**: infrastructure
- **Input**: NFR Requirements + NFR Design complete
- **Confirmed**: ap-northeast-1, K8s 1.35, t3.small min1/max2, S3+DynamoDB state, 10.0.0.0/16, Single NAT, AL2023, cluster_addons, IRSA(LB Controller)

---

## Infrastructure Design Steps

- [x] Step 1: Analyze NFR design artifacts
- [x] Step 2: Map logical components to AWS services
- [x] Step 3: Ask remaining structural questions
- [x] Step 4: Generate infrastructure design artifacts

---

## Infrastructure Design Questions

各 `[Answer]:` の後に回答を記入し、「完了しました」と送信してください。

---

### Q1: [Compute] Terraform Community Modules の使用
Terraformのコードをどのように記述しますか？

A. **コミュニティモジュール使用** (`terraform-aws-modules/eks` + `terraform-aws-modules/vpc`): コード量が少なくベストプラクティス適用済み。裏側のリソースが隠れるため、初心者が「何が作られているか」を学びにくい
B. **ゼロから記述** (raw `aws_eks_cluster`, `aws_vpc` リソース): コード量は多いが「何が作られているか」が明確。ハンズオンの教育的価値が高い
C. **AI推奨** (教育目的とベストプラクティスのバランスで決定)

[Answer]: B

---

### Q2: [Networking] AWS Load Balancer Controller のインストール方法
AWS Load Balancer Controller をどのようにインストールしますか？

A. **Terraform helm_release リソース**で管理 (IaC統一、`terraform apply` 一発でインストール)
B. **手動 helm install コマンド**をdocsに記載 (IaCから分離、学習者がコマンドを手で実行して理解)
C. **AI推奨**

[Answer]: C

---

### Q3: [Deployment Environment] Kubernetes Namespace の作成方法
`handson` namespaceをどのように作成しますか？（Unit 3のHelmデプロイで使用）

A. **Terraform kubernetes_namespace リソース**で管理 (IaC統一)
B. **kubectl create namespace コマンド**をdocsに記載 (Unit 3で学習者が手動実行)
C. **AI推奨**

[Answer]: C

---

### Q4: [Monitoring] CloudWatch Container Insights
EKSワークロード（Pod・Node）のメトリクスをCloudWatch Container Insightsで収集しますか？（追加コスト: ~$5-15/月）

A. 有効化する（Terraform で設定、可観測性の学習にもなる）
B. 無効（コスト最小化、Level 2+ の拡張トピックとして位置づけ）
C. AI推奨

[Answer]: C

---

### Q5: [Shared Infrastructure] リソース命名規則
AWSリソースの命名規則を教えてください。

A. `{cluster_name}-{resource}` 形式 (例: `k8s-hands-on-node-group`, `k8s-hands-on-vpc`)
B. `{environment}-{cluster_name}-{resource}` 形式 (例: `dev-k8s-hands-on-vpc`)
C. AI推奨 (一貫性があり初心者にわかりやすい規則に決定)

[Answer]: C
