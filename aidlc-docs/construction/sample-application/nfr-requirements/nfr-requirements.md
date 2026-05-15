# NFR Requirements — Unit 1: Sample Application

## Performance Requirements

| Requirement | Target | Rationale |
|---|---|---|
| API response time (p99) | < 200ms | In-memory レスポンス。外部I/O なし |
| Page initial load | < 2 seconds | 静的HTML + 初回 API fetch |
| Auto-refresh interval | 5 seconds | Pod名ローテーションのデモに最適な間隔 |
| Frontend fetch timeout | 5 seconds | ネットワーク遅延を考慮しつつUXを維持 |

---

## Scalability Requirements

| Requirement | Value | Rationale |
|---|---|---|
| **初期レプリカ数 (backend)** | **2** | デプロイ直後からPod名ローテーションをデモ可能 |
| **初期レプリカ数 (frontend)** | **2** | バランスのとれた冗長性 |
| HPA (オートスケーリング) | Level 2+ 拡張 | 本ハンズオン (Level 1) のスコープ外 |
| 最大レプリカ数 (手動) | 5 | ハンズオン中に `kubectl scale` で実演可能 |

---

## Resource Requirements (Kubernetes)

### Backend (Python Flask)

| Resource | Request | Limit | Rationale |
|---|---|---|---|
| CPU | `100m` | `500m` | DEBUGモード + Flask overhead を考慮 |
| Memory | `128Mi` | `256Mi` | Python プロセス + Flask を余裕をもって確保 |

### Frontend (Nginx)

| Resource | Request | Limit | Rationale |
|---|---|---|---|
| CPU | `50m` | `200m` | 静的ファイル配信は軽量 |
| Memory | `64Mi` | `128Mi` | Nginx worker プロセスに十分な余裕 |

**Total per Node (2 replicas each):**
- CPU requests: (100m × 2) + (50m × 2) = **300m**
- Memory requests: (128Mi × 2) + (64Mi × 2) = **384Mi**
- t3.small (2 vCPU, 2GB RAM) で十分収容可能 ✅

---

## Availability Requirements

| Requirement | Configuration | Value |
|---|---|---|
| 最小稼働Pod数 | `replicaCount` | 2 |
| Liveness Probe | GET /health | initialDelaySeconds: 10, periodSeconds: 30, failureThreshold: 3 |
| Readiness Probe | GET /health | initialDelaySeconds: 5, periodSeconds: 10, failureThreshold: 3 |
| Rolling Update Strategy | `maxUnavailable` | 1 (一度に1 Pod だけ停止) |
| Rolling Update Strategy | `maxSurge` | 1 (一度に1 Pod だけ追加) |

---

## Security Requirements

| Requirement | Implementation |
|---|---|
| Non-root user | `securityContext.runAsNonRoot: true` + `runAsUser: 1000` |
| Privilege escalation禁止 | `allowPrivilegeEscalation: false` |
| Read-only root filesystem | Backend: `readOnlyRootFilesystem: true` (tmpディレクトリを別途マウント) |
| リソース制限 (DoS防止) | CPU/Memory limits 設定済み (上記参照) |
| イメージスキャン | ECR scan-on-push: true (Terraform ecr moduleで設定) |
| Secret管理 | Level 1 では K8s Secret 不使用 (環境変数はDownward APIのみ) |

---

## Reliability Requirements

| Requirement | Implementation |
|---|---|
| ヘルスチェック | Liveness + Readiness probe (上記参照) |
| グレースフルシャットダウン | `terminationGracePeriodSeconds: 30` |
| Flask デバッグモード | **DEBUG = True** (ハンズオン中のトラブルシューティング用) |
| ログ出力 | stdout/stderr (K8s がログ収集) |
| 再起動ポリシー | `restartPolicy: Always` (K8s デフォルト) |

---

## Maintainability Requirements

| Requirement | Implementation |
|---|---|
| ログレベル | **DEBUG** (詳細ログでトラブルシューティングを容易に) |
| イメージタグ | Git SHA タグ (CI/CD で自動付与) |
| K8s リソースラベル | `app`, `version`, `component` ラベルを全リソースに付与 |
| Helm chart バージョン | `Chart.yaml` の `version` と `appVersion` を明記 |
| コメント | Dockerfile・Helm values に学習用コメントを記載 |
