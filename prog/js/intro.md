---
layout: default
title: はじめに（環境とHello World）
parent: JavaScript
grand_parent: プログラミング
nav_order: 1
date: 2026-12-17
---

{% raw %}
# JavaScriptのはじめに

**JavaScript**は、もともとWebブラウザの中で、ページを動かすために作られた言語です。現在は**ブラウザ（フロントエンド）**だけでなく、**Node.js**を使った**サーバーやコマンドラインツール**でも、広く使われています。

- **メリット**：ブラウザさえあれば、すぐに試せる。Web開発では事実上必須。ライブラリ（npm）が非常に豊富。
- **注意点**：型が動的で、**暗黙の型変換**により、意外な結果になることがある（[よくある落とし穴](./pitfalls.html)）。
- 名前が似ている**Java**とは、**別の言語**です。

## 環境

| 方法 | 手順 |
| --- | --- |
| **ブラウザのコンソール** | ブラウザで`F12`（開発者ツール）→「Console」タブに、そのまま入力して実行できる。**インストール不要** |
| **Node.js** | [公式サイト](https://nodejs.org/)からインストールし、`node ファイル名.js`で実行する |

## Hello World

```js
console.log("Hello, World!");
```

**実行結果**

```
Hello, World!
```

- `console.log`：コンソール（標準出力）に表示する。デバッグの基本。

## 変数：`let`と`const`

```js
const name = "Taro";   // 再代入できない
let count = 0;         // 再代入できる
count = count + 1;
console.log(name, count);
```

**実行結果**

```
Taro 1
```

- **基本は`const`を使い、再代入が必要なときだけ`let`**を使う。
- 古いコードにある`var`は、スコープの扱いが特殊なため、**新しく書くときは使わない**（[落とし穴](./pitfalls.html)を参照）。

## テンプレートリテラル

```js
const item = "りんご";
const price = 120;
console.log(`${item}は${price}円です（税込${Math.round(price * 1.1)}円）`);
```

**実行結果**

```
りんごは120円です（税込132円）
```

- バッククォート（`` ` ``）で囲むと、`${式}`で**変数や式を文字列に埋め込める**。複数行の文字列も書ける。

## ファイルに書いて実行

```bash
node hello.js
```

- ブラウザで動かす場合はHTMLに`<script src="hello.js"></script>`と書く（[ブラウザとDOM](./dom.html)）。

## 次に読む

[変数とデータ型](./types.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
