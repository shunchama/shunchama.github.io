---
layout: default
title: 2. フロントエンド
parent: ウェブアプリ開発入門
grand_parent: プログラミング
nav_order: 2
date: 2026-12-21
---

# 2. フロントエンド（HTML・CSS・JavaScript）

## 2-1. 3つの役割

| 技術 | 役割 | 例 |
| --- | --- | --- |
| **HTML** | **構造・意味**（見出し、段落、フォーム） | `<form>`、`<button>` |
| **CSS** | **見た目**（色、配置、余白） | `color`、`display: flex` |
| **JavaScript** | **動き**（クリック、通信、画面の更新） | `fetch`、`addEventListener` |

**HTMLは意味を正しく書く**（**見出しは`<h1>`〜、ボタンは`<button>`**）。**アクセシビリティ（読み上げ・キーボード操作）と検索エンジンに効く**。

## 2-2. 画面を動かす（DOM）

詳しくは、[DOM操作](../js/dom.html)。

```html
<ul id="list"></ul>
<script>
  function render(todos) {
    const ul = document.getElementById('list');
    ul.textContent = '';
    for (const t of todos) {
      const li = document.createElement('li');
      li.textContent = t.title + (t.done ? '（完了）' : '');
      ul.appendChild(li);
    }
  }
</script>
```

- **ユーザーの入力を、`innerHTML`に直接入れない**（**XSSの原因**。[5章](./05-security.html)）。**`textContent`を使う**。

## 2-3. サーバーと通信する（`fetch`）

```js
async function loadTodos() {
  const res = await fetch('/api/todos');
  if (!res.ok) throw new Error('HTTP ' + res.status);
  return res.json();
}

async function addTodo(title) {
  const res = await fetch('/api/todos', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ title }),
  });
  if (!res.ok) throw new Error('HTTP ' + res.status);
  return res.json();
}
```

- **`fetch`は、404や500でも、例外を投げない**。**`res.ok`で確認する**（[非同期](../js/async.html)）。
- **通信中の表示（読み込み中）、失敗時の表示**を**必ず、用意**する。

## 2-4. フレームワークは必要か

| 場面 | 判断 |
| --- | --- |
| **画面が少ない、動きが、簡単** | **素のJSで十分** |
| **状態が複雑、部品が多い** | **React・Vue・Svelteなど、が、整理に役立つ** |
| **学習の順序** | **まず、素のJSでDOMと、イベントを理解してから、フレームワークへ** |

**フレームワークは「状態から、画面を自動で、更新する」ための道具**です。

## 2-5. 状態管理

- **状態**：**画面の表示を決める、データ**（**入力中の値、ログイン中か、リストの中身**）。
- **サーバーのデータ**と、**画面だけの状態**を**分けて、考える**。
- **「正しい情報の置き場」を1つにする**（**二重管理はずれの原因**）。

## 2-6. アクセシビリティ・レスポンシブ

- **キーボードだけで操作できる**。**画像に代替テキスト（`alt`）**。**色だけで情報を伝えない**。
- **スマホ幅で崩れない**（`<meta name="viewport">`、CSSのメディアクエリ）。

## 2-7. まとめ

- **HTMLが構造、CSSが見た目、JSが動き**。
- **`fetch`は、`res.ok`を確認**。**`innerHTML`に入力を入れない**。
- **フレームワークは規模が大きくなってから、でもよい**。

## 関連ページ
- [前：全体像](./01-overview.html)
- [次：API](./03-api.html)
- [JavaScript：DOM操作](../js/dom.html)

[← 講座の目次に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
