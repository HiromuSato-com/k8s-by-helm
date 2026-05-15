# Unit of Work Plan
# Helm + Kubernetes on AWS EKS Hands-on Guide

## Plan Checklist

- [x] Q&A: ユニット分割方針をユーザーと確認
- [x] unit-of-work.md: ユニット定義と責務を生成
- [x] unit-of-work-dependency.md: ユニット間依存関係マトリクスを生成
- [x] unit-of-work-story-map.md: 機能要件とユニットのマッピングを生成
- [x] チェックボックスを更新して完了を確認

---

## Proposed Unit Decomposition

Application Designの結果から、以下の5ユニット分割を提案します:

| # | Unit Name | 主要コンポーネント | 技術 |
|---|---|---|---|
| 1 | Sample Application | Frontend (Nginx) + Backend (Flask) | Docker, Python, HTML |
| 2 | Infrastructure | Terraform モジュール群 (vpc/eks/iam/ecr) | Terraform, AWS |
| 3 | Kubernetes Deployment | Helm チャート + Ingress 設定 | Helm, K8s YAML |
| 4 | CI/CD Pipeline | GitHub Actions ワークフロー | GitHub Actions |
| 5 | Hands-on Documentation | 9章構成の手順書 | Markdown |

---

## Unit Decomposition Questions

以下の質問に回答してください。各 `[Answer]:` タグの後に選択肢の英字を記入してください。

---

### Question 1
ユニットの分割粒度はどの程度にしますか？
(What level of unit granularity is preferred?)

A) **5ユニット分割（上記提案通り）** — 各コンポーネントを独立したユニットとして管理
   5 units as proposed — each component as independent unit

B) **3ユニット統合** — アプリ+Helm / インフラ+CI-CD / ドキュメント
   3 merged units — App+Helm / Infra+CICD / Documentation

C) **4ユニット** — アプリ / インフラ / K8sデプロイ(Helm+CI-CD) / ドキュメント
   4 units — App / Infra / K8s Deploy (Helm+CICD) / Docs

D) Other (please describe after [Answer]: tag below)

[Answer]: C

---

### Question 2
ユニットの実装順序はどのようにしますか？
(What should be the implementation sequence?)

A) **アプリ優先** — Unit1(App) → Unit2(Infra) → Unit3(Helm) → Unit4(CI/CD) → Unit5(Docs)
   App-first: Build the sample app locally, then provision infra, then deploy

B) **インフラ優先** — Unit2(Infra) → Unit1(App) → Unit3(Helm) → Unit4(CI/CD) → Unit5(Docs)
   Infra-first: Provision EKS first, then build app and deploy

C) **ドキュメント並行** — Unit1〜4を順番に進めつつ、Unit5は各ユニットに並行して作成
   Docs-parallel: Units 1-4 in sequence, Unit5 written alongside each unit

D) Other (please describe after [Answer]: tag below)

[Answer]: D. ベストプラクティスに任せます

---

### Question 3
ドキュメント（Unit5）の作成タイミングはどうしますか？
(When should the hands-on documentation be created?)

A) **コード後** — コード・設定ファイルが完成した後にまとめてドキュメント作成
   After code — write all documentation after all code is complete

B) **コードと並行** — 各ユニットのコード生成と同時にそのユニットのドキュメントも作成
   Alongside code — write each unit's documentation during that unit's code generation

C) **コード前** — ドキュメント（手順書）を先に作成し、それに合わせてコードを実装
   Before code — write the guide first, then implement the code to match

D) Other (please describe after [Answer]: tag below)

[Answer]: D. 最適な手順に任せます

---

### Question 4
Terraformのユニット（Unit2）の範囲はどのようにしますか？
(What is the scope of the Terraform unit?)

A) **全モジュール一括（vpc+eks+iam+ecr）** — 1回のterraform applyで全インフラを構築
   All modules together — single terraform apply for all infrastructure

B) **段階的適用** — ecr単独 → vpc+eks+iam の順で2段階に分けて適用
   Staged apply — ecr first, then vpc+eks+iam in two separate phases

C) Other (please describe after [Answer]: tag below)

[Answer]: B. 同一CI/CDにおいて段階的に作成する

---

回答が完了したら「完了」とお知らせください。
