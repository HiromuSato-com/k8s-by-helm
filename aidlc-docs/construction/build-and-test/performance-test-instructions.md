# Performance Test Instructions

## Purpose

デプロイ済み API エンドポイントの応答性能を検証し、基本的なレイテンシー・スループット要件を満たすことを確認します。

## Performance Requirements

| 指標 | 目標値 | 備考 |
|---|---|---|
| レスポンスタイム (p50) | < 200ms | `/api/hello` エンドポイント |
| レスポンスタイム (p99) | < 500ms | `/api/hello` エンドポイント |
| スループット | >= 50 req/s | t3.small × 2 ノード構成での目安 |
| エラーレート | < 1% | 5xx エラー |

> **Note**: このハンズオンは t3.small × 2 の最小構成を使用しているため、本番規模の性能は想定しません。基本的な動作確認が目的です。

---

## Prerequisites

```bash
# curl（基本テスト）— 追加インストール不要
# または hey（推奨）
go install github.com/rakyll/hey@latest
# または ab (Apache Bench)
# macOS: brew install httpd
# Ubuntu: apt install apache2-utils
```

---

## Run Performance Tests

### 1. 基本レスポンスタイム確認（curl）

```bash
ALB_DNS=$(kubectl get ingress frontend -o jsonpath='{.status.loadBalancer.ingress[0].hostname}')

# 10回連続リクエスト
for i in $(seq 1 10); do
  curl -s -o /dev/null -w "%{time_total}s\n" http://${ALB_DNS}/api/hello
done
```

期待値: 各リクエスト 0.2 秒以下

### 2. 負荷テスト（hey）

```bash
# 30秒間、同時接続10で負荷をかける
hey -z 30s -c 10 http://${ALB_DNS}/api/hello
```

期待する出力:

```
Summary:
  Total:        30.xxx secs
  Slowest:      x.xxx secs
  Fastest:      0.0xx secs
  Average:      0.1xx secs
  Requests/sec: xx.xx

Response time histogram:
  0.0xx [XX] |■■■■■■■■■■■■■■■■■■■
  0.1xx [XX] |■■■■■■■■■

Status code distribution:
  [200] XXXX responses
```

### 3. 負荷テスト（Apache Bench）

```bash
# 100リクエスト、同時接続10
ab -n 100 -c 10 http://${ALB_DNS}/api/hello
```

---

## Analyze Performance Results

### 確認項目

| 指標 | コマンド / 確認方法 |
|---|---|
| Pod リソース使用率 | `kubectl top pods` |
| Node リソース使用率 | `kubectl top nodes` |
| ALB レイテンシー | AWS コンソール → EC2 → Load Balancers → Monitoring |
| Backend ログ | `kubectl logs -l app.kubernetes.io/name=backend --tail=20` |

### kubectl top による確認

```bash
kubectl top pods
# NAME                        CPU(cores)   MEMORY(bytes)
# backend-xxxxxxxxx-xxxxx     Xm           XXMi
# frontend-xxxxxxxxx-xxxxx    Xm           XXMi
```

### 性能が目標を下回る場合

1. `kubectl top pods` でリソース上限に達していないか確認
2. `values.yaml` の `resources.limits` を引き上げる
3. `replicaCount` を増やして水平スケール
4. EKS ノードグループのインスタンスタイプを大きくする（terraform 変更が必要）

---

## Performance Optimization

| 問題 | 対処 |
|---|---|
| Backend が CPU 上限に達している | `resources.limits.cpu` を 300m → 500m に引き上げ |
| Frontend (Nginx) が遅い | gzip が有効か確認 (`nginx.conf` の `gzip on`) |
| ALB レイテンシーが高い | ターゲットグループのヘルスチェックインターバルを確認 |
