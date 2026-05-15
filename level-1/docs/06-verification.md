# Chapter 6: 動作確認

## 概要

このChapterでは、デプロイしたアプリケーションのエンドツーエンド動作確認を行います。

**所要時間**: 約15分  
**前提条件**:
- Chapter 4 または Chapter 5 でデプロイが完了していること
- `kubectl get ingress` で ALB の ADDRESS が表示されていること

---

## 6-1. ALB DNS 名の取得

```bash
ALB_DNS=$(kubectl get ingress frontend -o jsonpath='{.status.loadBalancer.ingress[0].hostname}')
echo "ALB DNS: ${ALB_DNS}"
# k8s-default-frontend-xxxx.ap-northeast-1.elb.amazonaws.com
```

> ALB の作成直後は DNS が解決されるまで数分かかります。

---

## 6-2. ヘルスチェック確認

```bash
# フロントエンド（nginx root）
curl -s -o /dev/null -w "%{http_code}" http://${ALB_DNS}/
# 期待値: 200

# バックエンドヘルスエンドポイント（Ingress 経由）
curl -s http://${ALB_DNS}/api/hello | python3 -m json.tool
```

期待するレスポンス:

```json
{
    "message": "Hello from Kubernetes!",
    "pod_name": "backend-xxxxxxxxx-xxxxx",
    "namespace": "default",
    "pod_ip": "10.0.x.x",
    "node_name": "ip-10-0-x-x.ap-northeast-1.compute.internal"
}
```

**ポイント**: `pod_name` / `pod_ip` / `node_name` は Kubernetes の **Downward API** から取得しています。Pod を再起動すると値が変わります。

---

## 6-3. ブラウザでの確認

ブラウザで以下の URL を開きます:

```
http://<ALB_DNS>/
```

ダッシュボードが表示され、右側に Pod 情報が表示されることを確認します:

| 表示項目 | 期待値 |
|---|---|
| Status | Connected |
| Message | Hello from Kubernetes! |
| Pod Name | backend-xxx-xxx（Pod名） |
| Namespace | default |
| Pod IP | 10.0.x.x（内部 IP） |
| Node Name | EC2インスタンス名 |

---

## 6-4. kubectl による確認

### Pod の状態確認

```bash
# 全 Pod の状態
kubectl get pods -o wide

# Pod の詳細（イベント含む）
kubectl describe pod -l app.kubernetes.io/name=backend
```

### ログの確認

```bash
# Backend ログ（アクセスログ確認）
kubectl logs -l app.kubernetes.io/name=backend --tail=20

# Frontend ログ（Nginx アクセスログ）
kubectl logs -l app.kubernetes.io/name=frontend --tail=20
```

### サービス確認

```bash
kubectl get services
# NAME         TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)    AGE
# backend      ClusterIP   172.20.x.x      <none>        5000/TCP   Xm
# frontend     ClusterIP   172.20.x.x      <none>        80/TCP     Xm
# kubernetes   ClusterIP   172.20.0.1      <none>        443/TCP    Xm
```

### Ingress 確認

```bash
kubectl describe ingress frontend
# Events セクションで ALB 作成のイベントを確認
```

---

## 6-5. Helm リリース確認

```bash
helm list
# NAME      NAMESPACE   REVISION   UPDATED   STATUS     CHART           APP VERSION
# backend   default     1          ...        deployed   backend-0.1.0   latest
# frontend  default     1          ...        deployed   frontend-0.1.0  latest

# values の確認
helm get values backend
helm get values frontend
```

---

## 6-6. トラブルシューティング

| 症状 | 確認コマンド | 対処 |
|---|---|---|
| Pod が `Pending` | `kubectl describe pod <name>` | リソース不足 / ImagePullBackOff |
| `ImagePullBackOff` | `kubectl describe pod <name>` | ECR URI / タグが正しいか確認 |
| `/api/hello` が 502 | `kubectl logs -l app=backend` | backend Pod が起動しているか確認 |
| ALB DNS が解決されない | `nslookup ${ALB_DNS}` | ALB 作成後 5 分程度待つ |
| フロントエンドが表示されない | `kubectl logs -l app=frontend` | nginx.conf の ConfigMap を確認 |

---

## 6-7. 確認チェックリスト

- [ ] `curl http://${ALB_DNS}/api/hello` が JSON レスポンスを返す
- [ ] レスポンスに `pod_name` / `pod_ip` / `node_name` が含まれている
- [ ] ブラウザで `http://${ALB_DNS}/` にアクセスしてダッシュボードが表示される
- [ ] `kubectl get pods` で backend・frontend が `Running` 状態
- [ ] `helm list` で両リリースが `deployed` 状態

[次へ: Chapter 7 — クリーンアップ →](07-cleanup.md)
