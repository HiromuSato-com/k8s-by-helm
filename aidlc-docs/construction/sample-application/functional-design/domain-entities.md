# Domain Entities — Unit 1: Sample Application

## Entity: PodInfo

**Purpose**: EKS Pod の実行環境情報を表すデータ構造

```python
@dataclass
class PodInfo:
    pod_name:  str   # Kubernetes Pod名 (例: "backend-7d4f9b-xkp2m")
    namespace: str   # Kubernetes Namespace名 (例: "handson")
    node:      str   # Node名 (例: "ip-10-0-1-42.ap-northeast-1.compute.internal")
```

**Source**: K8s Downward API 環境変数
**Fallback**: ローカル実行時は "local-dev" / "local" / "local-node"

**JSON Representation**:
```json
{
  "message": "Hello from EKS!",
  "version": "1.0.0",
  "pod_name": "backend-7d4f9b-xkp2m",
  "namespace": "handson",
  "node": "ip-10-0-1-42.ap-northeast-1.compute.internal"
}
```

---

## Entity: HealthStatus

**Purpose**: サービスのヘルス状態を表すデータ構造

```python
@dataclass
class HealthStatus:
    status:  str  # 常に "ok"
    service: str  # 常に "backend"
```

**JSON Representation**:
```json
{
  "status": "ok",
  "service": "backend"
}
```

---

## Entity: AppConfig (Runtime)

**Purpose**: Flask アプリケーションの実行時設定

```python
@dataclass
class AppConfig:
    port:      int  = 5000   # Flask Listen ポート
    debug:     bool = False  # 本番環境では False
    version:   str  = "1.0.0"
    message:   str  = "Hello from EKS!"
```

---

## Frontend Data Structures (JavaScript)

### PodInfoResponse
```javascript
// /api/hello レスポンスの型定義
{
  message:   string,   // "Hello from EKS!"
  version:   string,   // "1.0.0"
  pod_name:  string,   // Pod名
  namespace: string,   // Namespace名
  node:      string    // Node名
}
```

### UIState
```javascript
{
  loading:     boolean,  // 初回ロード中フラグ
  error:       string|null,  // エラーメッセージ (null=正常)
  lastUpdated: Date|null,    // 最終更新日時
  podInfo:     PodInfoResponse|null  // 最新のPod情報
}
```

---

## K8s Downward API Mapping

| Entity Field | K8s Downward API Env Var | Pod Spec fieldRef |
|---|---|---|
| `pod_name` | `POD_NAME` | `metadata.name` |
| `namespace` | `POD_NAMESPACE` | `metadata.namespace` |
| `node` | `NODE_NAME` | `spec.nodeName` |

**Kubernetes Deployment 設定例:**
```yaml
env:
  - name: POD_NAME
    valueFrom:
      fieldRef:
        fieldPath: metadata.name
  - name: POD_NAMESPACE
    valueFrom:
      fieldRef:
        fieldPath: metadata.namespace
  - name: NODE_NAME
    valueFrom:
      fieldRef:
        fieldPath: spec.nodeName
```
