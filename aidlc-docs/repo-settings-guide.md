# Public Repository Settings Guide

このドキュメントは、GitHub Web UI / API では設定する必要がある項目（リポジトリに静的なファイルとしてコミットできない設定）の手順をまとめたものです。
すべて [`gh` CLI](https://cli.github.com/) で実行できるコマンドを記載しています。

対象リポジトリ: `HiromuSato-com/k8s-by-helm`

---

## 前提

```bash
# gh CLI のインストール後、認証
gh auth login

# このリポジトリ向けにエイリアス（任意）
export REPO=HiromuSato-com/k8s-by-helm
```

---

## 1. GitHub Topics

リポジトリの発見性を高めるため、Topics タグを設定します（FR-08）。

### 推奨タグ

`kubernetes`, `helm`, `terraform`, `aws`, `eks`, `github-actions`, `hands-on`, `tutorial`, `flask`, `nginx`

### 設定コマンド

```bash
gh repo edit "$REPO" \
  --add-topic kubernetes \
  --add-topic helm \
  --add-topic terraform \
  --add-topic aws \
  --add-topic eks \
  --add-topic github-actions \
  --add-topic hands-on \
  --add-topic tutorial \
  --add-topic flask \
  --add-topic nginx
```

### 確認

```bash
gh repo view "$REPO" --json repositoryTopics
```

---

## 2. ブランチ保護ルール（`master`）

`master` ブランチに以下の保護を設定します（FR-07）。

- PR レビュー 1名以上必須
- Force push 禁止
- Branch deletion 禁止
- ステータスチェック（CI）が成功してからマージ可能

### 設定コマンド（gh CLI）

```bash
gh api \
  --method PUT \
  -H "Accept: application/vnd.github+json" \
  "/repos/$REPO/branches/master/protection" \
  -F "required_pull_request_reviews[required_approving_review_count]=1" \
  -F "required_pull_request_reviews[dismiss_stale_reviews]=true" \
  -F "required_pull_request_reviews[require_code_owner_reviews]=false" \
  -F "required_status_checks[strict]=true" \
  -F "required_status_checks[contexts][]=Review dependencies" \
  -F "enforce_admins=false" \
  -F "restrictions=" \
  -F "allow_force_pushes=false" \
  -F "allow_deletions=false" \
  -F "required_linear_history=false" \
  -F "required_conversation_resolution=true"
```

> **Note**: `restrictions=` を `null` ではなく空にする必要があります。`gh api` の `-F` では空値を渡すために `=` のみを指定します。

### 確認

```bash
gh api "/repos/$REPO/branches/master/protection" | jq
```

### 解除（必要な場合）

```bash
gh api --method DELETE "/repos/$REPO/branches/master/protection"
```

---

## 3. Private Vulnerability Reporting の有効化

`SECURITY.md` で受付窓口として参照するため、Private Vulnerability Reporting を有効にします（FR-06）。

```bash
gh api \
  --method PUT \
  -H "Accept: application/vnd.github+json" \
  "/repos/$REPO/private-vulnerability-reporting"
```

確認:

```bash
gh api "/repos/$REPO/private-vulnerability-reporting"
# → { "enabled": true }
```

---

## 4. Dependency Graph / Dependabot Alerts の有効化

パブリックリポジトリではデフォルトで有効ですが、念のため確認します。

```bash
# Dependency Graph (always enabled for public repos)
gh api "/repos/$REPO" --jq '.security_and_analysis'

# Dependabot Alerts
gh api --method PUT \
  -H "Accept: application/vnd.github+json" \
  "/repos/$REPO/vulnerability-alerts"
```

---

## 5. README バッジ

`README.md` の冒頭に以下のバッジを追加します（FR-01.3）。

```markdown
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Contributing](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](./CONTRIBUTING.md)
[![Code of Conduct](https://img.shields.io/badge/Contributor%20Covenant-2.1-4baaaa.svg)](./CODE_OF_CONDUCT.md)
```

> 本リポジトリでは README.md 更新コミットでこれらは反映済みです。手順は記録目的で残しています。

---

## 6. Community Standards チェックリスト

GitHub の `Insights → Community Standards` ですべての項目に ✅ が付くことを確認します。

| 項目 | 対応ファイル |
|---|---|
| Description | `gh repo edit "$REPO" --description "..."` |
| README | `README.md` |
| Code of conduct | `CODE_OF_CONDUCT.md` |
| Contributing | `CONTRIBUTING.md` |
| License | `LICENSE` |
| Security policy | `SECURITY.md` |
| Issue templates | `.github/ISSUE_TEMPLATE/*` |
| Pull request template | `.github/PULL_REQUEST_TEMPLATE.md` |

### Description の設定例

```bash
gh repo edit "$REPO" \
  --description "Kubernetes on Amazon EKS with Helm — progressive hands-on guide (Terraform + GitHub Actions + Flask/Nginx)" \
  --homepage "https://github.com/HiromuSato-com/k8s-by-helm"
```

---

## 7. 設定確認スクリプト

すべての設定が反映されているかを確認するスクリプト例:

```bash
echo "== Topics =="
gh repo view "$REPO" --json repositoryTopics | jq -r '.repositoryTopics[].name'

echo "== Branch protection (master) =="
gh api "/repos/$REPO/branches/master/protection" \
  --jq '{
    reviews_required: .required_pull_request_reviews.required_approving_review_count,
    force_push: .allow_force_pushes.enabled,
    deletions: .allow_deletions.enabled
  }'

echo "== Vulnerability Reporting =="
gh api "/repos/$REPO/private-vulnerability-reporting"

echo "== Community Standards =="
gh api "/repos/$REPO/community/profile" --jq '{health_percentage, files}'
```

---

## 関連ドキュメント

- [`CONTRIBUTING.md`](../CONTRIBUTING.md) — コントリビュート方法
- [`SECURITY.md`](../SECURITY.md) — セキュリティ報告手順
- [`CODE_OF_CONDUCT.md`](../CODE_OF_CONDUCT.md) — 行動規範
- [`.github/workflows/dependency-review.yml`](../.github/workflows/dependency-review.yml) — Dependency Review CI
