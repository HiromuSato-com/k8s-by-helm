# Requirements Clarification Questions
# Helm + Kubernetes on AWS EKS Hands-on Guide

Please answer the following questions to help clarify the requirements.
Fill in the letter choice after each `[Answer]:` tag.
If none of the options match your needs, choose the last option (Other) and describe your preference.
Let me know when you're done.

---

## Question 1
ハンズオンのターゲット受講者のスキルレベルはどの程度ですか？
(What is the target skill level of the hands-on audience?)

A) 初心者（KubernetesもHelmも未経験。AWSの基礎知識はある）
   Beginner — No Kubernetes or Helm experience, basic AWS knowledge
B) 中級者（Kubernetesの基礎知識はあるが、HelmとEKSは未経験）
   Intermediate — Basic Kubernetes knowledge, no Helm/EKS experience
C) 上級者（Kubernetes, Helm, AWSの実務経験あり）
   Advanced — Hands-on experience with Kubernetes, Helm, and AWS
D) 混在（初心者から中級者まで幅広い受講者を想定）
   Mixed — Range from beginners to intermediates
E) Other (please describe after [Answer]: tag below)

[Answer]: E. まずはAで。今後対象者のレベルを上げたものも作成したい

---

## Question 2
デプロイするサンプルアプリケーションの種類は何ですか？
(What type of sample application should be deployed?)

A) シンプルなWebアプリケーション（フロントエンド + バックエンドAPI）
   Simple Web App (Frontend + Backend API)
B) マイクロサービス構成（複数のサービスが連携する構成）
   Microservices (multiple services interacting)
C) シングルサービスのREST API（バックエンドのみ）
   Single REST API service (backend only)
D) 既存のOSSアプリ（例：Nginx, WordPress, Grafana）を活用
   Existing OSS application (e.g., Nginx, WordPress, Grafana)
E) Other (please describe after [Answer]: tag below)

[Answer]: E. いったんAで。Question1の回答に応じて幅を持たせたい

---

## Question 3
サンプルアプリケーションのプログラミング言語/フレームワークは何を使用しますか？
(What programming language/framework for the sample application?)

A) Node.js / Express
B) Python / FastAPI または Flask
C) Java / Spring Boot
D) Go
E) Other (please describe after [Answer]: tag below)

[Answer]: E. お任せ

---

## Question 4
EKSクラスターのプロビジョニング方法は何を使用しますか？
(What method should be used to provision the EKS cluster?)

A) eksctl（シンプルなCLIツール、入門向け）
   eksctl (simple CLI tool, beginner-friendly)
B) Terraform（IaCとして管理、本番運用向け）
   Terraform (IaC management, production-oriented)
C) AWS CDK（プログラマブルなIaC）
   AWS CDK (programmable IaC)
D) AWS Console（GUIによる操作、最も手軽）
   AWS Console (GUI-based, easiest to start)
E) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Question 5
ハンズオンで扱うHelmの範囲はどの程度ですか？
(What is the scope of Helm topics to cover in the hands-on?)

A) 基礎のみ（既存のHelmチャートを使ってデプロイする）
   Basics only — Use existing Helm charts for deployment
B) 標準（カスタムHelmチャートを作成してデプロイする）
   Standard — Create custom Helm charts for deployment
C) 発展（Helmチャートのテスト、サブチャート、Helmfileも含む）
   Advanced — Include chart testing, subcharts, and Helmfile
D) Other (please describe after [Answer]: tag below)

[Answer]: D. いったんAで。Question1の回答に応じて幅をもたせる

---

## Question 6
ハンズオンに含めたいトピックはどれですか？（複数選択可 - 該当するものをすべて記載）
(Which topics should be included? List all that apply)

A) ネットワーキング（Ingress, Service, LoadBalancer）
   Networking (Ingress, Service, LoadBalancer)
B) ストレージ（PersistentVolume, EBS, EFS）
   Storage (PersistentVolume, EBS, EFS)
C) オートスケーリング（HPA, Cluster Autoscaler）
   Auto-scaling (HPA, Cluster Autoscaler)
D) モニタリング・オブザーバビリティ（Prometheus, Grafana）
   Monitoring & Observability (Prometheus, Grafana)
E) CI/CDパイプライン（GitHub Actions, ArgoCD等）
   CI/CD Pipeline (GitHub Actions, ArgoCD, etc.)
F) Other (please describe after [Answer]: tag below)

[Answer]: F. Question1に応じて幅を持たせたい

---

## Question 7
CI/CDパイプラインを含める場合、どのツールを使用しますか？
(If CI/CD is included, what tool should be used?)

A) GitHub Actions
B) AWS CodePipeline + CodeBuild
C) ArgoCD（GitOpsアプローチ）
   ArgoCD (GitOps approach)
D) CI/CDは含めない
   Do not include CI/CD
E) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 8
ハンズオン参加者がAWSアカウントをどのように用意することを想定していますか？
(How should participants prepare their AWS account?)

A) 個人のAWSアカウントを使用（Free Tier範囲内で可能な限り実施）
   Personal AWS account (minimize costs, Free Tier where possible)
B) 組織のAWSアカウントを使用（コスト管理は参加者の責任）
   Organization's AWS account (cost management is participant's responsibility)
C) AWS提供のワークショップアカウント（Event Engine等）を使用
   Workshop-provided account (Event Engine, etc.)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Question 9
ハンズオンの成果物形式はどうすればよいですか？
(What format should the hands-on deliverables take?)

A) Markdownファイルによる手順書 + Helmチャート/YAMLファイル
   Markdown step-by-step guide + Helm charts/YAML files
B) GitHubリポジトリ形式（README + コード）
   GitHub repository format (README + code)
C) Jupyter Notebookまたはインタラクティブなドキュメント
   Jupyter Notebook or interactive document
D) Other (please describe after [Answer]: tag below)

[Answer]: B. パブリックリポジトリ

---

## Question 10
セキュリティ関連の要件はありますか？
(Are there security-related requirements?)

A) 基本的なセキュリティ（IAMロール、セキュリティグループ、RBAC）を含める
   Include basic security (IAM roles, security groups, RBAC)
B) セキュリティは最小限にして、まず動かすことを優先する
   Minimize security for now, prioritize getting things running first
C) 高度なセキュリティ（Network Policy, OPA, Pod Security Standards）も含める
   Include advanced security (Network Policy, OPA, Pod Security Standards)
D) Other (please describe after [Answer]: tag below)

[Answer]: D. Question1に応じて幅を持たせたい

---

## Question 11 (Extension Opt-In): Security Extensions
Should security extension rules be enforced for this project?

A) Yes — enforce all SECURITY rules as blocking constraints (recommended for production-grade applications)
B) No — skip all SECURITY rules (suitable for PoCs, prototypes, and experimental projects)
C) Other (please describe after [Answer]: tag below)

[Answer]: C. Question 1に応じて幅を持たせたい

---

## Question 12 (Extension Opt-In): Property-Based Testing Extension
Should property-based testing (PBT) rules be enforced for this project?

A) Yes — enforce all PBT rules as blocking constraints (recommended for projects with business logic, data transformations, serialization, or stateful components)
B) Partial — enforce PBT rules only for pure functions and serialization round-trips (suitable for projects with limited algorithmic complexity)
C) No — skip all PBT rules (suitable for simple CRUD applications, UI-only projects, or thin integration layers with no significant business logic)
D) Other (please describe after [Answer]: tag below)

[Answer]: D. Question 1に応じて幅を持たせたい

---
