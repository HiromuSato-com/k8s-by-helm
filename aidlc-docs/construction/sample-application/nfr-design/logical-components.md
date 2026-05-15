# Logical Components — Unit 1: Sample Application

## Kubernetes Resource Map

```
Namespace: handson
  |
  +-- ConfigMap: frontend-nginx-config
  |     └── nginx.conf (Nginx設定)
  |
  +-- Deployment: frontend
  |     └── Pod x2
  |           └── Container: nginx (nginx:1.25-alpine)
  |                 └── VolumeMount: nginx.conf from ConfigMap
  |
  +-- Service: frontend (ClusterIP :80)
  |     └── selector: app=frontend
  |
  +-- Deployment: backend
  |     └── Pod x2
  |           └── Container: flask (python:3.11-slim)
  |                 +-- env: POD_NAME, POD_NAMESPACE, NODE_NAME (Downward API)
  |                 +-- VolumeMount: /tmp (emptyDir)
  |                 └── Liveness/Readiness probes → GET /health
  |
  +-- Service: backend (ClusterIP :5000)
  |     └── selector: app=backend
  |
  +-- Ingress: myapp-ingress
        +-- path: /     → Service: frontend :80
        +-- path: /api  → Service: backend :5000
        └── annotations: alb.ingress.kubernetes.io/* (AWS LB Controller)
```

---

## Component 1: ConfigMap `frontend-nginx-config`

**Purpose**: Nginx の設定をK8sリソースとして外部化（イメージ再ビルド不要で設定変更可能）

**Helm Template**: `helm/frontend/templates/configmap.yaml`

**Contents**:
```nginx
# nginx.conf (K8s ConfigMap として管理)
worker_processes auto;
events { worker_connections 1024; }

http {
  include /etc/nginx/mime.types;
  default_type application/octet-stream;
  
  gzip on;
  gzip_types text/plain text/css application/javascript;
  
  server {
    listen 80;
    root /usr/share/nginx/html;
    index index.html;
    
    location / {
      try_files $uri $uri/ /index.html;
      add_header Cache-Control "no-cache, must-revalidate";
    }
  }
}
```

**Mount Path in Pod**: `/etc/nginx/nginx.conf`

---

## Component 2: Deployment `frontend`

**Purpose**: Nginx 静的HTMLフロントエンドのデプロイ管理

**Key Spec:**
```yaml
replicas: 2
selector: { app: frontend }
template:
  spec:
    securityContext:
      runAsNonRoot: true
      runAsUser: 101        # nginx ユーザー
    containers:
      - name: nginx
        image: <ECR_URL>/k8s-handson/frontend:<TAG>
        ports: [{ containerPort: 80 }]
        resources:
          requests: { cpu: "50m", memory: "64Mi" }
          limits:   { cpu: "200m", memory: "128Mi" }
        volumeMounts:
          - name: nginx-config
            mountPath: /etc/nginx/nginx.conf
            subPath: nginx.conf
    volumes:
      - name: nginx-config
        configMap:
          name: frontend-nginx-config
```

---

## Component 3: Deployment `backend`

**Purpose**: Python Flask API バックエンドのデプロイ管理

**Key Spec:**
```yaml
replicas: 2
selector: { app: backend }
template:
  spec:
    securityContext:
      runAsNonRoot: true
      runAsUser: 1000
    containers:
      - name: flask
        image: <ECR_URL>/k8s-handson/backend:<TAG>
        ports: [{ containerPort: 5000 }]
        env:
          - name: POD_NAME
            valueFrom: { fieldRef: { fieldPath: metadata.name } }
          - name: POD_NAMESPACE
            valueFrom: { fieldRef: { fieldPath: metadata.namespace } }
          - name: NODE_NAME
            valueFrom: { fieldRef: { fieldPath: spec.nodeName } }
          - name: FLASK_DEBUG
            value: "1"
        resources:
          requests: { cpu: "100m", memory: "128Mi" }
          limits:   { cpu: "500m", memory: "256Mi" }
        livenessProbe:
          httpGet: { path: /health, port: 5000 }
          initialDelaySeconds: 10
          periodSeconds: 30
        readinessProbe:
          httpGet: { path: /health, port: 5000 }
          initialDelaySeconds: 5
          periodSeconds: 10
        securityContext:
          allowPrivilegeEscalation: false
          readOnlyRootFilesystem: true
        volumeMounts:
          - name: tmp
            mountPath: /tmp
    volumes:
      - name: tmp
        emptyDir: {}
```

---

## Component 4: Service `frontend` (ClusterIP)

```yaml
spec:
  type: ClusterIP
  selector: { app: frontend }
  ports:
    - port: 80
      targetPort: 80
      protocol: TCP
```

---

## Component 5: Service `backend` (ClusterIP)

```yaml
spec:
  type: ClusterIP
  selector: { app: backend }
  ports:
    - port: 5000
      targetPort: 5000
      protocol: TCP
```

---

## Component 6: Ingress `myapp-ingress`

**Purpose**: AWS ALBによるパスベースルーティング（Unit 3のHelm chartで定義）

```yaml
annotations:
  kubernetes.io/ingress.class: alb
  alb.ingress.kubernetes.io/scheme: internet-facing
  alb.ingress.kubernetes.io/target-type: ip
  alb.ingress.kubernetes.io/listen-ports: '[{"HTTP":80}]'
  alb.ingress.kubernetes.io/healthcheck-path: /health

spec:
  rules:
    - http:
        paths:
          - path: /api
            pathType: Prefix
            backend:
              service: { name: backend, port: { number: 5000 } }
          - path: /
            pathType: Prefix
            backend:
              service: { name: frontend, port: { number: 80 } }
```

**Note**: `/api` を `/` より先に定義（パスマッチングの優先順位）

---

## Component Summary

| Component | Kind | Namespace | Helm Chart |
|---|---|---|---|
| frontend-nginx-config | ConfigMap | handson | helm/frontend |
| frontend | Deployment | handson | helm/frontend |
| frontend | Service (ClusterIP) | handson | helm/frontend |
| backend | Deployment | handson | helm/backend |
| backend | Service (ClusterIP) | handson | helm/backend |
| myapp-ingress | Ingress | handson | helm/frontend |
| handson | Namespace | — | helm/frontend (or pre-create) |
