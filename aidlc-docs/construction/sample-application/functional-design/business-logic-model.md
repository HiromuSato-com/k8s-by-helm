# Business Logic Model — Unit 1: Sample Application

## Backend: Python Flask

### Application Factory

```
create_app()
  |
  +-- Flask(__name__)
  +-- register_routes()
        |
        +-- GET /health    --> health_check()
        +-- GET /api/hello --> hello()
```

### Function: health_check()

**Purpose**: Liveness/Readiness probe endpoint for Kubernetes

**Logic Flow:**
```
Request: GET /health
  |
  v
Return JSON: {
  "status": "ok",
  "service": "backend"
}
HTTP Status: 200
```

**No external dependencies. Always succeeds.**

---

### Function: hello()

**Purpose**: Main API endpoint — returns EKS environment information

**Logic Flow:**
```
Request: GET /api/hello
  |
  v
get_pod_info()
  |
  +-- Read POD_NAME env var
  |     └── fallback: "local-dev"
  +-- Read POD_NAMESPACE env var
  |     └── fallback: "local"
  +-- Read NODE_NAME env var
  |     └── fallback: "local-node"
  |
  v
Return JSON: {
  "message": "Hello from EKS!",
  "version": "1.0.0",
  "pod_name": <POD_NAME>,
  "namespace": <POD_NAMESPACE>,
  "node": <NODE_NAME>
}
HTTP Status: 200
```

**K8s Downward API**: Pod情報はK8s Downward APIによる環境変数から取得
**Local Fallback**: 環境変数が未設定の場合は "local-dev" 等のプレースホルダーで応答

---

### Function: get_pod_info()

**Purpose**: 環境変数からPod情報を収集してdictで返す

```python
def get_pod_info() -> dict:
    return {
        "pod_name":  os.environ.get("POD_NAME", "local-dev"),
        "namespace": os.environ.get("POD_NAMESPACE", "local"),
        "node":      os.environ.get("NODE_NAME", "local-node"),
    }
```

---

## Frontend: Nginx + HTML/JavaScript

### Page Load Flow

```
Browser loads index.html
  |
  v
[initialize()]
  +-- fetchPodInfo() (initial call)
  +-- startAutoRefresh(interval=5000ms)
        |
        +-- setInterval(() => fetchPodInfo(), 5000)
```

### Function: fetchPodInfo()

**Purpose**: バックエンドAPIを呼び出してPod情報を取得・表示

```
fetchPodInfo()
  |
  v
fetch('/api/hello')
  |
  +-- Success (200)
  |     |
  |     v
  |   updateDisplay(data)
  |     +-- pod_name → #pod-name element
  |     +-- namespace → #namespace element
  |     +-- node → #node element
  |     +-- message → #message element
  |     +-- animate card (flash/pulse)
  |
  +-- Error (network / 5xx)
        |
        v
      showError("バックエンドに接続できません")
      +-- retry on next interval
```

### Auto-Refresh Logic

```
Interval: 5000ms (5秒)
|
+-- Call fetchPodInfo()
+-- Update #last-updated timestamp
+-- Update refresh countdown display
+-- On tab visibility change: pause/resume refresh
```

**Tab Visibility**: `document.visibilityState` を監視し、タブ非表示時はAPI呼び出しを停止（不要なリクエスト防止）

---

## Nginx Configuration Logic

```
nginx.conf
  |
  +-- listen 80
  +-- root /usr/share/nginx/html
  +-- index index.html
  +-- location / {
        try_files $uri $uri/ /index.html
      }
  +-- Gzip compression: enabled
  +-- Cache-Control: no-cache for HTML (更新を即座に反映)
```

**Note**: Nginxはプロキシ不要。Ingressがパスベースルーティングを担当。
