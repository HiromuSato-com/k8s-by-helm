# Code Generation Plan — Unit: Repository Settings

## Unit Context
- **Unit**: repository-settings
- **Workspace Root**: C:\Users\hs124084\Desktop\Tasks\k8s-by-helm
- **GitHub Repository**: https://github.com/HiromuSato-com/k8s-by-helm
- **Language Policy**: バイリンガル（日本語 + 英語）、標準化ファイルは英語
- **All stages skipped**: Functional Design, NFR Requirements, NFR Design, Infrastructure Design

## Requirements Coverage
- FR-01: MIT License
- FR-02: CONTRIBUTING.md（バイリンガル）
- FR-03: Issue テンプレート × 2（バイリンガル）
- FR-04: PR テンプレート（バイリンガル）
- FR-05: CODE_OF_CONDUCT.md（英語 / Contributor Covenant v2.1）
- FR-06: SECURITY.md（英語 / GitHub Private Vulnerability Reporting）
- FR-07: ブランチ保護設定手順
- FR-08: GitHub Topics 設定手順
- FR-09: Dependency Review ワークフロー

---

## Generation Steps

### Step 1: ディレクトリ確認
- [x] `.github/ISSUE_TEMPLATE/` 確認
- [x] `aidlc-docs/construction/repository-settings/code/` 確認

### Step 2: `LICENSE`
- [x] MIT License テキスト（2026, HiromuSato-com）

### Step 3: `CONTRIBUTING.md`
- [x] 日本語・英語バイリンガル
- [x] Issue 報告方法
- [x] Fork → branch → PR フロー
- [x] ブランチ命名規則（feature/, fix/, docs/）
- [x] Conventional Commits メッセージ規則

### Step 4: `CODE_OF_CONDUCT.md`
- [x] Contributor Covenant v2.1（英語）
- [x] 連絡先: GitHub Issues

### Step 5: `SECURITY.md`
- [x] サポートバージョン表（Level 1 のみ）
- [x] GitHub Private Vulnerability Reporting 手順
- [x] 英語

### Step 6: `.github/ISSUE_TEMPLATE/bug_report.md`
- [x] バイリンガル（日本語・英語）
- [x] 再現手順・期待動作・実際の動作・環境情報

### Step 7: `.github/ISSUE_TEMPLATE/feature_request.md`
- [x] バイリンガル（日本語・英語）
- [x] 機能の説明・ユースケース・代替案

### Step 8: `.github/ISSUE_TEMPLATE/config.yml`
- [x] テンプレート選択設定（blank issues 無効化）

### Step 9: `.github/PULL_REQUEST_TEMPLATE.md`
- [x] バイリンガル（日本語・英語）
- [x] 変更概要・関連 Issue・テスト方法・チェックリスト

### Step 10: `.github/workflows/dependency-review.yml`
- [x] `pull_request` トリガー
- [x] `actions/dependency-review-action@v4`
- [x] `requirements.txt` 対象（`**/requirements.txt` グロブ）

### Step 11: `aidlc-docs/repo-settings-guide.md`
- [x] GitHub Topics 設定（gh CLI コマンド）
- [x] ブランチ保護設定（gh CLI コマンド）
- [x] README.md バッジ追加手順

### Step 12: `README.md` 更新
- [x] MIT ライセンスバッジ追加
- [x] Contributing バッジ追加

### Step 13: `aidlc-docs/construction/repository-settings/code/code-summary.md`
- [x] 生成ファイル一覧
- [x] GitHub Community Standards チェックリスト

---

## File Manifest

| # | File Path | Type |
|---|---|---|
| 1 | `LICENSE` | License |
| 2 | `CONTRIBUTING.md` | Community Health |
| 3 | `CODE_OF_CONDUCT.md` | Community Health |
| 4 | `SECURITY.md` | Community Health |
| 5 | `.github/ISSUE_TEMPLATE/bug_report.md` | GitHub Template |
| 6 | `.github/ISSUE_TEMPLATE/feature_request.md` | GitHub Template |
| 7 | `.github/ISSUE_TEMPLATE/config.yml` | GitHub Config |
| 8 | `.github/PULL_REQUEST_TEMPLATE.md` | GitHub Template |
| 9 | `.github/workflows/dependency-review.yml` | CI/CD |
| 10 | `aidlc-docs/repo-settings-guide.md` | Guide |
| 11 | `README.md` (update) | Update |
| 12 | `aidlc-docs/construction/repository-settings/code/code-summary.md` | Summary |

**Total: 11 新規ファイル + 1 更新**
