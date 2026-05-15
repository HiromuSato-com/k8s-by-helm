# NFR Design Plan — Unit 2: Infrastructure

## Unit Context
- **Unit**: infrastructure
- **Input**: NFR Requirements complete (ap-northeast-1, K8s 1.35, t3.small, S3+DynamoDB, Single NAT, Public+Private endpoint)
- **Reference**: nfr-requirements.md, tech-stack-decisions.md

---

## NFR Design Steps

- [x] Step 1: Analyze NFR requirements
- [x] Step 2: Identify design patterns per category
- [x] Step 3: Ask clarifying questions
- [x] Step 4: Generate NFR design artifacts

---

## NFR Design Clarifying Questions

各 `[Answer]:` の後に回答を記入し、「完了しました」と送信してください。

---

### Q1: [Resilience] Terraform apply 失敗時の対処方針
`terraform apply` が途中で失敗した場合（ネットワークエラー、API制限等）、ハンズオンガイドにどのような対処方針を記載しますか？

A. `terraform apply` を再実行する（冪等性により安全に再適用可能）
B. `terraform plan` で差分確認後に再適用する手順を記載
C. AI推奨（初心者向けとして最適な手順を決定）

[Answer]: C

---

### Q2: [Scalability] Cluster Autoscaler の扱い
Level 1ではCluster Autoscalerをスコープ外としましたが、インフラ設計でノードグループのスケーリング設定はどうしますか？

A. `min_size=1, max_size=2` をハードコード（Autoscalerなし、手動管理）
B. `min_size=1, max_size=2` を変数化し、Level 2+ でAutoscaler追加できる構造にする
C. AI推奨

[Answer]: C

---

### Q3: [Performance] EKS コントロールプレーンログ
EKSクラスターのCloudWatchログ（API・Audit・Scheduler等）を有効にしますか？有効にするとログ収集コストが加算されます（~$1-5/月）。

A. すべて無効（コスト最小化、ハンズオン向け）
B. `api` と `audit` のみ有効（最小限の可観測性）
C. すべて有効（api, audit, authenticator, controllerManager, scheduler）
D. AI推奨（ハンズオン目的で適切なバランス）

[Answer]: D

---

### Q4: [Security] EKS Add-ons の管理方式
`vpc-cni`, `coredns`, `kube-proxy` などのEKSアドオンをどのように管理しますか？

A. Terraformの `cluster_addons` ブロックで管理（バージョンも明示管理、推奨）
B. EKSデフォルトのまま（Terraformで管理しない、シンプル）
C. AI推奨

[Answer]: C

---

### Q5: [Security] ノードAMIタイプ
EKSワーカーノードのAMIを選択してください。

A. Amazon Linux 2023 (AL2023)（最新、EKS 1.29+推奨）
B. Amazon Linux 2 (AL2)（旧世代、2025年6月サポート終了予定）
C. Bottlerocket（コンテナ最適化、高セキュリティ、設定が複雑）
D. AI推奨

[Answer]: D

---

### Q6: [Logical Components] ECRライフサイクルポリシー
ECRリポジトリに古いイメージを自動削除するライフサイクルポリシーを設定しますか？

A. 設定する（例: 最新10イメージのみ保持、コスト管理）
B. 設定しない（シンプル、手動管理）
C. AI推奨

[Answer]: A
