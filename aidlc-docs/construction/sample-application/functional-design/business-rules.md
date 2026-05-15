# Business Rules — Unit 1: Sample Application

## Backend Rules

### BR-001: Health Check Always Succeeds
- `/health` エンドポイントは常に HTTP 200 と `{"status":"ok"}` を返す
- K8s の Liveness/Readiness Probe に使用
- 外部依存なし（データベース等のチェックなし）

### BR-002: Pod Info Environment Variable Fallback
- K8s Downward API 環境変数が設定されていない場合のフォールバック:

| 環境変数 | K8s 値 | ローカルフォールバック |
|---|---|---|
| `POD_NAME` | Pod 名 | `"local-dev"` |
| `POD_NAMESPACE` | Namespace 名 | `"local"` |
| `NODE_NAME` | Node 名 | `"local-node"` |

- `os.environ.get("VAR_NAME", "fallback")` パターンを使用
- ローカル実行時でも HTTP 200 で応答（エラーにしない）

### BR-003: API Response Format (Immutable)
- `/api/hello` レスポンスは常に以下のフィールドを含む:
  - `message`: string (固定値 `"Hello from EKS!"`)
  - `version`: string (固定値 `"1.0.0"`)
  - `pod_name`: string
  - `namespace`: string
  - `node`: string
- Content-Type: `application/json`

### BR-004: Flask Port
- Flask アプリは **ポート 5000** で Listen
- Dockerfile で `EXPOSE 5000`
- K8s Service の `targetPort: 5000`

### BR-005: No Authentication Required
- Level 1 ではエンドポイントに認証なし
- パブリックアクセス可能（ハンズオン用途）

### BR-006: No CORS Headers Required
- フロントエンドとバックエンドは同一ドメイン（ALB Ingress 経由）でアクセス
- ブラウザが `/api/hello` を呼ぶ際は同一オリジン → CORS 不要

---

## Frontend Rules

### BR-010: Auto-Refresh Interval
- `/api/hello` を **5秒ごと** に自動呼び出し
- `setInterval(fetchPodInfo, 5000)` で実装

### BR-011: Tab Visibility Optimization
- タブが非表示（`document.hidden === true`）の場合は API 呼び出しを停止
- タブが再表示された際に即座に API 呼び出しを再開

### BR-012: Error Display Rules
- API 呼び出し失敗時（ネットワークエラー / 5xx）は「接続エラー」を表示
- エラー状態でも自動リフレッシュは継続（次のインターバルで再試行）
- 成功時は即座にエラー表示を解除

### BR-013: Timestamp Display
- 各 API 呼び出し成功後に「最終更新: HH:MM:SS」を表示
- クライアントのローカル時刻を使用

### BR-014: Loading State
- 初回ロード時に「Loading...」表示
- API 応答後に Pod 情報を表示

---

## Container Rules

### BR-020: Docker Image Base
- Backend: `python:3.11-slim` （軽量、セキュリティパッチ適用済み）
- Frontend: `nginx:1.25-alpine` （軽量、alpine ベース）

### BR-021: Non-Root User
- コンテナは non-root ユーザーで実行
- Backend: `RUN useradd -m appuser && USER appuser`
- Frontend: Nginx の設定で root プロセス不要化

### BR-022: Single Responsibility per Container
- Frontend コンテナ: 静的ファイル配信のみ（プロキシ不要）
- Backend コンテナ: Flask API のみ

### BR-023: Health Check in Dockerfile
- Backend Dockerfile に `HEALTHCHECK` 定義
  ```
  HEALTHCHECK --interval=30s --timeout=5s CMD curl -f http://localhost:5000/health
  ```

### BR-024: Image Tag Strategy
- 本番: Git SHA タグ（`frontend:abc1234`）
- ローカルテスト: `latest` タグ可
