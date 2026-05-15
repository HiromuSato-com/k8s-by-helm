# Chapter 3: アプリのコンテナ化と ECR へのプッシュ

## 概要

このChapterでは、FlaskバックエンドとNginxフロントエンドをDockerイメージとしてビルドし、Amazon ECRに登録する手順を学びます。

**所要時間**: 約30分  
**前提条件**:
- Docker Desktop がインストールされていること
- AWS CLI v2 がセットアップされていること（`aws configure` 済み）
- Chapter 1 (EKS クラスター) と Chapter 2 (ECR リポジトリ) が完了していること

---

## 3-1. アプリケーション構成の確認

```
level-1/app/
├── backend/
│   ├── app.py          # Flask アプリ本体
│   ├── requirements.txt
│   ├── Dockerfile
│   └── tests/
│       └── test_app.py
└── frontend/
    ├── html/
    │   └── index.html  # Pod情報ダッシュボード
    ├── nginx.conf
    └── Dockerfile
```

バックエンドは 2 つのエンドポイントを提供します:

| エンドポイント | レスポンス |
|---|---|
| `GET /health` | `{"status":"ok","service":"backend"}` |
| `GET /api/hello` | PodのDownward API情報 (Pod名・Namespace・IP・Node名) |

---

## 3-2. ユニットテストの実行（オプション）

```bash
cd level-1/app/backend
pip install Flask==3.0.3 pytest
pytest tests/ -v
```

全4テストが PASSED になることを確認してください。

---

## 3-3. ECR リポジトリ URI の取得

```bash
AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
AWS_REGION=ap-northeast-1   # 使用するリージョンに合わせて変更

BACKEND_URI="${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/k8s-hands-on/backend"
FRONTEND_URI="${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/k8s-hands-on/frontend"

echo "Backend:  ${BACKEND_URI}"
echo "Frontend: ${FRONTEND_URI}"
```

---

## 3-4. ECR へのログイン

```bash
aws ecr get-login-password --region ${AWS_REGION} | \
  docker login --username AWS --password-stdin \
  "${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com"
```

`Login Succeeded` と表示されれば成功です。

---

## 3-5. Backend イメージのビルドとプッシュ

```bash
cd level-1/app/backend

# イメージタグは Git コミットハッシュ（7文字）を使用
IMAGE_TAG=$(git rev-parse --short HEAD 2>/dev/null || echo "v1.0.0")

# ビルド
docker build -t "${BACKEND_URI}:${IMAGE_TAG}" -t "${BACKEND_URI}:latest" .

# ローカル確認
docker run --rm -p 5000:5000 "${BACKEND_URI}:${IMAGE_TAG}" &
curl http://localhost:5000/health
# → {"service":"backend","status":"ok"}
curl http://localhost:5000/api/hello
# → Pod情報 JSON（ローカルではフォールバック値）
kill %1

# ECR にプッシュ
docker push "${BACKEND_URI}:${IMAGE_TAG}"
docker push "${BACKEND_URI}:latest"
```

---

## 3-6. Frontend イメージのビルドとプッシュ

```bash
cd level-1/app/frontend

docker build -t "${FRONTEND_URI}:${IMAGE_TAG}" -t "${FRONTEND_URI}:latest" .

# ローカル確認（バックエンドなしでもHTMLは表示できる）
docker run --rm -p 8080:80 "${FRONTEND_URI}:${IMAGE_TAG}" &
# ブラウザで http://localhost:8080 を開く
# → Pod情報ダッシュボードが表示される（APIエラーは正常）
kill %1

# ECR にプッシュ
docker push "${FRONTEND_URI}:${IMAGE_TAG}"
docker push "${FRONTEND_URI}:latest"
```

---

## 3-7. プッシュ結果の確認

```bash
# Backend タグ一覧
aws ecr describe-images \
  --repository-name k8s-hands-on/backend \
  --region ${AWS_REGION} \
  --query 'imageDetails[*].{Tag:imageTags[0],Pushed:imagePushedAt}' \
  --output table

# Frontend タグ一覧
aws ecr describe-images \
  --repository-name k8s-hands-on/frontend \
  --region ${AWS_REGION} \
  --query 'imageDetails[*].{Tag:imageTags[0],Pushed:imagePushedAt}' \
  --output table
```

---

## 3-8. トラブルシューティング

### `no basic auth credentials` エラー
ECR へのログインが切れています。3-4 のログインコマンドを再実行してください。

### `denied: User: arn:aws:iam::...` エラー
IAM ユーザー/ロールに `ecr:BatchCheckLayerAvailability`, `ecr:PutImage` 権限が必要です。

### Flask ヘルスチェックが失敗する
Dockerfile の `HEALTHCHECK` は `urllib.request` を使用します。非 root ユーザー (`appuser`) でも動作します。

### `docker: Error response from daemon: pull access denied`
ECR URI が正しいか確認してください。`${AWS_ACCOUNT_ID}` が正しく展開されているか `echo` で確認します。

---

## 3-9. クリーンアップ（ローカルイメージの削除）

```bash
docker rmi "${BACKEND_URI}:${IMAGE_TAG}" "${BACKEND_URI}:latest"
docker rmi "${FRONTEND_URI}:${IMAGE_TAG}" "${FRONTEND_URI}:latest"
docker image prune -f
```

---

## 次のステップ

Chapter 4 では、ビルドしたイメージを使って Helm チャートを作成し、EKS クラスターにデプロイします。

使用するイメージ URI をメモしておいてください:

```
Backend:  <ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/k8s-hands-on/backend:<TAG>
Frontend: <ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/k8s-hands-on/frontend:<TAG>
```
