# Code Summary — Unit 1: Sample Application

## Generated Files

| # | Path | Type | Description |
|---|---|---|---|
| 1 | `level-1/app/backend/app.py` | Application Code | Flask app with `/health` and `/api/hello` endpoints |
| 2 | `level-1/app/backend/requirements.txt` | Config | Flask==3.0.3 |
| 3 | `level-1/app/backend/Dockerfile` | Config | python:3.11-slim, non-root user, HEALTHCHECK |
| 4 | `level-1/app/backend/.dockerignore` | Config | Excludes tests, __pycache__, .git |
| 5 | `level-1/app/backend/tests/test_app.py` | Test | 4 unit tests (health, pod info, env fallback, env vars) |
| 6 | `level-1/app/frontend/html/index.html` | Application Code | Dark-theme dashboard, exponential backoff, data-testid |
| 7 | `level-1/app/frontend/nginx.conf` | Config | gzip, cache headers, try_files |
| 8 | `level-1/app/frontend/Dockerfile` | Config | nginx:1.25-alpine |
| 9 | `level-1/app/frontend/.dockerignore` | Config | Excludes .git, *.md |
| 10 | `level-1/docs/03-app-build.md` | Documentation | Hands-on chapter: containerize + push to ECR |
| 11 | `aidlc-docs/construction/sample-application/code/code-summary.md` | Summary | This file |

**Total: 11 files**

## Key Design Decisions

### Backend
- `create_app()` factory pattern enables pytest test isolation without port binding
- `get_pod_info()` helper uses `os.environ.get()` with sensible local-dev fallbacks — K8s Downward API injects real values at runtime
- `FLASK_DEBUG` env var controls debug mode (false by default, safe for production image)
- Non-root user (`appuser`) satisfies Security Baseline requirement
- `HEALTHCHECK` uses stdlib only (no curl dependency)

### Frontend
- `fetch("/api/hello")` uses a relative path — Nginx in K8s will proxy `/api/` to the backend Service
- Exponential backoff: 1s → 2s → 4s → 8s → 16s → 30s (caps at 30s)
- `visibilitychange` event stops polling when tab is hidden, resumes on focus
- `data-testid` attributes on all interactive/data elements for Selenium/Playwright automation
- Google Fonts loaded via CDN; acceptable for hands-on (not air-gapped)

### Docker Images
- Backend: `python:3.11-slim` keeps image small (~170MB)
- Frontend: `nginx:1.25-alpine` (~45MB)
- Image tag convention: `git rev-parse --short HEAD` (7-char commit hash); fallback `v1.0.0` for clean checkouts

## Unit 3 (Helm) Handover

| Item | Value |
|---|---|
| Backend ECR repo | `k8s-hands-on/backend` |
| Frontend ECR repo | `k8s-hands-on/frontend` |
| Backend port | `5000` |
| Frontend port | `80` |
| Backend health path | `/health` |
| API path prefix (proxied) | `/api/` |
| Downward API env vars needed | `POD_NAME`, `POD_NAMESPACE`, `POD_IP`, `NODE_NAME` |
