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

## 0-3. インストール手順

> ツールがすでにインストール済みの場合は「0-4. バージョン確認」に進んでください。

### AWS CLI v2

<details>
<summary>Windows</summary>

```powershell
winget install --id Amazon.AWSCLI -e --source winget
```

インストール後、ターミナルを再起動してください。

</details>

<details>
<summary>macOS</summary>

```bash
brew install awscli
```

</details>

<details>
<summary>Linux (x86_64)</summary>

```bash
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

</details>

---

### Terraform

<details>
<summary>Windows</summary>

```powershell
winget install --id Hashicorp.Terraform -e --source winget
```

インストール後、ターミナルを再起動してください。

</details>

<details>
<summary>macOS / Linux（tfenv 推奨）</summary>

```bash
# tfenv でバージョン管理
brew install tfenv        # macOS

# Linux の場合は公式 tfenv を使用
git clone --depth=1 https://github.com/tfutils/tfenv.git ~/.tfenv
echo 'export PATH="$HOME/.tfenv/bin:$PATH"' >> ~/.bashrc && source ~/.bashrc

# バージョン指定インストール
tfenv install 1.9.0
tfenv use 1.9.0
```

</details>

---

### Docker Desktop

Docker Desktop は GUI インストーラーでセットアップします。

<details>
<summary>Windows</summary>

```powershell
winget install --id Docker.DockerDesktop -e --source winget
```

インストール後、Docker Desktop を起動し、WSL 2 バックエンドが有効になっていることを確認してください。

> **WSL 2 の有効化（未設定の場合）**
> ```powershell
> wsl --install
> ```
> 実行後、PC を再起動してください。

</details>

<details>
<summary>macOS</summary>

```bash
brew install --cask docker
```

インストール後、アプリケーションフォルダから Docker Desktop を起動してください。

</details>

<details>
<summary>Linux</summary>

Docker Engine（Desktop なし）をインストールします。

```bash
# Ubuntu / Debian
sudo apt-get update
sudo apt-get install -y ca-certificates curl gnupg
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] \
  https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io
sudo usermod -aG docker $USER   # sudo なしで使えるようにする
newgrp docker
```

</details>

---

### kubectl

<details>
<summary>Windows</summary>

```powershell
winget install --id Kubernetes.kubectl -e --source winget
```

</details>

<details>
<summary>macOS</summary>

```bash
brew install kubectl
```

</details>

<details>
<summary>Linux (x86_64)</summary>

```bash
KUBE_VERSION=$(curl -L -s https://dl.k8s.io/release/stable.txt)
curl -LO "https://dl.k8s.io/release/${KUBE_VERSION}/bin/linux/amd64/kubectl"
chmod +x kubectl
sudo mv kubectl /usr/local/bin/
```

</details>

---

### Helm

<details>
<summary>Windows</summary>

```powershell
winget install --id Helm.Helm -e --source winget
```

</details>

<details>
<summary>macOS / Linux</summary>

```bash
curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash
```

</details>

---

### Git

<details>
<summary>Windows</summary>

```powershell
winget install --id Git.Git -e --source winget
```

インストール後、ターミナルを再起動してください。Git Bash も一緒にインストールされます。

</details>

<details>
<summary>macOS</summary>

```bash
brew install git
```

</details>

<details>
<summary>Linux (Ubuntu / Debian)</summary>

```bash
sudo apt-get update && sudo apt-get install -y git
```

</details>

---

## 0-4. バージョン確認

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
