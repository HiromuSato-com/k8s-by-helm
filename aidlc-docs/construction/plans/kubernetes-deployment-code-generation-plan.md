# Code Generation Plan — Unit 3: Kubernetes Deployment

## Unit Context
- **Unit**: kubernetes-deployment
- **Workspace Root**: C:\Users\hs124084\Desktop\Tasks\k8s-by-helm
- **Application Code Location**: level-1/helm/ + .github/workflows/ (NEVER aidlc-docs/)
- **Documentation**: Unit 4 (documentation unit) が担当
- **NFR Design**: SKIPPED / **Infrastructure Design**: SKIPPED

## Stories / FR Coverage
- FR-04.1: Helm基本概念説明（docs は Unit 4）
- FR-04.2: 既存Helmチャートの使用（AWS LB Controller）
- FR-04.3: values.yaml によるカスタマイズ
- FR-04.4: frontend + backend の Helm チャート
- FR-05.1: Service（ClusterIP）の設定
- FR-05.2: Ingress（AWS LB Controller）の設定
- FR-05.3: フロントエンド → バックエンド内部通信
- FR-06.2: Kubernetes RBAC 基本（ServiceAccount）
- FR-07.1: GitHub Actions CI/CD
- FR-07.2: ビルド → ECRプッシュ → Helmデプロイ
- FR-07.3: OIDC による EKS 認証

## Key Decisions (from NFR Requirements)
- Replicas: frontend=1, backend=1
- Backend resources: cpu=100m/300m, mem=128Mi/256Mi
- Frontend resources: cpu=50m/200m, mem=64Mi/128Mi
- Health check: HTTP /health, initialDelay=10s(backend)/5s(frontend)
- RBAC: ServiceAccount のみ (automountToken: false)
- Ingress: パスベース / → frontend, /api/ → backend
- Rolling update: maxSurge=1, maxUnavailable=0
- Helm version: chart=0.1.0, appVersion=latest
- GitHub OIDC: プレースホルダー

---

## Generation Steps

### Step 1: ディレクトリ構造セットアップ
- [x] `level-1/helm/backend/templates/` 確認
- [x] `level-1/helm/frontend/templates/` 確認
- [x] `.github/workflows/` 確認
- [x] `aidlc-docs/construction/kubernetes-deployment/code/` 確認

### Step 2: Backend Chart — `level-1/helm/backend/Chart.yaml`
- [x] apiVersion: v2, name: backend, version: 0.1.0, appVersion: "latest"
- [x] description, type: application

### Step 3: Backend Chart — `level-1/helm/backend/values.yaml`
- [x] image (repository, tag, pullPolicy)
- [x] replicaCount: 1
- [x] resources (requests/limits)
- [x] service (type: ClusterIP, port: 5000)
- [x] serviceAccount (name: backend, automountToken: false)
- [x] livenessProbe / readinessProbe
- [x] env (K8s Downward API: POD_NAME, POD_NAMESPACE, POD_IP, NODE_NAME)
- [x] rollingUpdate (maxSurge: 1, maxUnavailable: 0)

### Step 4: Backend Chart — `level-1/helm/backend/templates/_helpers.tpl`
- [x] `backend.fullname`, `backend.labels`, `backend.selectorLabels`, `backend.serviceAccountName`

### Step 5: Backend Chart — `level-1/helm/backend/templates/serviceaccount.yaml`
- [x] ServiceAccount with automountServiceAccountToken: false

### Step 6: Backend Chart — `level-1/helm/backend/templates/deployment.yaml`
- [x] Deployment with Downward API env vars, probes, resources, rolling update strategy

### Step 7: Backend Chart — `level-1/helm/backend/templates/service.yaml`
- [x] Service ClusterIP, port 5000

### Step 8: Frontend Chart — `level-1/helm/frontend/Chart.yaml`
- [x] apiVersion: v2, name: frontend, version: 0.1.0, appVersion: "latest"

### Step 9: Frontend Chart — `level-1/helm/frontend/values.yaml`
- [x] image (repository, tag, pullPolicy)
- [x] replicaCount: 1
- [x] resources (requests/limits)
- [x] service (type: ClusterIP, port: 80)
- [x] serviceAccount (name: frontend, automountToken: false)
- [x] livenessProbe / readinessProbe
- [x] ingress (enabled, annotations, host, paths)
- [x] backendServiceName / backendServicePort (nginx proxy設定用)
- [x] rollingUpdate

### Step 9: Frontend Chart — `level-1/helm/frontend/templates/_helpers.tpl`
- [x] `frontend.fullname`, labels, selectorLabels, serviceAccountName

### Step 10: Frontend Chart — `level-1/helm/frontend/templates/serviceaccount.yaml`
- [x] ServiceAccount with automountServiceAccountToken: false

### Step 11: Frontend Chart — `level-1/helm/frontend/templates/configmap.yaml`
- [x] nginx.conf ConfigMap (gzip, proxy_pass /api/ → backend service)

### Step 12: Frontend Chart — `level-1/helm/frontend/templates/deployment.yaml`
- [x] Deployment with ConfigMap volume mount, probes, resources, rolling update

### Step 13: Frontend Chart — `level-1/helm/frontend/templates/service.yaml`
- [x] Service ClusterIP, port 80

### Step 14: Frontend Chart — `level-1/helm/frontend/templates/ingress.yaml`
- [x] Ingress with ALB annotations (internet-facing, ip target-type)
- [x] paths: / → frontend, /api/ → backend

### Step 15: CI/CD — `.github/workflows/build-push.yml`
- [x] Trigger: push to main
- [x] OIDC AWS 認証 (aws-actions/configure-aws-credentials)
- [x] Docker build → ECR push (backend + frontend)
- [x] Image tag: github.sha (7文字)

### Step 16: CI/CD — `.github/workflows/deploy.yml`
- [x] Trigger: build-push.yml 完了後 (workflow_run)
- [x] OIDC AWS 認証 → kubeconfig 更新
- [x] helm upgrade --install (backend + frontend)
- [x] --set image.tag で Git SHA を指定

### Step 17: Code Summary — `aidlc-docs/construction/kubernetes-deployment/code/code-summary.md`
- [x] 生成ファイル一覧
- [x] Helm チャート設計サマリー
- [x] GitHub Actions 設定手順 (プレースホルダー置き換え箇所)
- [x] Unit 4 (Documentation) への引き継ぎ情報

---

## File Manifest

| # | File Path | Type |
|---|---|---|
| 1 | `level-1/helm/backend/Chart.yaml` | Config |
| 2 | `level-1/helm/backend/values.yaml` | Config |
| 3 | `level-1/helm/backend/templates/_helpers.tpl` | Template |
| 4 | `level-1/helm/backend/templates/serviceaccount.yaml` | K8s Manifest |
| 5 | `level-1/helm/backend/templates/deployment.yaml` | K8s Manifest |
| 6 | `level-1/helm/backend/templates/service.yaml` | K8s Manifest |
| 7 | `level-1/helm/frontend/Chart.yaml` | Config |
| 8 | `level-1/helm/frontend/values.yaml` | Config |
| 9 | `level-1/helm/frontend/templates/_helpers.tpl` | Template |
| 10 | `level-1/helm/frontend/templates/serviceaccount.yaml` | K8s Manifest |
| 11 | `level-1/helm/frontend/templates/configmap.yaml` | K8s Manifest |
| 12 | `level-1/helm/frontend/templates/deployment.yaml` | K8s Manifest |
| 13 | `level-1/helm/frontend/templates/service.yaml` | K8s Manifest |
| 14 | `level-1/helm/frontend/templates/ingress.yaml` | K8s Manifest |
| 15 | `.github/workflows/build-push.yml` | CI/CD |
| 16 | `.github/workflows/deploy.yml` | CI/CD |
| 17 | `aidlc-docs/construction/kubernetes-deployment/code/code-summary.md` | Summary |

**Total: 17 files**
