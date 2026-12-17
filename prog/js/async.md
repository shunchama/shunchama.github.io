---
layout: default
title: 非同期処理
parent: JavaScript
grand_parent: プログラミング
nav_order: 6
date: 2026-12-17
---

{% raw %}
# 非同期処理

## なぜ非同期か

JavaScriptは**1つのスレッドで、コードを順番に実行**する。ネットワーク通信やタイマーのように**時間のかかる処理を同期的に待つとその間、画面が固まってしまう**。そのため、**「待つ処理は後回しにして、先に進み、終わったら続きを実行する」**という、非同期の仕組みを使う。

## イベントループと実行順序

```js
console.log("1: 同期");

setTimeout(() => console.log("4: setTimeout（タスク）"), 0);

Promise.resolve().then(() => console.log("3: Promise（マイクロタスク）"));

console.log("2: 同期");
```

**実行結果**

```
1: 同期
2: 同期
3: Promise（マイクロタスク）
4: setTimeout（タスク）
```

- **同期のコードがすべて終わってから**、待機中の処理が実行される。
- 待機中の処理には、優先順位がある。**Promiseの`then`など（マイクロタスク）は、`setTimeout`など（タスク）より先に実行**される。
- `setTimeout(..., 0)`でも、**「すぐ」ではなく、現在の同期処理が終わった後**に実行される。

**イベントループの全体像**：

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 600 282" style="width:100%;max-width:600px;height:auto" role="img" aria-label="JavaScriptのイベントループ">
<rect x="20" y="30" width="170" height="190" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="105" y="52" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">コールスタック</text><text x="105" y="70" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">（今、実行中の処理）</text><rect x="34" y="150" width="142" height="30" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="105" y="170" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">main()</text><rect x="34" y="112" width="142" height="30" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="105" y="132" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">関数の呼び出し</text><rect x="250" y="20" width="240" height="70" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="370" y="42" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Web API ／ Node.jsのAPI</text><text x="370" y="60" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">setTimeout・fetch・ファイル読み込み</text><text x="370" y="76" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">（待機はここで行われる）</text><rect x="250" y="118" width="240" height="52" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.12"/><text x="370" y="140" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">マイクロタスクキュー</text><text x="370" y="158" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">Promiseのthen・awaitの続き</text><rect x="250" y="190" width="240" height="52" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="370" y="212" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">タスクキュー</text><text x="370" y="230" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">setTimeoutのコールバックなど</text><polyline points="190,56 250,56" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="250,56 242.8,59.5 242.8,52.5" fill="currentColor" stroke="none"/><text x="220" y="46" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">呼び出し</text><polyline points="490,55 515,55 515,216" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polyline points="515,216 490,216" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="490,216 497.2,212.5 497.2,219.5" fill="currentColor" stroke="none"/><text x="522" y="140" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">完了後に</text><text x="522" y="156" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">登録</text><polyline points="250,144 190,144" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="190,144 197.2,140.5 197.2,147.5" fill="currentColor" stroke="none"/><text x="220" y="134" text-anchor="middle" font-size="11" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">①先に全部</text><polyline points="250,216 190,206" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="190,206 197.7,203.8 196.5,210.6" fill="currentColor" stroke="none"/><text x="222" y="236" text-anchor="middle" font-size="11" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">②1つずつ</text><text x="300" y="268" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">イベントループ：スタックが空なら①→②の順に、スタックへ送る</text>
</svg>
</figure>

## コールバックの問題

```js
function getUser(id, callback) {
  setTimeout(() => callback({ id, name: "user" + id }), 10);
}
function getOrders(user, callback) {
  setTimeout(() => callback([`${user.name}の注文A`, `${user.name}の注文B`]), 10);
}

getUser(1, user => {
  getOrders(user, orders => {
    console.log(orders);
  });
});
```

**実行結果**

```
[ 'user1の注文A', 'user1の注文B' ]
```

- 非同期処理をコールバックで順に連ねると**ネストが深くなり、読みにくくエラー処理も難しくなる**（コールバック地獄）。これを解決するのが**Promise**。

## Promise

**Promise**は、**「今はまだ終わっていないが、将来、結果（成功か失敗）が分かる処理」**を表すオブジェクト。

```js
const sleep = (ms) => new Promise(resolve => setTimeout(resolve, ms));

function getUser(id) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (id > 0) resolve({ id, name: "user" + id });
      else reject(new Error("不正なID"));
    }, 10);
  });
}

getUser(1)
  .then(user => {
    console.log("取得:", user.name);
    return user.id * 100;
  })
  .then(n => console.log("次の処理:", n))
  .catch(e => console.log("エラー:", e.message))
  .finally(() => console.log("完了"));

getUser(-1)
  .then(user => console.log("ここは実行されない", user))
  .catch(e => console.log("エラー:", e.message));
```

**実行結果**

```
取得: user1
次の処理: 100
完了
エラー: 不正なID
```

- **`then`**：成功したときの処理。**戻り値が次の`then`に渡される**（つなげて書ける）。
- **`catch`**：途中で起きた失敗を**まとめて受け取る**。
- **`finally`**：成功・失敗にかかわらず、最後に実行する。

## async／await

**`async`／`await`は、Promiseを同期処理のように書ける構文**。

```js
const sleep = (ms) => new Promise(resolve => setTimeout(resolve, ms));

async function getUser(id) {
  await sleep(10);
  if (id <= 0) throw new Error("不正なID");
  return { id, name: "user" + id };
}

async function main() {
  try {
    const u1 = await getUser(1);
    console.log("取得:", u1.name);
    const u2 = await getUser(-1);
    console.log("ここは実行されない", u2);
  } catch (e) {
    console.log("エラー:", e.message);
  } finally {
    console.log("終了");
  }
}

main();
console.log("main呼び出しの直後");
```

**実行結果**

```
main呼び出しの直後
取得: user1
エラー: 不正なID
終了
```

- **`async`が付いた関数は、常にPromiseを返す**。
- **`await`は、Promiseの完了を待つ**（その関数の中だけが待つ。**他のコードは止まらない**）。そのため、「main呼び出しの直後」が先に表示される。
- **エラーは通常の`try...catch`で扱える**。

## 並列実行：`Promise.all`

```js
const sleep = (ms) => new Promise(resolve => setTimeout(resolve, ms));
const round = (ms) => Math.round(ms / 100) * 100;

async function sequential() {
  const start = Date.now();
  await sleep(100);
  await sleep(100);
  await sleep(100);
  return round(Date.now() - start);
}

async function parallel() {
  const start = Date.now();
  await Promise.all([sleep(100), sleep(100), sleep(100)]);
  return round(Date.now() - start);
}

console.log("順番に待つ（約ms）:", await sequential());
console.log("並列に待つ（約ms）:", await parallel());
```

**実行結果**

```
順番に待つ（約ms）: 300
並列に待つ（約ms）: 100
```

- **互いに依存しない処理は、`Promise.all`で並列に待つ**と全体の時間が最も遅い処理の時間で済む。
- 上の例の最上位の`await`は、**モジュール（`.mjs`、または`"type": "module"`）やブラウザの`<script type="module">`**で使える。

## Promiseの組み合わせ

```js
const sleep = (ms, value, fail = false) =>
  new Promise((resolve, reject) =>
    setTimeout(() => (fail ? reject(new Error(value)) : resolve(value)), ms));

const results = await Promise.allSettled([
  sleep(10, "A"),
  sleep(20, "B失敗", true),
  sleep(30, "C"),
]);
console.log(results.map(r => r.status));
console.log(results.map(r => r.value ?? r.reason.message));

console.log(await Promise.race([sleep(50, "遅い"), sleep(10, "速い")]));

try {
  await Promise.all([sleep(10, "A"), sleep(20, "失敗", true)]);
} catch (e) {
  console.log("all は1つでも失敗すると失敗:", e.message);
}
```

**実行結果**

```
[ 'fulfilled', 'rejected', 'fulfilled' ]
[ 'A', 'B失敗', 'C' ]
速い
all は1つでも失敗すると失敗: 失敗
```

| メソッド | 動き |
| --- | --- |
| `Promise.all` | **すべて成功したら成功**。**1つでも失敗したら、すぐ失敗** |
| `Promise.allSettled` | **すべて終わるまで待ち**、成功・失敗を**それぞれ報告**する |
| `Promise.race` | **最初に終わったもの**の結果（成功でも失敗でも）を採用 |
| `Promise.any` | **最初に成功したもの**を採用（すべて失敗したときだけ失敗） |

## 次に読む

[ブラウザとDOM](./dom.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
