# Code Generation Plan — Unit 1: Sample Application

## Unit Context
- **Unit**: sample-application
- **Workspace Root**: C:\Users\hs124084\Desktop\Tasks\k8s-by-helm
- **Application Code Location**: level-1/app/ (NEVER aidlc-docs/)
- **Documentation Location**: level-1/docs/ + aidlc-docs/construction/sample-application/code/

## Stories / FR Coverage
- FR-02.1: Simple Web App (Frontend + Backend API)
- FR-02.2: Python Flask backend + Nginx frontend
- FR-02.3: Minimal API (GET /health, GET /api/hello)
- FR-02.4: Docker image build + ECR push instructions (in docs)

## Dependencies
- Unit 2 (Infrastructure) に依存: なし（ローカルでビルド・テスト可能）
- Unit 3 (K8s Deployment) が本ユニットの成果物（Dockerイメージ）を使用

---

## Generation Steps

### Step 1: ディレクトリ構造のセットアップ
- [x] `level-1/app/backend/` ディレクトリ作成
- [x] `level-1/app/backend/tests/` ディレクトリ作成
- [x] `level-1/app/frontend/html/` ディレクトリ作成
- [x] `aidlc-docs/construction/sample-application/code/` ディレクトリ確認

### Step 2: Backend — `level-1/app/backend/app.py`
Flask アプリケーション本体
- [x] `create_app()` ファクトリ関数
- [x] `GET /health` → `{"status":"ok","service":"backend"}`
- [x] `GET /api/hello` → PodInfo JSON (K8s Downward API + フォールバック)
- [x] `get_pod_info()` helper (os.environ.get with defaults)
- [x] DEBUG モード有効化（FLASK_DEBUG 環境変数で制御）

### Step 3: Backend — `level-1/app/backend/requirements.txt`
- [x] `Flask==3.0.3`

### Step 4: Backend — `level-1/app/backend/Dockerfile`
- [x] `FROM python:3.11-slim`
- [x] non-root ユーザー (`appuser`)
- [x] `pip install --no-cache-dir`
- [x] `HEALTHCHECK` 定義
- [x] `EXPOSE 5000`
- [x] `CMD ["python", "app.py"]`

### Step 5: Backend — `level-1/app/backend/.dockerignore`
- [x] `__pycache__/`, `*.pyc`, `.git/`, `tests/`, `*.md`

### Step 6: Backend — `level-1/app/backend/tests/test_app.py`
Unit tests:
- [x] `test_health_returns_ok()` — /health が 200 + `{"status":"ok"}` を返すこと
- [x] `test_hello_returns_pod_info()` — /api/hello が必須フィールドを含むこと
- [x] `test_hello_uses_env_fallback()` — 環境変数未設定時に "local-dev" が返ること
- [x] `test_hello_uses_env_vars()` — 環境変数設定時にその値が返ること

### Step 7: Frontend — `level-1/app/frontend/html/index.html`
モダンダークテーマ HTML/CSS/JS:
- [x] CSS Variables によるデザイントークン（ダーク背景・シアンアクセント）
- [x] グラスモーフィズムカード
- [x] `fetchPodInfo()` with 指数バックオフ (1s→2s→4s→8s→16s→30s)
- [x] 5秒自動リフレッシュ
- [x] タブ非表示時に `visibilitychange` でリフレッシュ停止
- [x] `data-testid` 属性付与（automation friendly）
- [x] Google Fonts CDN (Inter + JetBrains Mono)

### Step 8: Frontend — `level-1/app/frontend/nginx.conf`
ローカル Docker テスト用 nginx.conf（K8s では ConfigMap が上書き）:
- [x] `worker_processes auto`
- [x] gzip 有効
- [x] `listen 80`
- [x] `location /` with `try_files`
- [x] キャッシュ制御ヘッダー

### Step 9: Frontend — `level-1/app/frontend/Dockerfile`
- [x] `FROM nginx:1.25-alpine`
- [x] `COPY html/ /usr/share/nginx/html/`
- [x] `COPY nginx.conf /etc/nginx/nginx.conf`
- [x] `EXPOSE 80`

### Step 10: Frontend — `level-1/app/frontend/.dockerignore`
- [x] `.git/`, `*.md`

### Step 11: Documentation — `level-1/docs/03-app-build.md`
ハンズオン Chapter 3: アプリのコンテナ化
- [x] 前提条件・所要時間
- [x] Backend Flask アプリの確認
- [x] Docker イメージのビルド手順（frontend + backend）
- [x] ローカルでの動作確認（docker run）
- [x] Amazon ECR へのプッシュ手順
- [x] トラブルシューティング
- [x] クリーンアップ（ローカルイメージ削除）

### Step 12: Code Summary — `aidlc-docs/construction/sample-application/code/code-summary.md`
- [x] 生成したファイル一覧
- [x] 重要な設計決定事項のサマリー
- [x] Unit 3 (Helm) への引き継ぎ情報（イメージ名・タグ形式）

---

## File Manifest

| # | File Path | Type | Status |
|---|---|---|---|
| 1 | `level-1/app/backend/app.py` | Application Code | ✅ Generated |
| 2 | `level-1/app/backend/requirements.txt` | Config | ✅ Generated |
| 3 | `level-1/app/backend/Dockerfile` | Config | ✅ Generated |
| 4 | `level-1/app/backend/.dockerignore` | Config | ✅ Generated |
| 5 | `level-1/app/backend/tests/test_app.py` | Test | ✅ Generated |
| 6 | `level-1/app/frontend/html/index.html` | Application Code | ✅ Generated |
| 7 | `level-1/app/frontend/nginx.conf` | Config | ✅ Generated |
| 8 | `level-1/app/frontend/Dockerfile` | Config | ✅ Generated |
| 9 | `level-1/app/frontend/.dockerignore` | Config | ✅ Generated |
| 10 | `level-1/docs/03-app-build.md` | Documentation | ✅ Generated |
| 11 | `aidlc-docs/construction/sample-application/code/code-summary.md` | Summary | ✅ Generated |

**Total: 11 files — ALL COMPLETE**
