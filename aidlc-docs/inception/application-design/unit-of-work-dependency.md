# Unit of Work — Dependency Matrix
# Helm + Kubernetes on AWS EKS Hands-on Guide

## Dependency Matrix

| Unit | Depends On | Blocking? | Reason |
|---|---|---|---|
| Unit 1: Sample App | (none) | — | ローカルでビルド・テスト可能 |
| Unit 2: Infrastructure | Unit 1 (ECR stage後) | YES | ECRリポジトリへのイメージプッシュが必要 |
| Unit 3: K8s Deployment | Unit 1 (images), Unit 2 (EKS cluster) | YES | EKSクラスターとコンテナイメージが必要 |
| Unit 4: Documentation | Unit 1, 2, 3 (各章で対応コードが必要) | SOFT | 並行作成可能だが最終確認には全ユニット完了が必要 |

## Dependency Graph

```
[Unit 1: Sample App]
        |
        | (Docker images built & pushed to ECR)
        v
[Unit 2: Infrastructure]
  Stage 1: ECR ← Unit 1 images can be pushed here
  Stage 2: VPC + EKS + IAM
        |
        | (EKS cluster ready + kubeconfig)
        v
[Unit 3: K8s Deployment]
  helm/frontend + helm/backend
  GitHub Actions CI/CD
        |
        | (full stack deployed)
        v
[Unit 4: Documentation]
  (parallel throughout, final review after all units)
```

## Inter-Unit Communication / Handoffs

| From Unit | To Unit | Handoff Artifact | Description |
|---|---|---|---|
| Unit 1 | Unit 2 | Docker image tags (SHA) | ECRプッシュ用のイメージが存在すること |
| Unit 2 | Unit 3 | `cluster_name`, `kubeconfig` | Terraform outputs から取得 |
| Unit 2 | Unit 3 | ECR repository URLs | Helm values.yaml に設定 |
| Unit 2 | Unit 3 | IAM IRSA role ARN | AWS LB Controller ServiceAccount annotation |
| Unit 3 | Unit 4 | Deployed URLs, command examples | ドキュメントの期待出力に使用 |

## Implementation Sequence Detail

```
Week/Session 1:
  [Unit 1 Code Generation]
    ├── app/backend/app.py (Flask)
    ├── app/backend/Dockerfile
    ├── app/frontend/html/index.html
    ├── app/frontend/nginx.conf
    ├── app/frontend/Dockerfile
    └── level-1/docs/03-app-build.md  ← Unit 4 parallel

Week/Session 2:
  [Unit 2 Code Generation]
    ├── terraform/modules/ecr/     ← Stage 1 (先行)
    ├── terraform/modules/vpc/     ← Stage 2
    ├── terraform/modules/eks/     ← Stage 2
    ├── terraform/modules/iam/     ← Stage 2
    ├── terraform/main.tf
    └── level-1/docs/02-eks-provision.md  ← Unit 4 parallel

Week/Session 3:
  [Unit 3 Code Generation]
    ├── helm/frontend/
    ├── helm/backend/
    ├── .github/workflows/build-push.yml
    ├── .github/workflows/deploy.yml
    └── level-1/docs/04〜08-*.md   ← Unit 4 parallel

Week/Session 4:
  [Unit 4 Code Generation - Final]
    ├── README.md
    ├── docs/prerequisites.md
    ├── level-1/README.md
    ├── level-1/docs/01-setup.md
    ├── level-1/docs/09-cleanup.md
    ├── level-2/README.md
    └── level-3/README.md
```

## Parallel vs Sequential Work

| Activity | Type | Notes |
|---|---|---|
| Unit 1 (App Code) | Sequential (first) | EKSなしでローカルテスト可能 |
| Unit 2 (Infra Code) | Sequential (after Unit 1) | ECR stage後にイメージプッシュ |
| Unit 3 (K8s Deploy) | Sequential (after Unit 2) | EKSクラスター必要 |
| Unit 4 (Docs) | Parallel with 1-3 | 各章を対応ユニットと同時に作成 |
| Unit 4 共通章 | After all units | prerequisites, setup, cleanup は最後に確認 |
