# Chapter 4: Helm チャートでのデプロイ

## 概要

このChapterでは、AWS Load Balancer Controller をクラスターにインストールし、カスタム Helm チャートを使って backend と frontend をデプロイします。

**所要時間**: 約25分  
**前提条件**:
- Chapter 2 (EKS クラスター) が完了していること
- Chapter 3 (ECR へのイメージプッシュ) が完了していること
- `kubectl get nodes` でノードが `Ready` 状態であること

---

## 4-1. kubeconfig の更新

```bash
AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
AWS_REGION=ap-northeast-1

aws eks update-kubeconfig \
  --region ${AWS_REGION} \
  --name k8s-hands-on

# ノードの確認
kubectl get nodes
# NAME                          STATUS   ROLES    AGE   VERSION
# ip-10-0-x-x.ec2.internal     Ready    <none>   Xm    v1.35.x
```

---

## 4-2. AWS Load Balancer Controller のインストール

AWS Load Balancer Controller は Kubernetes Ingress から ALB を自動作成するコントローラーです。

### Helm リポジトリの追加

```bash
helm repo add eks https://aws.github.io/eks-charts
helm repo update
```

### IRSA サービスアカウントの確認

Terraform で作成した IRSA ロールの ARN を取得します:

```bash
cd level-1/terraform
AWS_LBC_ROLE_ARN=$(terraform output -raw iam_aws_lbc_role_arn)
echo "AWS LBC Role ARN: ${AWS_LBC_ROLE_ARN}"
cd ../..
```

### AWS Load Balancer Controller インストール

```bash
helm upgrade --install aws-load-balancer-controller eks/aws-load-balancer-controller \
  --namespace kube-system \
  --set clusterName=k8s-hands-on \
  --set serviceAccount.create=true \
  --set serviceAccount.name=aws-load-balancer-controller \
  --set serviceAccount.annotations."eks\.amazonaws\.com/role-arn"=${AWS_LBC_ROLE_ARN} \
  --wait \
  --timeout 5m
```

### インストール確認

```bash
kubectl get pods -n kube-system -l app.kubernetes.io/name=aws-load-balancer-controller
# NAME                                            READY   STATUS    RESTARTS   AGE
# aws-load-balancer-controller-xxxxxxxxx-xxxxx    1/1     Running   0          Xm
```

---

## 4-3. ECR URI の取得

```bash
cd level-1/terraform
BACKEND_URI=$(terraform output -raw ecr_backend_url)
FRONTEND_URI=$(terraform output -raw ecr_frontend_url)
IMAGE_TAG=latest   # Chapter 3 でプッシュしたタグ
cd ../..

echo "Backend:  ${BACKEND_URI}:${IMAGE_TAG}"
echo "Frontend: ${FRONTEND_URI}:${IMAGE_TAG}"
```

---

## 4-4. Backend のデプロイ

```bash
helm upgrade --install backend ./level-1/helm/backend \
  --namespace default \
  --set image.repository=${BACKEND_URI} \
  --set image.tag=${IMAGE_TAG} \
  --wait \
  --timeout 5m
```

デプロイ確認:

```bash
kubectl get pods -l app.kubernetes.io/name=backend
# NAME                       READY   STATUS    RESTARTS   AGE
# backend-xxxxxxxxx-xxxxx    1/1     Running   0          Xm

kubectl get service backend
# NAME      TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)    AGE
# backend   ClusterIP   172.20.x.x      <none>        5000/TCP   Xm
```

---

## 4-5. Frontend のデプロイ

```bash
helm upgrade --install frontend ./level-1/helm/frontend \
  --namespace default \
  --set image.repository=${FRONTEND_URI} \
  --set image.tag=${IMAGE_TAG} \
  --set backendServiceName=backend \
  --wait \
  --timeout 5m
```

デプロイ確認:

```bash
kubectl get pods -l app.kubernetes.io/name=frontend
# NAME                        READY   STATUS    RESTARTS   AGE
# frontend-xxxxxxxxx-xxxxx    1/1     Running   0          Xm

kubectl get service frontend
# NAME       TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)   AGE
# frontend   ClusterIP   172.20.x.x      <none>        80/TCP    Xm
```

---

## 4-6. Ingress (ALB) の確認

```bash
kubectl get ingress frontend
# NAME       CLASS   HOSTS   ADDRESS                                    PORTS   AGE
# frontend   alb     *       k8s-xxx.ap-northeast-1.elb.amazonaws.com   80      Xm
```

ALB の作成には 2〜3 分かかります。`ADDRESS` 列に DNS 名が表示されたら完了です。

> ALB が作成されない場合は `kubectl describe ingress frontend` で events を確認してください。

---

## 4-7. 確認チェックリスト

- [ ] `kubectl get pods` で backend と frontend が `Running` 状態
- [ ] `kubectl get ingress` で ALB の ADDRESS が表示されている
- [ ] AWS コンソールの EC2 → Load Balancers で ALB が `active` になっている

[次へ: Chapter 5 — GitHub Actions CI/CD →](05-cicd.md)
