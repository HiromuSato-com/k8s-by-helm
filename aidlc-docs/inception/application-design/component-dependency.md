# Component Dependencies & Communication Patterns
# Helm + Kubernetes on AWS EKS Hands-on Guide

---

## Dependency Matrix

| Component | Depends On | Depended By |
|---|---|---|
| frontend (Nginx) | ECR (image), helm/frontend chart | ALB Ingress |
| backend (Flask) | ECR (image), helm/backend chart | ALB Ingress |
| container-registry (ECR) | Terraform ecr module | frontend, backend, GitHub Actions |
| terraform vpc module | AWS Account | terraform eks module |
| terraform eks module | vpc module | terraform iam module, Helm (AWS LB Controller) |
| terraform iam module | eks module (OIDC) | GitHub Actions (OIDC role), AWS LB Controller |
| terraform ecr module | (none - independent) | GitHub Actions, frontend, backend |
| helm/frontend | EKS cluster, ECR frontend image | ALB Ingress (/パス) |
| helm/backend | EKS cluster, ECR backend image | ALB Ingress (/apiパス) |
| aws-lb-controller | EKS cluster, IAM (IRSA) | ALB Ingress resource |
| ALB Ingress | aws-lb-controller, frontend Service, backend Service | Users (Internet) |
| GitHub Actions | ECR, EKS (kubeconfig), IAM (OIDC role) | (CI/CD orchestrator) |

---

## Terraform Provisioning Order (依存関係による順序)

```
[Step 1 - Parallel]
  ecr module          (独立: VPC/EKS不要)
  vpc module          (独立: AWSアカウントのみ依存)

[Step 2]
  eks module          (requires: vpc module outputs)

[Step 3]
  iam module          (requires: eks module OIDC provider ARN)

[Step 4 - Manual steps after Terraform]
  kubectl apply       (requires: EKS cluster + kubeconfig)
  helm install        (requires: EKS cluster + kubeconfig)
```

---

## Kubernetes Resource Dependencies (デプロイ順序)

```
[Step 1]
  Namespace: handson

[Step 2 - Parallel]
  AWS LB Controller   (helm install, kube-system namespace)

[Step 3 - Parallel after Step 2]
  backend Deployment + Service    (helm install backend)
  frontend Deployment + Service   (helm install frontend)

[Step 4]
  Ingress resource    (requires: frontend Service, backend Service, aws-lb-controller)
  → ALB automatically created by aws-lb-controller
```

---

## Data Flow Diagrams

### User Request Flow (本番時)

```
[User Browser]
      |
      | HTTP GET /
      v
[AWS ALB: internet-facing]
      |
      | Path: /
      v
[frontend ClusterIP Service :80]
      |
      v
[Nginx Pod]
      |
      | serves index.html
      v
[User Browser]
      |
      | JavaScript: fetch('/api/hello')
      v
[AWS ALB]
      |
      | Path: /api
      v
[backend ClusterIP Service :5000]
      |
      v
[Flask Pod]
      |
      | returns JSON: {message, pod_name, ...}
      v
[User Browser: displays response]
```

### CI/CD Deployment Flow

```
[Developer: git push → main]
      |
      v
[GitHub Actions Trigger]
      |
      +----[Job: build-and-push]----+
      |    docker build frontend     |
      |    docker push → ECR        |
      |    docker build backend      |
      |    docker push → ECR        |
      +-----------------------------+
      |
      +----[Job: deploy (after build-and-push)]----+
           aws eks update-kubeconfig               |
           helm upgrade --install frontend         |
           helm upgrade --install backend          |
           kubectl rollout status                  |
           +----------------------------------------+
```

### Terraform → EKS Provisioning Flow

```
[Terraform apply]
      |
      +-- [ecr module]
      |       └── creates ECR repos → outputs: repository_urls{}
      |
      +-- [vpc module]
      |       └── creates VPC/subnets → outputs: vpc_id, subnet_ids
      |
      +-- [eks module] (uses vpc outputs)
      |       └── creates EKS cluster → outputs: cluster_name, oidc_provider_arn
      |
      +-- [iam module] (uses eks outputs)
              └── creates IAM roles → outputs: role_arns{}

[Manual: aws eks update-kubeconfig]
      └── configures local kubectl to connect to EKS

[helm install aws-load-balancer-controller]
      └── installs ALB Controller (uses IAM IRSA role)

[helm install backend, frontend]
      └── deploys application pods

[kubectl apply ingress.yaml]
      └── creates ALB via aws-lb-controller
```

---

## Communication Patterns

| Pattern | Components | Protocol | Description |
|---|---|---|---|
| HTTP (External) | User → ALB | HTTP/HTTPS | ユーザーからのリクエスト |
| HTTP (Internal) | ALB → frontend Service | HTTP | ALBからNginxへのルーティング |
| HTTP (Internal) | ALB → backend Service | HTTP | ALBからFlaskへのルーティング |
| K8s DNS | (internal) | DNS | Pod間通信（`backend.handson.svc.cluster.local`） |
| HTTPS | GitHub Actions → ECR | HTTPS | イメージプッシュ/プル |
| HTTPS | GitHub Actions → EKS API | HTTPS | kubectlコマンド |
| Terraform | Terraform → AWS APIs | HTTPS | インフラプロビジョニング |
| OIDC | GitHub Actions → AWS STS | HTTPS | 一時クレデンシャル取得 |

---

## Security Boundary Map

```
[Internet]
    |
    | (HTTP/HTTPS - public)
    v
[AWS ALB] ← Security Group: allow 80/443 from 0.0.0.0/0
    |
    | (HTTP - internal VPC)
    v
[K8s Nodes - Private Subnets] ← Security Group: allow from ALB SG only
    |
    +-- [frontend Pod] ← ClusterIP Service (no direct external access)
    +-- [backend Pod]  ← ClusterIP Service (no direct external access)

[ECR] ← IAM policy: allow push from GitHub Actions role only
        ← IAM policy: allow pull from EKS node role

[EKS API] ← IAM/RBAC: GitHub Actions OIDC role → limited permissions
```
