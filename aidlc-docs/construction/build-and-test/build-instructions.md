# Build Instructions

## Overview

このプロジェクトは3つのビルドコンポーネントで構成されます:

| Component | Build Tool | Artifact |
|---|---|---|
| Backend (Flask) | Docker | ECR イメージ |
| Frontend (Nginx) | Docker | ECR イメージ |
| Infrastructure | Terraform | AWS リソース |

---

## Prerequisites

| Tool | Version | 用途 |
|---|---|---|
| Docker Desktop | 最新推奨 | コンテナイメージのビルド |
| Terraform | >= 1.9.0 | インフラのプロビジョニング |
| AWS CLI | v2.x | ECR 認証・リソース操作 |
| Python | 3.11+ | Backend ローカルテスト |

**Environment Variables**:

```bash
export AWS_REGION=ap-northeast-1
export AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
export BACKEND_ECR_URI="${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/k8s-hands-on/backend"
export FRONTEND_ECR_URI="${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/k8s-hands-on/frontend"
export IMAGE_TAG=$(git rev-parse --short HEAD)
```

---

## Build Steps

### 1. Backend Docker イメージのビルド

```bash
cd level-1/app/backend

docker build -t backend:${IMAGE_TAG} .
docker tag backend:${IMAGE_TAG} ${BACKEND_ECR_URI}:${IMAGE_TAG}
docker tag backend:${IMAGE_TAG} ${BACKEND_ECR_URI}:latest
```

**Expected Output**:
```
Successfully built <image-id>
Successfully tagged backend:<tag>
```

### 2. Frontend Docker イメージのビルド

```bash
cd level-1/app/frontend

docker build -t frontend:${IMAGE_TAG} .
docker tag frontend:${IMAGE_TAG} ${FRONTEND_ECR_URI}:${IMAGE_TAG}
docker tag frontend:${IMAGE_TAG} ${FRONTEND_ECR_URI}:latest
```

### 3. ローカルイメージの確認

```bash
docker images | grep -E "(backend|frontend)"
# REPOSITORY   TAG       IMAGE ID       CREATED         SIZE
# backend      <tag>     xxxxxxxxxxxxx   X seconds ago   xxx MB
# frontend     <tag>     xxxxxxxxxxxxx   X seconds ago   xxx MB
```

### 4. ECR への Push

```bash
# ECR 認証
aws ecr get-login-password --region ${AWS_REGION} | \
  docker login --username AWS --password-stdin \
  ${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com

# Backend push
docker push ${BACKEND_ECR_URI}:${IMAGE_TAG}
docker push ${BACKEND_ECR_URI}:latest

# Frontend push
docker push ${FRONTEND_ECR_URI}:${IMAGE_TAG}
docker push ${FRONTEND_ECR_URI}:latest
```

### 5. Terraform Validate（Infrastructure）

```bash
cd level-1/terraform
terraform init -backend=false
terraform validate
# Output: Success! The configuration is valid.
```

### 6. Helm Lint（Kubernetes Deployment）

```bash
# Backend チャートの検証
helm lint level-1/helm/backend

# Frontend チャートの検証
helm lint level-1/helm/frontend

# Expected Output: 1 chart(s) linted, 0 chart(s) failed
```

---

## Build Artifacts

| Artifact | Location | 備考 |
|---|---|---|
| Backend イメージ | ECR: `k8s-hands-on/backend:<tag>` | Flask アプリ |
| Frontend イメージ | ECR: `k8s-hands-on/frontend:<tag>` | Nginx + HTML |
| Terraform State | S3: `k8s-hands-on-tfstate-<account>` | リモート State |

---

## Troubleshooting

### Docker ビルドが失敗する

```
ERROR: failed to solve: python:3.11-slim: ...
```
- Docker Desktop が起動しているか確認
- `docker pull python:3.11-slim` でベースイメージが取得できるか確認

### ECR Push が `denied` になる

```
denied: Your authorization token has expired.
```
- `aws ecr get-login-password` を再実行して再認証

### Helm Lint が失敗する

- `helm lint --debug level-1/helm/backend` で詳細エラーを確認
- values.yaml の必須フィールドが定義されているか確認
