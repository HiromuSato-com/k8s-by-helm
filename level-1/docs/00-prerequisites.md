# Chapter 0: 前提条件

このハンズオンを開始する前に、以下のツールとアカウントが準備できていることを確認してください。

---

## 0-1. AWS アカウント

- 有効な AWS アカウントが必要です
- **推奨権限**: AdministratorAccess（または EKS / VPC / IAM / ECR / S3 / DynamoDB の操作権限）
- **推奨リージョン**: `ap-northeast-1`（東京）

> コスト防止のため、ハンズオン終了後は必ず [Chapter 7](07-cleanup.md) のクリーンアップを実施してください。

---

## 0-2. 必要なツール

| ツール | 最低バージョン | 用途 |
|---|---|---|
| AWS CLI | v2.x | AWS リソース操作・ECR 認証 |
| Terraform | >= 1.9.0 | インフラプロビジョニング |
| Docker Desktop | 最新推奨 | コンテナイメージのビルド |
| kubectl | >= 1.28 | Kubernetes クラスター操作 |
| Helm | >= 3.14 | Helm チャートのデプロイ |
| Git | >= 2.x | ソースコード管理 |

---

## 0-3. バージョン確認コマンド

以下のコマンドを実行し、それぞれのツールが正常に動作していることを確認してください。

```bash
# AWS CLI
aws --version
# 期待例: aws-cli/2.x.x Python/3.x.x ...

# Terraform
terraform version
# 期待例: Terraform v1.9.x

# Docker
docker --version
# 期待例: Docker version 26.x.x, ...

# kubectl
kubectl version --client
# 期待例: Client Version: v1.28.x

# Helm
helm version
# 期待例: version.BuildInfo{Version:"v3.14.x", ...}

# Git
git --version
# 期待例: git version 2.x.x
```

---

## 0-4. インストールガイド（未インストールの場合）

### AWS CLI v2

```bash
# macOS
brew install awscli

# Linux
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip && sudo ./aws/install

# Windows
# https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html
```

### Terraform

```bash
# macOS / Linux (tfenv 推奨)
brew install tfenv
tfenv install 1.9.0
tfenv use 1.9.0

# Windows
# https://developer.hashicorp.com/terraform/install
```

### kubectl

```bash
# macOS
brew install kubectl

# Linux
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
chmod +x kubectl && sudo mv kubectl /usr/local/bin/

# Windows
# https://kubernetes.io/docs/tasks/tools/install-kubectl-windows/
```

### Helm

```bash
# macOS / Linux
curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash

# Windows
# https://helm.sh/docs/intro/install/
```

---

## 0-5. 確認チェックリスト

すべての項目にチェックが入ったら [Chapter 1](01-aws-setup.md) へ進んでください。

- [ ] AWS アカウントが有効で、AdministratorAccess（相当）の IAM ユーザー/ロールがある
- [ ] `aws --version` が `2.x.x` を返す
- [ ] `terraform version` が `1.9.x` 以上を返す
- [ ] `docker --version` が正常に返る（Docker Desktop が起動している）
- [ ] `kubectl version --client` が正常に返る
- [ ] `helm version` が `3.14.x` 以上を返す
- [ ] `git --version` が正常に返る

[次へ: Chapter 1 — AWS / Git 環境設定 →](01-aws-setup.md)
