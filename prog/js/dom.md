---
layout: default
title: ブラウザとDOM
parent: JavaScript
grand_parent: プログラミング
nav_order: 7
date: 2026-12-17
---

{% raw %}
# ブラウザとDOM

**DOM**（Document Object Model）は、**HTMLのページをJavaScriptから操作できるオブジェクトの木構造**として表したもの。**要素を探す・書き換える・追加する・イベントに反応する**ことでページを動かす。

> このページのコード例はヘッドレスブラウザ（Chromium）で、**実際に操作して動作を確認**したものです。

## HTMLにJavaScriptを入れる

```html
<script src="app.js" defer></script>      <!-- 外部ファイル。defer：HTMLの解析後に実行 -->
<script type="module" src="app.js"></script>   <!-- ESモジュール。import／exportと、最上位のawaitが使える -->
<script> console.log("インライン"); </script>   <!-- HTMLに直接書く -->
```

- **`<script>`がHTMLより先に実行されると、まだ存在しない要素を取得できない**。`defer`を付けるか、**`</body>`の直前に置く**。

## 要素の取得と書き換え

| メソッド・プロパティ | 役割 |
| --- | --- |
| `document.querySelector("セレクタ")` | **CSSセレクタに合う、最初の要素**（なければ`null`） |
| `document.querySelectorAll("セレクタ")` | **合うすべての要素**（`NodeList`） |
| `element.textContent` | **テキストとして**読み書き |
| `element.innerHTML` | **HTMLとして**読み書き（**入力値には使わない**） |
| `element.classList.add／remove／toggle` | クラスの操作 |
| `element.setAttribute("名前", "値")` | 属性の設定 |
| `document.createElement("li")` | 要素を新しく作る |
| `parent.appendChild(el)`／`parent.append(el)` | 子要素として追加 |

### `textContent`と`innerHTML`の違い（セキュリティ）

- **`innerHTML`に、ユーザーの入力や外部のデータを入れると、`<script>`などが実行され、XSS（クロスサイトスクリプティング）の原因**になる。
- **ユーザー入力は`textContent`で入れる**（**HTMLとして解釈されず、そのまま文字として表示**される）。
- 詳しくは、[Webの脆弱性（XSS）](../../security/web.html)を参照。

## 例：ToDoリスト

```html
<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <title>ToDo</title>
</head>
<body>
  <h1>ToDo</h1>
  <form id="form">
    <input id="input" type="text" placeholder="やること">
    <button type="submit">追加</button>
  </form>
  <ul id="list"></ul>
  <p id="count"></p>

  <script>
    const form = document.querySelector("#form");
    const input = document.querySelector("#input");
    const list = document.querySelector("#list");
    const count = document.querySelector("#count");

    function updateCount() {
      const total = list.querySelectorAll("li").length;
      const done = list.querySelectorAll("li.done").length;
      count.textContent = `${done} / ${total} 完了`;
    }

    form.addEventListener("submit", (event) => {
      event.preventDefault();               // ページの再読み込みを止める
      const text = input.value.trim();
      if (text === "") return;

      const li = document.createElement("li");
      li.textContent = text;                // 文字列として挿入（安全）
      list.appendChild(li);

      input.value = "";
      input.focus();
      updateCount();
    });

    // イベント委譲：親の ul で、子の li のクリックをまとめて受ける
    list.addEventListener("click", (event) => {
      const li = event.target.closest("li");
      if (!li) return;
      li.classList.toggle("done");
      updateCount();
    });

    updateCount();
  </script>
</body>
</html>
```

**操作した結果**（ヘッドレスブラウザでの確認）

| 操作 | 結果（件数表示／リスト） |
| --- | --- |
| 初回表示 | `0 / 0 完了`／（空） |
| 「牛乳を買う」を入力して追加 | `0 / 1 完了`／牛乳を買う |
| 空白だけを入力して送信 | **変化なし**（追加されない） |
| `<b>太字</b>を試す`を入力して追加 | `0 / 2 完了`／**`<b>太字</b>を試す`が、そのまま文字として表示**（`<b>`は解釈されない） |
| 1件目をクリック | `1 / 2 完了`／1件目に`done`クラスが付く |
| もう一度クリック | `0 / 2 完了`／`done`クラスが外れる |

- **`event.preventDefault()`**：フォーム送信による、ページの再読み込みを止める。
- **イベント委譲**：**親の`ul`にだけ**クリックのリスナーを付け、**`event.target.closest("li")`**でクリックされた`li`を特定する。**後から追加した`li`にも、そのまま効く**ので、要素ごとにリスナーを付けるより、簡潔。
- `done`クラスの見た目（取り消し線など）はCSSで`li.done { text-decoration: line-through; }`のように指定する。

## イベントの主な種類

| イベント | タイミング |
| --- | --- |
| `click` | クリックしたとき |
| `input` | 入力欄の値が変わるたび |
| `change` | 値が確定したとき（フォーカスを外したときなど） |
| `submit` | フォームが送信されたとき |
| `keydown` | キーを押したとき |
| `DOMContentLoaded` | HTMLの読み込みが終わったとき |

## `fetch`でデータを取得する

```html
<!doctype html>
<html lang="ja">
<head><meta charset="utf-8"><title>fetch</title></head>
<body>
  <ul id="users"></ul>
  <p id="status"></p>
  <script type="module">
    const status = document.querySelector("#status");
    const ul = document.querySelector("#users");

    async function loadJson(url) {
      const res = await fetch(url);
      if (!res.ok) {                       // 404や500でも fetch 自体は成功扱い
        throw new Error(`HTTPエラー: ${res.status}`);
      }
      return res.json();
    }

    try {
      status.textContent = "読み込み中...";
      const users = await loadJson("/api/users.json");
      for (const u of users) {
        const li = document.createElement("li");
        li.textContent = `${u.id}: ${u.name}`;
        ul.append(li);
      }
      status.textContent = `${users.length}件を取得しました`;
      await loadJson("/api/missing.json");  // 存在しないURL
    } catch (e) {
      status.textContent += ` / ${e.message}`;
    }
  </script>
</body>
</html>
```

**実行結果**（ローカルのテストサーバーでの確認）

| 項目 | 結果 |
| --- | --- |
| リスト | `1: Taro`、`2: Hanako` |
| ステータス表示 | `2件を取得しました / HTTPエラー: 404` |

- **`fetch`は、404や500のようなHTTPエラーでも、通信自体ができていれば、成功（Promiseが解決）として扱う**。**`res.ok`（または`res.status`）を必ず確認**する。
- **ネットワークに接続できないときなどは、Promiseが拒否される**ので、`try...catch`で受ける。
- **別のオリジン（ドメイン）のAPIを呼ぶには、サーバー側のCORS設定が必要**。ブラウザは、許可されていないリクエストの結果をJavaScriptに渡さない。
- **`file://`で開いたHTMLからは、`fetch`が制限される**ことが多いので、確認にはローカルサーバー（`npx serve`や`python3 -m http.server`など）を使う。

## 次に読む

[よくある落とし穴](./pitfalls.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
