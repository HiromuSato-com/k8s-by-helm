# Requirements Document
# k8s-by-helm — Public Repository Settings

## Intent Analysis Summary

- **User Request**: GitHub パブリックリポジトリ `HiromuSato-com/k8s-by-helm` に対して、適切なコミュニティヘルスファイル・リポジトリ設定・GitHub 機能を追加する
- **Request Type**: Enhancement — 既存公開リポジトリの整備
- **Scope**: Multiple Files — ルートレベルおよび `.github/` 配下の複数設定ファイル
- **Complexity**: Simple — 標準的な OSS リポジトリ設定パターン
- **Language Policy**: バイリンガル（日本語 + 英語）— 既存の日本語コンテンツを維持しつつ、コミュニティ向けファイルは英語も併記

---

## Functional Requirements

### FR-01: ライセンス
- **FR-01.1**: `LICENSE` ファイルを追加する（MIT License）
- **FR-01.2**: 著作権者は `HiromuSato-com`、年は `2026` とする
- **FR-01.3**: `README.md` にライセンスバッジを追加する

### FR-02: コントリビューションガイド
- **FR-02.1**: `CONTRIBUTING.md` を追加する
- **FR-02.2**: Issue の報告方法を記載する
- **FR-02.3**: PR の送り方（Fork → branch → PR）を記載する
- **FR-02.4**: ブランチ命名規則を定義する（`feature/`, `fix/`, `docs/`）
- **FR-02.5**: コミットメッセージ規則を定義する（Conventional Commits ベース）
- **FR-02.6**: 日本語・英語の両方で記載する

### FR-03: Issue テンプレート
- **FR-03.1**: `.github/ISSUE_TEMPLATE/bug_report.md` を作成する
- **FR-03.2**: `.github/ISSUE_TEMPLATE/feature_request.md` を作成する
- **FR-03.3**: `.github/ISSUE_TEMPLATE/config.yml` でテンプレート選択を設定する
- **FR-03.4**: 日本語・英語の両方でテンプレートを提供する

### FR-04: Pull Request テンプレート
- **FR-04.1**: `.github/PULL_REQUEST_TEMPLATE.md` を作成する
- **FR-04.2**: 変更概要・関連 Issue・テスト方法・チェックリストを含む
- **FR-04.3**: 日本語・英語の両方で記載する

### FR-05: 行動規範
- **FR-05.1**: `CODE_OF_CONDUCT.md` を追加する（Contributor Covenant v2.1 ベース）
- **FR-05.2**: 連絡先として GitHub Issues を使用する（メール不使用）
- **FR-05.3**: 英語版（標準）を提供する

### FR-06: セキュリティポリシー
- **FR-06.1**: `SECURITY.md` を追加する
- **FR-06.2**: GitHub Private Vulnerability Reporting を使用した報告手順を記載する
- **FR-06.3**: サポートするバージョン（Level 1 のみ）を明記する
- **FR-06.4**: 英語版を提供する（GitHub Security Advisory の標準に準拠）

### FR-07: ブランチ保護ルール
- **FR-07.1**: `master` ブランチに保護ルールを設定する手順を生成する
- **FR-07.2**: PR レビュー必須（1名以上）を設定する
- **FR-07.3**: Force push を禁止する
- **FR-07.4**: gh CLI コマンドで設定できる手順を提供する

### FR-08: GitHub Topics
- **FR-08.1**: リポジトリに適切な Topics タグを設定する手順を生成する
- **FR-08.2**: 推奨タグ: `kubernetes`, `helm`, `terraform`, `aws`, `eks`, `github-actions`, `hands-on`, `tutorial`, `flask`, `nginx`
- **FR-08.3**: gh CLI コマンドで設定できる手順を提供する

### FR-09: Dependency Review ワークフロー
- **FR-09.1**: `.github/workflows/dependency-review.yml` を追加する
- **FR-09.2**: PR 作成時に Python 依存関係（`requirements.txt`）の脆弱性を自動チェックする
- **FR-09.3**: `actions/dependency-review-action` を使用する

---

## Non-Functional Requirements

### NFR-01: 言語
- すべての新規ファイルは日本語・英語のバイリンガルで記載する（または英語メインで日本語注釈）
- 英語のみ標準とされるファイル（CODE_OF_CONDUCT.md、SECURITY.md）は英語とする

### NFR-02: 一貫性
- 既存の `README.md` や Chapter ドキュメントのスタイル（Markdown、見出し構造）と統一する
- Conventional Commits 規則を `CONTRIBUTING.md` で定義し、既存コミットメッセージパターンと整合させる

### NFR-03: メンテナビリティ
- GitHub のコミュニティヘルスチェックリスト（Insights → Community Standards）をすべて満たすことを目標とする

---

## 生成対象ファイル一覧

| ファイル | 場所 | 種別 |
|---|---|---|
| `LICENSE` | root | ライセンス |
| `CONTRIBUTING.md` | root | コントリビューションガイド |
| `CODE_OF_CONDUCT.md` | root | 行動規範 |
| `SECURITY.md` | root | セキュリティポリシー |
| `.github/ISSUE_TEMPLATE/bug_report.md` | .github/ | Issue テンプレート |
| `.github/ISSUE_TEMPLATE/feature_request.md` | .github/ | Issue テンプレート |
| `.github/ISSUE_TEMPLATE/config.yml` | .github/ | テンプレート設定 |
| `.github/PULL_REQUEST_TEMPLATE.md` | .github/ | PR テンプレート |
| `.github/workflows/dependency-review.yml` | .github/ | CI/CD ワークフロー |
| `aidlc-docs/repo-settings-guide.md` | aidlc-docs/ | 手順書（Topics・ブランチ保護） |

**Total: 10 ファイル + README バッジ更新**
