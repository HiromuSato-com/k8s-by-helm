# Kubernetes on EKS with Helm — Hands-on Guide

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Contributing](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](./CONTRIBUTING.md)
[![Code of Conduct](https://img.shields.io/badge/Contributor%20Covenant-2.1-4baaaa.svg)](./CODE_OF_CONDUCT.md)

Amazon EKS と Helm を使って Kubernetes アプリケーションを運用するハンズオンガイドです。  
AWS のマネージドサービスを活用し、CI/CD パイプラインを含む本番相当の構成を段階的に学びます。

---

## レベル構成

| Level | 内容 | 難易度 |
|---|---|---|
| **Level 1** | EKS + Helm + GitHub Actions CI/CD の基礎 | 入門〜中級 |
| Level 2 | (Coming Soon) Observability / HPA / コスト最適化 | 中級 |
| Level 3 | (Coming Soon) マルチクラスター / GitOps / Service Mesh | 上級 |

このリポジトリは **Level 1** から始めることを推奨します。

---

## アーキテクチャ概要 (Level 1)

```
Internet
    │
    ▼
[ALB (AWS Load Balancer Controller)]
    │
    ├─── /api/ ──▶ [Backend Service] ──▶ [Flask Pod]
    │                (ClusterIP:5000)
    │
    └─── /     ──▶ [Frontend Service] ──▶ [Nginx Pod]
                    (ClusterIP:80)

Infrastructure: Terraform (EKS 1.35, VPC, ECR, IAM/IRSA)
Deployment:     Helm Charts (backend + frontend)
CI/CD:          GitHub Actions (OIDC → ECR push → EKS deploy)
```

---

## 前提条件

- AWS アカウント（AdministratorAccess 推奨）
- 以下のツールがインストール済み:
  - AWS CLI v2
  - Terraform >= 1.9.0
  - Docker Desktop
  - kubectl
  - Helm >= 3.14
  - Git

詳細は [level-1/docs/00-prerequisites.md](level-1/docs/00-prerequisites.md) を参照してください。

---

## 始め方

```bash
git clone <このリポジトリのURL>
cd k8s-by-helm
```

[Level 1 ハンズオンを開始する →](level-1/README.md)

---

## コスト目安 (Level 1)

| リソース | 料金 |
|---|---|
| EKS クラスター | $0.10/時間 |
| EC2 (t3.small × 2) | 約 $0.046/時間 |
| ALB | 約 $0.008/時間 + LCU |
| NAT Gateway | 約 $0.062/時間 |
| ECR | 最初の 50GB 無料 |

> ハンズオン終了後は必ず [Chapter 7 クリーンアップ](level-1/docs/07-cleanup.md) を実施してください。

---

## コントリビュート / Contributing

Issue や PR は歓迎します。投稿前に以下をご確認ください:

- [CONTRIBUTING.md](./CONTRIBUTING.md) — Issue 報告・PR 送付方法
- [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) — 行動規範
- [SECURITY.md](./SECURITY.md) — 脆弱性の報告（Private Vulnerability Reporting を使用）

## ライセンス / License

このリポジトリは [MIT License](./LICENSE) のもとで公開されています。

