# Unit Test Execution

## Overview

Unit テストは Flask バックエンドアプリケーションに対して実装されています。  
ファイル: `level-1/app/backend/tests/test_app.py`

---

## Prerequisites

```bash
pip install Flask==3.0.3 pytest
```

または:

```bash
cd level-1/app/backend
pip install -r requirements.txt
pip install pytest
```

---

## Run Unit Tests

### 1. テストの実行

```bash
cd level-1/app/backend
pytest tests/ -v
```

### 2. 期待する出力

```
======================== test session starts ========================
collected 4 items

tests/test_app.py::test_health_endpoint PASSED              [ 25%]
tests/test_app.py::test_hello_endpoint_returns_pod_info PASSED [ 50%]
tests/test_app.py::test_hello_endpoint_env_fallback PASSED  [ 75%]
tests/test_app.py::test_hello_endpoint_env_vars PASSED      [100%]

========================= 4 passed in Xs ===========================
```

- **Total Tests**: 4
- **Expected**: 4 passed, 0 failed
- **Test Coverage**: Flask エンドポイント 100%（`/health`, `/api/hello`）

### 3. カバレッジレポート付き実行（任意）

```bash
pip install pytest-cov
pytest tests/ -v --cov=. --cov-report=term-missing
```

---

## Test Cases の内容

| テスト名 | 検証内容 |
|---|---|
| `test_health_endpoint` | `GET /health` が `{"status":"ok","service":"backend"}` を返すこと |
| `test_hello_endpoint_returns_pod_info` | `GET /api/hello` が `message` / `pod_name` / `namespace` / `pod_ip` / `node_name` フィールドを返すこと |
| `test_hello_endpoint_env_fallback` | 環境変数未設定時に `unknown` がフォールバック値として使われること |
| `test_hello_endpoint_env_vars` | 環境変数設定時にその値が返されること |

---

## Fix Failing Tests

テストが失敗した場合:

1. エラーメッセージを確認する:

```bash
pytest tests/ -v --tb=long
```

2. よくある失敗原因:

| エラー | 原因 | 対処 |
|---|---|---|
| `ModuleNotFoundError: No module named 'flask'` | Flask 未インストール | `pip install Flask==3.0.3` |
| `AssertionError: 'message' not in response` | エンドポイントのレスポンス形式が変更された | `app.py` の `hello()` 関数を確認 |
| `KeyError: 'pod_name'` | Downward API 環境変数のキー名が変更された | `app.py` の `get_pod_info()` を確認 |

3. 修正後に再実行:

```bash
pytest tests/ -v
```
