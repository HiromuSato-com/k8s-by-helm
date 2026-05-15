# NFR Requirements Plan — Unit 1: Sample Application

## Plan Checklist

- [x] Q&A: NFR判断事項を確認
- [x] nfr-requirements.md: 非機能要件の定義
- [x] tech-stack-decisions.md: 技術スタック決定事項の記録

---

## NFR Questions

以下の質問に回答してください。各 `[Answer]:` タグの後に選択肢の英字を記入してください。

---

### Question 1
初期デプロイ時のレプリカ数（Pod数）はどうしますか？
スケーリングのデモを行うにはレプリカ数が2以上必要ですが、コストも増加します。
(How many replicas for initial deployment?)

A) **各1レプリカ** — frontend: 1, backend: 1（最小コスト。スケーリングは手動で後から実施）
   1 replica each — minimum cost, scale manually during the hands-on

B) **各2レプリカ** — frontend: 2, backend: 2（デプロイ直後からPod名ローテーションをデモ可能）
   2 replicas each — immediately demonstrate pod rotation on page load

C) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 2
KubernetesのCPU/メモリリソース制限の方針はどうしますか？
(What is the resource limits policy for Kubernetes?)

A) **コスト最小** — 最小限のrequests/limits（t3.small ノードに収まる最小設定）
   Cost-minimal — smallest requests/limits that fit on t3.small nodes

B) **学習最適** — やや余裕のある設定（スロットリングなく動作。限界値の理解も容易）
   Learning-optimal — slightly generous settings (no throttling, easy to understand limits)

C) Other (please describe after [Answer]: tag below)

[Answer]: B

---

### Question 3
Flaskアプリのログレベルはどうしますか？
(What log level should Flask use?)

A) **INFO** — 標準的なログ（リクエストログのみ）
   INFO — standard logging (request logs only)

B) **DEBUG** — 詳細ログ（ハンズオン中のトラブルシューティングに便利）
   DEBUG — verbose logging (helpful for troubleshooting during the hands-on)

C) Other (please describe after [Answer]: tag below)

[Answer]: B

---

回答が完了したら「完了」とお知らせください。
