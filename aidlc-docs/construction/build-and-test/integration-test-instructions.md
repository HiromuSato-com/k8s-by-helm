# Integration Test Instructions

## Purpose

Backend と Frontend サービス間の連携、および Kubernetes/AWS インフラとのエンドツーエンド統合を検証します。

---

## Integration Test Scenarios

### Scenario 1: Frontend → Backend プロキシ通信

**What**: Nginx の `/api/` proxy_pass が Backend Flask サービスに正しくルーティングされること  
**Environment**: EKS クラスター上のデプロイ済み環境（Chapter 4 完了後）

**Steps**:

```bash
# 1. ALB DNS 名を取得
ALB_DNS=$(kubectl get ingress frontend -o jsonpath='{.status.loadBalancer.ingress[0].hostname}')

# 2. Backend ヘルスエンドポイント（Frontend 経由）
curl -s http://${ALB_DNS}/api/hello

# 3. 期待するレスポンス
# {
#   "message": "Hello from Kubernetes!",
#   "pod_name": "backend-xxx-xxx",
#   "namespace": "default",
#   "pod_ip": "10.0.x.x",
#   "node_name": "ip-10-0-x-x.ap-northeast-1.compute.internal"
# }
```

**Expected Results**:
- HTTP 200 OK
- `message` フィールドが `"Hello from Kubernetes!"` であること
- `pod_name` / `namespace` / `pod_ip` / `node_name` が全て非 `null` であること

---

### Scenario 2: Kubernetes Downward API → Flask レスポンス連携

**What**: Pod の環境変数（Downward API）が Flask アプリのレスポンスに正しく反映されること

```bash
# Pod 名を取得
BACKEND_POD=$(kubectl get pods -l app.kubernetes.io/name=backend -o jsonpath='{.items[0].metadata.name}')

# Pod の環境変数確認
kubectl exec ${BACKEND_POD} -- env | grep -E "(POD_NAME|POD_NAMESPACE|POD_IP|NODE_NAME)"

# API レスポンスの pod_name が kubectl の Pod 名と一致することを確認
API_POD_NAME=$(curl -s http://${ALB_DNS}/api/hello | python3 -c "import sys,json; print(json.load(sys.stdin)['pod_name'])")
echo "API: ${API_POD_NAME}"
echo "K8s: ${BACKEND_POD}"
# 両者が一致すること
```

---

### Scenario 3: Helm values → ConfigMap → Nginx 設定の連携

**What**: `values.yaml` の `backendServiceName` が nginx.conf の `proxy_pass` に正しく反映されること

```bash
# ConfigMap の内容確認
kubectl get configmap -l app.kubernetes.io/name=frontend -o yaml | grep proxy_pass
# Expected: proxy_pass http://backend:5000/api/;

# Backend サービス名が values.yaml と一致することを確認
helm get values frontend | grep backendServiceName
# backendServiceName: backend
```

---

### Scenario 4: GitHub Actions → ECR → EKS デプロイ連携（CI/CD）

**What**: git push → ビルド → ECR push → helm deploy のパイプラインが正常に動作すること  
**Environment**: Chapter 5 完了後

**Steps**:

```bash
# 1. ダミーコミットをプッシュ（CI/CD トリガー）
git commit --allow-empty -m "ci: integration test trigger"
git push origin main

# 2. GitHub Actions の完了を待つ（約5〜10分）
# GitHub リポジトリの Actions タブで確認

# 3. 新しい image tag が EKS にデプロイされたことを確認
NEW_SHA=$(git rev-parse --short HEAD)
kubectl get pods -l app.kubernetes.io/name=backend -o jsonpath='{.items[0].spec.containers[0].image}' | grep ${NEW_SHA}
```

---

## Cleanup

統合テスト環境はそのままハンズオン環境として使用します。  
最終的なクリーンアップは [07-cleanup.md](../../level-1/docs/07-cleanup.md) を参照してください。

---

## Troubleshooting

| Scenario | エラー | 対処 |
|---|---|---|
| 1 | `curl: (6) Could not resolve host` | ALB の DNS 伝播を待つ（最大5分） |
| 2 | `pod_name` と `kubectl` の Pod 名が不一致 | 複数 Pod がある場合は全 Pod に対して確認 |
| 3 | `proxy_pass` が `backend` でない | `helm upgrade` で `--set backendServiceName=backend` を再実行 |
| 4 | GitHub Actions が失敗 | `05-cicd.md` のトラブルシューティングを参照 |
