---
layout: default
title: 配列とオブジェクト
parent: JavaScript
grand_parent: プログラミング
nav_order: 4
date: 2026-12-17
---

{% raw %}
# 配列とオブジェクト

## 配列の基本

```js
const nums = [10, 20, 30];
nums.push(40);          // 末尾に追加
nums.unshift(0);        // 先頭に追加
console.log(nums, nums.length);
console.log(nums.pop(), nums.shift());   // 末尾・先頭を取り出す
console.log(nums);
console.log(nums.at(-1), nums.includes(20), nums.indexOf(30));
console.log(nums.slice(1, 3), nums);     // slice は元の配列を変えない
```

**実行結果**

```
[ 0, 10, 20, 30, 40 ] 5
40 0
[ 10, 20, 30 ]
30 true 2
[ 20, 30 ] [ 10, 20, 30 ]
```

- `at(-1)`で末尾の要素を取れる（負の数は後ろから数える）。
- **`push`・`pop`・`shift`・`unshift`・`splice`・`sort`は、元の配列を変更する**。`slice`・`map`・`filter`などは、変更せず、新しい配列を返す。

## `map`・`filter`・`reduce`

```js
const prices = [100, 250, 80, 400];

const taxed = prices.map(p => Math.round(p * 1.1));
console.log(taxed);

const expensive = prices.filter(p => p >= 100);
console.log(expensive);

const total = prices.reduce((sum, p) => sum + p, 0);
console.log(total);

console.log(prices.find(p => p > 200), prices.findIndex(p => p > 200));
console.log(prices.some(p => p > 300), prices.every(p => p > 50));
```

**実行結果**

```
[ 110, 275, 88, 440 ]
[ 100, 250, 400 ]
830
250 1
true true
```

| メソッド | 役割 |
| --- | --- |
| `map` | **各要素を変換**した、新しい配列を返す |
| `filter` | **条件に合う要素だけ**の新しい配列を返す |
| `reduce` | **全要素を1つの値にまとめる**（合計、集計など） |
| `find`／`findIndex` | 条件に合う**最初の要素／位置** |
| `some`／`every` | **1つでも／すべてが**条件を満たすか |

- メソッドをつなげて、**データを段階的に加工**できる（メソッドチェーン）。

```js
const orders = [
  { item: "本", price: 1500, qty: 2 },
  { item: "ペン", price: 120, qty: 10 },
  { item: "ノート", price: 300, qty: 5 },
];
const result = orders
  .map(o => ({ ...o, subtotal: o.price * o.qty }))
  .filter(o => o.subtotal >= 1500)
  .sort((a, b) => b.subtotal - a.subtotal);
console.log(result.map(o => `${o.item}:${o.subtotal}`));
```

**実行結果**

```
[ '本:3000', 'ノート:1500' ]
```

## オブジェクト

```js
const user = {
  name: "Taro",
  age: 20,
  address: { city: "Tokyo" },
  greet() {
    return `I'm ${this.name}`;
  },
};

console.log(user.name, user["age"], user.address.city);
user.email = "taro@example.com";   // 追加
delete user.age;                   // 削除
console.log(Object.keys(user));
console.log(user.greet());
console.log("name" in user, user.hasOwnProperty("age"));
```

**実行結果**

```
Taro 20 Tokyo
[ 'name', 'address', 'greet', 'email' ]
I'm Taro
true false
```

```js
const scores = { math: 80, english: 65, science: 90 };

console.log(Object.entries(scores));
for (const [subject, score] of Object.entries(scores)) {
  console.log(subject, score);
}
console.log(Object.fromEntries(
  Object.entries(scores).map(([k, v]) => [k, v + 5])
));
```

**実行結果**

```
[ [ 'math', 80 ], [ 'english', 65 ], [ 'science', 90 ] ]
math 80
english 65
science 90
{ math: 85, english: 70, science: 95 }
```

- `Object.keys`・`Object.values`・`Object.entries`で、**キー・値・組**を配列として取り出せる。
- `Object.fromEntries`は、`entries`の逆で**組の配列から、オブジェクトを作る**。

## スプレッド構文と分割代入

```js
const a = [1, 2, 3];
const b = [...a, 4, 5];         // 配列のコピー＋追加
console.log(b);

const base = { x: 1, y: 2 };
const ext = { ...base, y: 20, z: 3 };   // 後ろが優先される
console.log(ext);

const [first, second, ...rest] = [10, 20, 30, 40];
console.log(first, second, rest);

const { name, address: { city } } = { name: "Taro", address: { city: "Tokyo" } };
console.log(name, city);

let p = 1, q = 2;
[p, q] = [q, p];
console.log(p, q);
```

**実行結果**

```
[ 1, 2, 3, 4, 5 ]
{ x: 1, y: 20, z: 3 }
10 20 [ 30, 40 ]
Taro Tokyo
2 1
```

- **スプレッド（`...`）で、配列・オブジェクトを展開**できる。**新しい配列・オブジェクトを作る**ので、元のデータを変更しない書き方に向く。
- **分割代入**：配列・オブジェクトの中身をまとめて変数に取り出す。

## コピーの注意（浅いコピーと深いコピー）

```js
const original = { name: "Taro", tags: ["a", "b"] };
const shallow = { ...original };
const deep = structuredClone(original);

original.tags.push("c");
console.log(shallow.tags);   // 元と同じ配列を共有している
console.log(deep.tags);      // 独立したコピー
```

**実行結果**

```
[ 'a', 'b', 'c' ]
[ 'a', 'b' ]
```

- **スプレッドは「浅いコピー」**。ネストしたオブジェクト・配列は、**元と共有されたまま**になる。
- **完全に独立したコピーが必要なときは`structuredClone`**を使う。

## JSON

```js
const data = { id: 1, name: "Taro", tags: ["a", "b"], active: true };

const text = JSON.stringify(data);
console.log(text);

const back = JSON.parse(text);
console.log(back.name, back.tags.length);

console.log(JSON.stringify(data, null, 2));

try {
  JSON.parse("{ invalid json }");
} catch (e) {
  console.log("エラー:", e.name);
}
```

**実行結果**

```
{"id":1,"name":"Taro","tags":["a","b"],"active":true}
Taro 2
{
  "id": 1,
  "name": "Taro",
  "tags": [
    "a",
    "b"
  ],
  "active": true
}
エラー: SyntaxError
```

- `JSON.stringify`：オブジェクトを**JSON文字列**にする。`JSON.parse`：**JSON文字列をオブジェクトに戻す**。
- 不正なJSONを`parse`すると**`SyntaxError`**になる。外部から受け取ったデータは**`try...catch`で囲む**。

## 次に読む

[クラスと`this`](./classes.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
