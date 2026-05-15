# NFR Design Patterns — Unit 1: Sample Application

## Resilience Patterns

### Pattern 1: Kubernetes Health Probes
**Applies to**: Backend (Flask)

```yaml
livenessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 10   # Flask起動を待つ
  periodSeconds: 30
  failureThreshold: 3        # 3回連続失敗でPod再起動

readinessProbe:
  httpGet:
    path: /health
    port: 5000
  initialDelaySeconds: 5    # 初回チェックを早める
  periodSeconds: 10
  failureThreshold: 3        # 3回連続失敗でトラフィック切断
```

**教育ポイント**: Liveness（再起動判定）とReadiness（トラフィック受付判定）の違いをハンズオンで確認できる。

---

### Pattern 2: Graceful Shutdown
**Applies to**: Backend (Flask)

```yaml
spec:
  terminationGracePeriodSeconds: 30
```

**Flask側の実装**: SIGTERM シグナルを受信した際に処理中のリクエストを完了してから終了。
Flask 組み込みサーバーはデフォルトで graceful shutdown をサポート。

---

### Pattern 3: Exponential Backoff (Frontend)
**Applies to**: Frontend (JavaScript)

```javascript
// 指数バックオフ実装
const RETRY_DELAYS = [1000, 2000, 4000, 8000, 16000, 30000]; // ms
let retryCount = 0;

async function fetchWithBackoff() {
  try {
    const response = await fetch('/api/hello');
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    retryCount = 0;          // 成功時にリセット
    return await response.json();
  } catch (error) {
    const delay = RETRY_DELAYS[Math.min(retryCount, RETRY_DELAYS.length - 1)];
    retryCount++;
    scheduleRetry(delay);    // 次の再試行をスケジュール
    throw error;
  }
}
```

**教育ポイント**: バックエンドが一時的に落ちた際に「バックオフ」が起動する様子をデモできる（`kubectl delete pod` で強制再現可能）。

---

### Pattern 4: Rolling Update Strategy
**Applies to**: Frontend + Backend (Kubernetes)

```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxUnavailable: 1   # 同時に停止できるPod数（ゼロダウンタイム更新）
    maxSurge: 1          # 同時に追加できる余剰Pod数
```

**教育ポイント**: `helm upgrade` 実行時にローリングアップデートが行われる様子を `kubectl rollout status` でリアルタイム観察できる。

---

## Security Patterns

### Pattern 5: Container Security Context
**Applies to**: Frontend + Backend

```yaml
securityContext:                    # Pod レベル
  runAsNonRoot: true
  runAsUser: 1000
  fsGroup: 1000

containers:
  - securityContext:                # コンテナレベル
      allowPrivilegeEscalation: false
      readOnlyRootFilesystem: true  # Backend: tmpfs マウントで /tmp を別途確保
      capabilities:
        drop: ["ALL"]
```

**Backend用 tmpfs マウント** (`readOnlyRootFilesystem: true` との併用):
```yaml
volumeMounts:
  - name: tmp
    mountPath: /tmp
volumes:
  - name: tmp
    emptyDir: {}
```

---

### Pattern 6: Resource Limits (Defense-in-Depth)
**Applies to**: Frontend + Backend

リソース制限はDoS攻撃・バグによるリソース枯渇を防ぐセキュリティ対策でもある。
（NFR Requirements の値を参照: backend 500m/256Mi, frontend 200m/128Mi）

---

## Performance Patterns

### Pattern 7: Nginx Performance Tuning
**Applies to**: Frontend (Nginx ConfigMap)

```nginx
worker_processes auto;              # CPU数に合わせて自動設定
worker_connections 1024;

gzip on;                            # 圧縮有効化
gzip_types text/plain text/css application/javascript;
gzip_min_length 1000;

keepalive_timeout 65;               # keep-alive接続でレイテンシ削減
sendfile on;                        # ファイル送信の最適化
tcp_nopush on;
```

**静的ファイルのキャッシュ制御**:
```nginx
location / {
    add_header Cache-Control "no-cache, must-revalidate";  # HTMLは毎回確認
}
```

---

### Pattern 8: Stateless Application Design
**Applies to**: Backend (Flask)

- Flask アプリはセッション状態を持たない → 水平スケールが容易
- 全リクエストで独立して `os.environ` から Pod 情報を取得
- ロードバランサーが別々のPodに振り分けることで自然にPod名ローテーションが起きる

**教育ポイント**: `replicaCount` を 1→3 に増やすと、ページ自動リフレッシュで異なるPod名が表示される様子をデモできる。
