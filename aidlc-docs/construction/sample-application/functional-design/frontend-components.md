# Frontend Components — Unit 1: Sample Application

## Design Theme
**モダン・おしゃれ・ブランドフリー**
- ダークグラデーション背景（#0f172a → #1e293b）
- グラスモーフィズムカード（frosted glass 風）
- アクセントカラー: シアン/ティール（#06b6d4）
- 技術データはモノスペースフォント（`font-family: 'JetBrains Mono', monospace`）
- Pod名更新時にパルスアニメーション
- レスポンシブ対応（モバイルでも見やすい）

---

## Component Hierarchy

```
<body>
  └── <main class="container">
        ├── <header>
        │     ├── <h1> K8s on EKS Hands-on
        │     └── <div class="status-badge"> LIVE / ERROR
        ├── <section class="pod-card">
        │     ├── <div class="pod-field"> Message
        │     ├── <div class="pod-field"> Pod Name     ← メインハイライト
        │     ├── <div class="pod-field"> Namespace
        │     ├── <div class="pod-field"> Node
        │     └── <div class="pod-field"> Version
        └── <footer>
              ├── <div class="refresh-info"> 最終更新時刻
              └── <div class="refresh-counter"> 次の更新まで X 秒
```

---

## Component: `<header>`

**Purpose**: アプリタイトルと接続ステータスバッジの表示

| Element | ID/Class | Content | Behavior |
|---|---|---|---|
| タイトル | `#app-title` | "⎈ K8s on EKS Hands-on" | 静的 |
| ステータスバッジ | `#status-badge` | "● LIVE" / "● ERROR" | API状態に連動 |

**States:**
- `LIVE`: 緑色バッジ（`color: #22c55e`）— API正常
- `ERROR`: 赤色バッジ（`color: #ef4444`）— API異常
- `LOADING`: 灰色バッジ（`color: #94a3b8`）— 初回ロード中

---

## Component: `<section class="pod-card">`

**Purpose**: Pod情報をカード形式で表示（グラスモーフィズムデザイン）

| Field | Element ID | Label | Font | Highlight |
|---|---|---|---|---|
| Message | `#pod-message` | MESSAGE | sans-serif | なし |
| Pod Name | `#pod-name` | POD NAME | monospace | シアン色 + 大きめ |
| Namespace | `#pod-namespace` | NAMESPACE | monospace | なし |
| Node | `#pod-node` | NODE | monospace | なし (長いのでoverflow: hidden) |
| Version | `#pod-version` | VERSION | monospace | なし |

**Update Animation:**
```css
@keyframes pulse-update {
  0%   { border-color: #06b6d4; box-shadow: 0 0 0 0 rgba(6,182,212,0.4); }
  70%  { border-color: #06b6d4; box-shadow: 0 0 0 10px rgba(6,182,212,0); }
  100% { border-color: transparent; box-shadow: 0 0 0 0 rgba(6,182,212,0); }
}
```
→ API更新成功のたびにカードの境界線がシアン色でパルス

---

## Component: `<footer>`

**Purpose**: 最終更新時刻とカウントダウン表示

| Element | ID | Content | Update Trigger |
|---|---|---|---|
| 最終更新 | `#last-updated` | "最終更新: 12:34:56" | API成功時 |
| カウントダウン | `#next-refresh` | "次の更新: 3秒後" | 毎秒デクリメント |

---

## JavaScript Functions

| Function | Signature | Description |
|---|---|---|
| `init()` | `() => void` | ページロード時の初期化 |
| `fetchPodInfo()` | `async () => void` | /api/hello を fetch して表示更新 |
| `updateDisplay(data)` | `(PodInfoResponse) => void` | DOM を更新してアニメーション発火 |
| `showError(msg)` | `(string) => void` | エラー状態の表示 |
| `clearError()` | `() => void` | エラー状態の解除 |
| `startAutoRefresh()` | `() => void` | 5秒インターバルの開始 |
| `updateCountdown()` | `() => void` | カウントダウン表示を毎秒更新 |
| `handleVisibilityChange()` | `() => void` | タブ表示/非表示でリフレッシュ制御 |

---

## CSS Design Tokens

```css
:root {
  --bg-primary:    #0f172a;   /* ダーク背景 */
  --bg-secondary:  #1e293b;   /* カード背景 */
  --bg-glass:      rgba(30, 41, 59, 0.8);  /* グラスモーフィズム */
  --accent:        #06b6d4;   /* シアン アクセント */
  --accent-glow:   rgba(6, 182, 212, 0.3); /* グロー効果 */
  --text-primary:  #f1f5f9;   /* メインテキスト */
  --text-secondary:#94a3b8;   /* サブテキスト */
  --text-mono:     #67e8f9;   /* モノスペース値テキスト */
  --success:       #22c55e;   /* 成功/LIVE */
  --error:         #ef4444;   /* エラー */
  --font-sans:     'Inter', system-ui, sans-serif;
  --font-mono:     'JetBrains Mono', 'Fira Code', monospace;
  --border-radius: 16px;
  --blur:          blur(12px);
}
```

---

## HTML Structure Sketch

```
+------------------------------------------+
|  ⎈ K8s on EKS Hands-on     ● LIVE       |
+------------------------------------------+
|                                          |
|  +------------------------------------+  |
|  |  MESSAGE                           |  |
|  |  Hello from EKS!                   |  |
|  |                                    |  |
|  |  POD NAME                          |  |
|  |  backend-7d4f9b-xkp2m             |  |  ← シアン色、大きめフォント
|  |                                    |  |
|  |  NAMESPACE        NODE             |  |
|  |  handson          ip-10-0-1-42...  |  |
|  |                                    |  |
|  |  VERSION                           |  |
|  |  1.0.0                             |  |
|  +------------------------------------+  |
|                                          |
|  最終更新: 12:34:56  次の更新: 3秒後     |
+------------------------------------------+
```
