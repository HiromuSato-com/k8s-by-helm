# Tech Stack Decisions — Unit 3: Kubernetes Deployment

## Helm Chart 構成

| Component | Technology | Version | Rationale |
|---|---|---|---|
| Package Manager | Helm | >= 3.12 | K8s デプロイの業界標準 |
| Backend Chart | Custom Helm Chart | 0.1.0 | Flask API向けシンプル構成 |
| Frontend Chart | Custom Helm Chart | 0.1.0 | Nginx + ConfigMap (nginx.conf) |
| ALB Controller | Helm (aws/eks-charts) | v1.8.x | AWS ALB管理の標準 |

## Kubernetes リソース設計

| Resource | Backend | Frontend | Notes |
|---|---|---|---|
| Deployment | 1 replica | 1 replica | values.yaml で変数化 |
| Service | ClusterIP:5000 | ClusterIP:80 | Ingress経由でのみ公開 |
| ConfigMap | - | nginx.conf | Ingressプロキシ設定 |
| ServiceAccount | `backend` | `frontend` | automountToken: false |
| Ingress | (共通) | `/` path | AWS ALB Ingress |

## Ingress 設計

```yaml
# Ingress annotations
kubernetes.io/ingress.class: alb
alb.ingress.kubernetes.io/scheme: internet-facing
alb.ingress.kubernetes.io/target-type: ip

# Path rules
/       → frontend:80   (prefix)
/api/   → backend:5000  (prefix)
```

## CI/CD スタック

| Component | Technology | Notes |
|---|---|---|
| CI/CD Platform | GitHub Actions | OIDC認証 |
| Build workflow | build-push.yml | Docker build → ECR push |
| Deploy workflow | deploy.yml | Helm upgrade --install |
| AWS Auth | OIDC (oidc-provider) | IAMロール直接引き受け、長期認証情報不要 |

## Namespace 設計

| Namespace | 用途 | 作成方法 |
|---|---|---|
| `handson` | アプリケーション Pod/Service/Ingress | kubectl create namespace |
| `kube-system` | aws-load-balancer-controller | 既存 |

## AWS Load Balancer Controller インストール

```bash
# helm repo追加
helm repo add eks https://aws.github.io/eks-charts
helm repo update

# インストール (lb_controller_role_arn = terraform output lb_controller_role_arn)
helm install aws-load-balancer-controller eks/aws-load-balancer-controller \
  --namespace kube-system \
  --set clusterName=k8s-hands-on \
  --set serviceAccount.create=true \
  --set serviceAccount.name=aws-load-balancer-controller \
  --set "serviceAccount.annotations.eks\.amazonaws\.com/role-arn=<lb_controller_role_arn>"
```
