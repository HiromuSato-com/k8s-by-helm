# Security Test Instructions

## Purpose

Security Baseline Extension（Basic レベル）のコンプライアンス確認と、セキュリティ設定の検証を行います。

---

## Security Baseline Requirements (Enabled)

| 要件 | 対象 | 検証方法 |
|---|---|---|
| 非 root コンテナ | Backend Dockerfile | `USER appuser` の確認 |
| IAM 最小権限 | GitHub Actions ロール | IAM ポリシーのレビュー |
| IRSA | AWS LBC ServiceAccount | Annotation の確認 |
| Secret の非ハードコード | GitHub Actions | 環境変数 / Secrets の使用確認 |
| automountServiceAccountToken: false | backend / frontend SA | ServiceAccount YAML の確認 |

---

## Step 1: コンテナ非 root 実行の確認

```bash
# Backend コンテナが非 root ユーザーで動作していることを確認
BACKEND_POD=$(kubectl get pods -l app.kubernetes.io/name=backend -o jsonpath='{.items[0].metadata.name}')
kubectl exec ${BACKEND_POD} -- whoami
# 期待値: appuser（NOT root）

# UID の確認
kubectl exec ${BACKEND_POD} -- id
# 期待値: uid=1000(appuser) gid=1000(appuser)
```

---

## Step 2: ServiceAccount Token のマウント確認

```bash
# backend ServiceAccount の確認
kubectl get serviceaccount backend -o yaml | grep automount
# 期待値: automountServiceAccountToken: false

# frontend ServiceAccount の確認
kubectl get serviceaccount frontend -o yaml | grep automount
# 期待値: automountServiceAccountToken: false

# Pod 内に Token がマウントされていないことを確認
kubectl exec ${BACKEND_POD} -- ls /var/run/secrets/kubernetes.io/serviceaccount/ 2>&1
# 期待値: ls: /var/run/secrets/kubernetes.io/serviceaccount/: No such file or directory
```

---

## Step 3: IRSA 設定の確認

```bash
# AWS LBC ServiceAccount の IRSA Annotation 確認
kubectl get serviceaccount aws-load-balancer-controller -n kube-system -o yaml | grep role-arn
# 期待値: eks.amazonaws.com/role-arn: arn:aws:iam::...

# OIDC プロバイダーの確認
aws iam list-open-id-connect-providers --query 'OpenIDConnectProviderList[*].Arn'
```

---

## Step 4: Python 依存関係の脆弱性スキャン（Backend）

```bash
cd level-1/app/backend
pip install safety
safety check -r requirements.txt
# Expected: No known security vulnerabilities found.
```

または `pip audit` を使用:

```bash
pip install pip-audit
pip-audit -r requirements.txt
```

---

## Step 5: Docker イメージの脆弱性スキャン（任意）

```bash
# Trivy を使用（要インストール: brew install trivy または apt-get install trivy）
trivy image backend:latest --severity HIGH,CRITICAL
trivy image frontend:latest --severity HIGH,CRITICAL

# ECR 組み込みスキャン（AWS コンソールで確認）
# ECR → リポジトリ → 該当イメージ → スキャン結果
```

---

## Step 6: Terraform IAM ポリシーレビュー

```bash
cd level-1/terraform

# GitHub Actions ロールのポリシーを確認
aws iam get-role-policy \
  --role-name k8s-hands-on-github-actions \
  --policy-name github-actions-policy 2>/dev/null || \
aws iam list-attached-role-policies \
  --role-name k8s-hands-on-github-actions
```

確認ポイント:
- ECR: `ecr:GetAuthorizationToken`, `ecr:BatchCheckLayerAvailability`, `ecr:PutImage` のみ
- EKS: `eks:DescribeCluster` のみ（helm deploy は kubeconfig で行う）
- `s3:*` や `iam:*` などの過剰な権限がないこと

---

## Security Test Summary

| テスト | 期待結果 | 合否 |
|---|---|---|
| Backend が非 root で動作 | `whoami` = `appuser` | |
| automountServiceAccountToken = false | 両 SA で確認 | |
| IRSA Annotation が設定済み | LBC SA に role-arn | |
| pip 依存関係に既知脆弱性なし | `safety check` = 0 vulnerabilities | |
| Terraform に過剰 IAM 権限なし | ポリシーレビュー | |
