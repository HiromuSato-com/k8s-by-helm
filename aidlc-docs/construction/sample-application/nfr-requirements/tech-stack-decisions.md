# Tech Stack Decisions — Unit 1: Sample Application

## Backend: Python Flask

| Component | Decision | Version | Rationale |
|---|---|---|---|
| Language | Python | 3.11 | 安定版、セキュリティサポート期間が長い、初心者フレンドリー |
| Framework | Flask | 3.x (latest) | 最小限の構成、読みやすいコード、K8sハンズオンの本質に集中できる |
| WSGI Server | Flask built-in (Werkzeug) | — | Level 1 用途では十分。本番用途では Gunicorn 推奨（Level 2+ ガイドに記載） |
| App Structure | シングルファイル (`app.py`) | — | 2エンドポイントのみ。Blueprints は過剰。初心者が全体を一目で把握できる |
| Base Image | `python:3.11-slim` | — | 軽量（約45MB）、Debian ベース、セキュリティパッチ適用済み |
| External Libraries | Flask のみ | — | 余分な依存関係を排除。`requirements.txt` は最小限 |
| Config Management | 環境変数 (`os.environ.get`) | — | 12-Factor App 準拠、K8s の Downward API と相性が良い |

**requirements.txt:**
```
Flask==3.0.3
```

---

## Frontend: Nginx

| Component | Decision | Version | Rationale |
|---|---|---|---|
| Web Server | Nginx | 1.25-alpine | 軽量（約8MB）、静的ファイル配信に最適、広く使われている |
| Base Image | `nginx:1.25-alpine` | — | Alpine ベースで最小フットプリント |
| JavaScript | Vanilla JS (ES2020+) | — | フレームワーク不要。`fetch` API と `setInterval` のみ。初心者に理解しやすい |
| CSS | Pure CSS (CSS Variables) | — | フレームワーク不要。モダンな CSS カスタムプロパティでデザイントークン管理 |
| Build Process | なし | — | HTML/CSS/JS を直接 Nginx に配置。ビルドステップなし = シンプル |
| Font | Inter (sans-serif) + JetBrains Mono | Google Fonts CDN | モダンなタイポグラフィ。CDN 利用でビルドプロセス不要 |

---

## Container / Docker

| Component | Decision | Rationale |
|---|---|---|
| Backend Dockerfile | マルチステージ **不使用** | Level 1 はシンプルさ優先。1ステージで十分 |
| Frontend Dockerfile | マルチステージ **不使用** | ビルドプロセスなし。COPY するだけ |
| Non-root user (backend) | `useradd appuser` + `USER appuser` | セキュリティベストプラクティス |
| Non-root user (frontend) | Nginx 設定で対応 | `listen 8080` (非特権ポート) + `USER nginx` |
| HEALTHCHECK | Backend のみ | `curl -f http://localhost:5000/health` |
| .dockerignore | あり | `__pycache__`, `*.pyc`, `.git` などを除外 |

---

## Kubernetes Configuration

| Component | Decision | Rationale |
|---|---|---|
| Namespace | `handson` | デフォルト namespace を汚染しない。ベストプラクティス |
| Service Type | `ClusterIP` | Ingress 経由でのみ外部公開。直接 LoadBalancer は使わない |
| Ingress Class | `alb` (AWS Load Balancer Controller) | EKS 標準推奨構成 |
| ConfigMap | Nginx 設定用 | `nginx.conf` を Helm chart の ConfigMap として管理 |
| Secrets | 不使用 (Level 1) | 機密情報なし。Downward API のみ使用 |

---

## Dependency Summary

### Backend
```
python:3.11-slim
└── Flask==3.0.3
    └── Werkzeug (Flask 依存)
    └── click (Flask 依存)
    └── Jinja2 (Flask 依存)
```

### Frontend
```
nginx:1.25-alpine
└── static HTML/CSS/JS (外部依存なし)
    └── Google Fonts CDN (Inter, JetBrains Mono) ← オンライン接続必要
```

---

## Rejected Alternatives

| Alternative | Reason for Rejection |
|---|---|
| FastAPI (backend) | 非同期・型ヒントが初心者に複雑。Flask のほうが K8s 学習に集中できる |
| Gunicorn (WSGI) | Level 1 では Flask 組み込みサーバーで十分。Level 2+ ガイドで紹介予定 |
| React/Vue (frontend) | ビルドプロセスが必要になり複雑化。Vanilla JS で十分な機能を実現可能 |
| Alpine ベース Python | Python slim で十分軽量。Alpine は pip の互換性問題が起きやすい |
| NodePort Service | ALB Ingress を使う構成では ClusterIP が適切 |
