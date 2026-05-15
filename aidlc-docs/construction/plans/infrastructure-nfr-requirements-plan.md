# NFR Requirements Plan — Unit 2: Infrastructure

## Unit Context
- **Unit**: infrastructure
- **Scope**: Terraform modules (ECR, VPC, EKS, IAM) for Level 1 hands-on
- **Functional Design**: SKIPPED (pure IaC, no business logic)
- **Reference**: requirements.md FR-03, FR-06, NFR-01 through NFR-05

---

## NFR Assessment Steps

- [x] Step 1: Analyze unit scope from requirements and unit-of-work.md
- [x] Step 2: Identify NFR categories applicable to Terraform IaC
- [x] Step 3: Ask clarifying questions
- [x] Step 4: Generate NFR requirements artifacts

---

## NFR Clarifying Questions

以下の質問に回答してください。各 `[Answer]:` の後に回答を記入し、「完了しました」と送信してください。

---

### Q1: AWSリージョン
Terraformで使用するAWSリージョンを教えてください。

A. `ap-northeast-1`（東京）
B. `us-east-1`（バージニア）
C. `us-west-2`（オレゴン）
D. その他（具体的に指定）

[Answer]: A

---

### Q2: EKSバージョン
デプロイするKubernetesのバージョンを教えてください。ハンズオンの再現性のためバージョン固定が推奨です。

A. `1.30`（2024年最新安定版）
B. `1.29`（一世代前、広く使われている）
C. `1.31`（最新、まだ普及途上）
D. AI推奨（現時点でのベストプラクティスに任せる）

[Answer]: 1.35

---

### Q3: ノードインスタンスタイプとノード数
EKSワーカーノードの構成を教えてください。コスト最小化が要件です（NFR-01）。

A. `t3.small` × 最小1、最大2（最低コスト、学習用途に十分）
B. `t3.medium` × 最小2、最大3（少し余裕あり、本番寄り）
C. `t3.small` × 最小2、最大4（中間）
D. AI推奨（ハンズオン用途として最適な構成に任せる）

[Answer]: A

---

### Q4: Terraform Stateバックエンド
`terraform.tfstate` をどこに保存しますか？

A. ローカルファイル（シンプル、初心者向け、チーム共有不可）
B. S3 + DynamoDB（本番ベストプラクティス、セットアップが追加で必要）
C. ローカルをデフォルトにしつつ、S3バックエンドへの移行手順をdocsに記載
D. AI推奨

[Answer]: B.

---

### Q5: VPC CIDR設計
VPCのCIDRブロックとサブネット構成を教えてください。

A. `10.0.0.0/16`（標準的なサイズ、EKSに十分）
B. `192.168.0.0/16`（代替レンジ）
C. AI推奨（ハンズオン用として適切な設計に任せる）

[Answer]: C

---

### Q6: NAT Gateway構成
プライベートサブネットのインターネット接続に使うNAT Gatewayの構成を教えてください。

A. シングルNAT Gateway（コスト最小: ~$32/月、AZ障害でノード接続断のリスクあり）
B. AZごとにNAT Gateway（高可用性: ~$96/月、本番向け）
C. AI推奨（ハンズオン目的として）

[Answer]: C

---

### Q7: EKS APIエンドポイントアクセス
EKS クラスターの API サーバーへのアクセス方法を教えてください。

A. パブリックエンドポイントのみ（初心者向け、シンプル、セキュリティはSG/IAMで制御）
B. パブリック + プライベートエンドポイント（推奨、VPC内からもアクセス可能）
C. プライベートエンドポイントのみ（高セキュリティ、VPN/Bastion必要）
D. AI推奨

[Answer]: D

---

### Q8: IRSAのスコープ
IRSA（IAM Roles for Service Accounts）の実装範囲を教えてください。

A. AWS Load Balancer Controller 用のみ（Level 1に必要な最小限）
B. LB Controller + External DNS（追加でRoute53連携）
C. LB Controller + Cluster Autoscaler（追加でノード自動スケール）
D. A のみ実装し、B/C への拡張方法をdocsに記載

[Answer]: D

---

### Q9: Terraformプロバイダー・ツールバージョン固定
バージョン固定の方針を教えてください（NFR-03: 再現性）。

A. Terraform `>= 1.5.0`、AWS Provider `~> 5.0`（下限のみ指定）
B. Terraform `= 1.9.x`、AWS Provider `= 5.x.x`（完全固定）
C. AI推奨（再現性とメンテナビリティのバランスを考慮）

[Answer]:C. Terraformのバージョンは最新でお願い

---

### Q10: Managed Node Group vs Self-managed
EKSノードの管理方式を教えてください。

A. Managed Node Group（AWS管理、アップデートが楽、Level 1に適切）
B. Fargate（サーバーレス、ノード管理不要、制約あり）
C. Self-managed（高い柔軟性、複雑、初心者には不向き）

[Answer]: A
