# Contributing Guide / コントリビューションガイド

Thank you for your interest in contributing to **k8s-by-helm**!  
**k8s-by-helm** へのコントリビューションに興味を持っていただきありがとうございます！

---

## Table of Contents / 目次

- [Code of Conduct](#code-of-conduct)
- [How to Report Issues / Issue の報告](#how-to-report-issues)
- [How to Submit a Pull Request / PR の送り方](#how-to-submit-a-pull-request)
- [Branch Naming / ブランチ命名規則](#branch-naming)
- [Commit Message Convention / コミットメッセージ規則](#commit-message-convention)

---

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md).  
By participating, you agree to uphold this code.

このプロジェクトは [Contributor Covenant 行動規範](CODE_OF_CONDUCT.md) に従います。

---

## How to Report Issues

**Issues の報告 / バグ報告・機能要望**

1. Search [existing issues](https://github.com/HiromuSato-com/k8s-by-helm/issues) first to avoid duplicates.  
   まず[既存の Issue](https://github.com/HiromuSato-com/k8s-by-helm/issues) を検索して重複を避けてください。
2. If not found, open a new Issue using the appropriate template:  
   見つからない場合は、適切なテンプレートで新しい Issue を作成してください:
   - **Bug Report** — Something isn't working / 動作しない問題
   - **Feature Request** — New idea or enhancement / 新機能・改善の提案

---

## How to Submit a Pull Request

**PR の送り方**

1. **Fork** this repository / このリポジトリを Fork する
2. **Clone** your fork / Fork したリポジトリを clone する
   ```bash
   git clone https://github.com/<your-username>/k8s-by-helm.git
   cd k8s-by-helm
   ```
3. **Create a branch** / ブランチを作成する（[命名規則](#branch-naming)を参照）
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. **Make changes** / 変更を加える
5. **Commit** your changes / 変更をコミットする（[コミット規則](#commit-message-convention)を参照）
6. **Push** to your fork / Fork にプッシュする
   ```bash
   git push origin feature/your-feature-name
   ```
7. **Open a Pull Request** against `master` / `master` ブランチへ PR を作成する

---

## Branch Naming

**ブランチ命名規則**

| Prefix | 用途 | 例 |
|---|---|---|
| `feature/` | 新機能・コンテンツ追加 | `feature/level-2-hpa` |
| `fix/` | バグ修正・誤記修正 | `fix/typo-in-chapter-3` |
| `docs/` | ドキュメントのみの変更 | `docs/update-prerequisites` |
| `chore/` | ビルド・設定・依存関係 | `chore/update-helm-version` |

---

## Commit Message Convention

**コミットメッセージ規則** ([Conventional Commits](https://www.conventionalcommits.org/) ベース)

```
<type>(<scope>): <subject>

[optional body]
```

**Types:**

| Type | 用途 |
|---|---|
| `feat` | 新機能・新コンテンツ |
| `fix` | バグ修正・誤記修正 |
| `docs` | ドキュメントのみ |
| `chore` | ビルド・CI・設定変更 |
| `refactor` | リファクタリング |

**Examples / 例:**

```bash
feat(level-1): add chapter 4 helm deployment guide
fix(terraform): correct eks module variable name
docs(readme): add license badge
chore(ci): update dependency-review action version
```

---

## Questions?

Feel free to open a [Discussion](https://github.com/HiromuSato-com/k8s-by-helm/discussions) or an Issue!  
質問は [Discussion](https://github.com/HiromuSato-com/k8s-by-helm/discussions) または Issue でお気軽にどうぞ！
