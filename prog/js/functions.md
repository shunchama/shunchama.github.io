---
layout: default
title: 制御構文と関数
parent: JavaScript
grand_parent: プログラミング
nav_order: 3
date: 2026-12-17
---

{% raw %}
# 制御構文と関数

## 条件分岐

```js
const score = 72;
if (score >= 80) {
  console.log("優");
} else if (score >= 60) {
  console.log("良");
} else {
  console.log("不可");
}

const grade = score >= 60 ? "合格" : "不合格";
console.log(grade);
```

**実行結果**

```
良
合格
```

- 三項演算子（`条件 ? A : B`）は条件に応じて値を選ぶ。

## 繰り返し

```js
for (let i = 0; i < 3; i++) {
  console.log("for", i);
}

const fruits = ["りんご", "みかん", "ぶどう"];
for (const f of fruits) {
  console.log("for...of", f);
}

const user = { name: "Taro", age: 20 };
for (const key in user) {
  console.log("for...in", key, user[key]);
}
```

**実行結果**

```
for 0
for 1
for 2
for...of りんご
for...of みかん
for...of ぶどう
for...in name Taro
for...in age 20
```

- **配列の要素を順に処理するには`for...of`**。
- **`for...in`は、オブジェクトのキーを列挙する**。配列に使うと、インデックスが文字列で返り、継承されたプロパティも含まれるため、**配列には`for...of`を使う**。

## 関数の書き方

```js
// 関数宣言
function add(a, b) {
  return a + b;
}

// 関数式
const sub = function (a, b) {
  return a - b;
};

// アロー関数
const mul = (a, b) => a * b;
const square = x => x * x;

console.log(add(2, 3), sub(5, 2), mul(4, 3), square(5));
```

**実行結果**

```
5 3 12 25
```

- 関数は**値として、変数に代入したり、引数として渡したりできる**（第一級関数）。
- **アロー関数**（`=>`）は短く書ける。`this`の扱いが通常の関数と違う（[クラスと`this`](./classes.html)）。

## 引数のいろいろ

```js
function greet(name = "ゲスト", greeting = "こんにちは") {
  return `${greeting}、${name}さん`;
}
console.log(greet());
console.log(greet("Taro"));
console.log(greet("Hanako", "おはよう"));

function sum(...nums) {
  return nums.reduce((a, b) => a + b, 0);
}
console.log(sum(1, 2, 3, 4));

function show({ name, age = 0 }) {
  console.log(name, age);
}
show({ name: "Taro", age: 20 });
show({ name: "Hanako" });
```

**実行結果**

```
こんにちは、ゲストさん
こんにちは、Taroさん
おはよう、Hanakoさん
10
Taro 20
Hanako 0
```

- **デフォルト引数**：引数が省略された（`undefined`だった）場合の値を決める。
- **残余引数（`...nums`）**：残りの引数を配列として受け取る。
- **分割代入**：オブジェクトの引数から、必要なプロパティだけを取り出す。

## クロージャ

関数は、**自分が作られた場所の変数を覚えている**。

```js
function makeCounter() {
  let count = 0;
  return () => {
    count += 1;
    return count;
  };
}

const c1 = makeCounter();
const c2 = makeCounter();
console.log(c1(), c1(), c1());
console.log(c2());
```

**実行結果**

```
1 2 3
1
```

- `count`は、`makeCounter`の外からは直接見えないが、返された関数からは、読み書きできる。**カウンターごとに別々の`count`**を持つ。
- これを**クロージャ**と呼ぶ。**状態を隠して保持する**ときに使う。

## 高階関数とコールバック

```js
function repeat(n, action) {
  for (let i = 0; i < n; i++) action(i);
}
repeat(3, i => console.log("回数", i + 1));

setTimeout(() => console.log("100ms後に実行"), 100);
console.log("先に表示される");
```

**実行結果**

```
回数 1
回数 2
回数 3
先に表示される
100ms後に実行
```

- **関数を引数に取る関数**を高階関数と呼ぶ。引数として渡す関数が**コールバック**。
- `setTimeout`は、指定時間後に、コールバックを実行する。**待っている間も、後続のコードは先に進む**（[非同期処理](./async.html)）。

## 次に読む

[配列とオブジェクト](./arrays-objects.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
