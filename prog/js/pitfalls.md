---
layout: default
title: よくある落とし穴
parent: JavaScript
grand_parent: プログラミング
nav_order: 8
date: 2026-12-17
---

{% raw %}
# よくある落とし穴

## 1. `sort`は、既定で文字列順

```js
console.log([10, 9, 1, 100].sort());
console.log([10, 9, 1, 100].sort((a, b) => a - b));
console.log(["b", "a", "C"].sort());
```

**実行結果**

```
[ 1, 10, 100, 9 ]
[ 1, 9, 10, 100 ]
[ 'C', 'a', 'b' ]
```

- **引数なしの`sort`は、要素を文字列に変換して、辞書順で並べる**。数値は**比較関数（`(a, b) => a - b`）を必ず渡す**。
- `sort`は、**元の配列を変更する**。変更したくないときは、`[...arr].sort()`か、`toSorted()`（新しめの環境）を使う。

## 2. `map(parseInt)`の罠

```js
console.log(["1", "2", "3"].map(parseInt));
console.log(["1", "2", "3"].map(Number));
console.log(["1", "2", "3"].map(s => parseInt(s, 10)));
```

**実行結果**

```
[ 1, NaN, NaN ]
[ 1, 2, 3 ]
[ 1, 2, 3 ]
```

- `map`は、コールバックに`(値, インデックス, 配列)`の3つを渡す。`parseInt`の**第2引数は「基数」**なので、インデックスが基数として渡され、`parseInt("2", 1)`（基数1は不正）や`parseInt("3", 2)`（2進数に`3`はない）が、`NaN`になる。
- **`parseInt`には、必ず基数を指定**する（`parseInt(s, 10)`）。単に数値にするだけなら`Number`が安全。

## 3. `var`とループ変数のスコープ

```js
for (var i = 0; i < 3; i++) {
  setTimeout(() => console.log("var:", i), 0);
}
for (let j = 0; j < 3; j++) {
  setTimeout(() => console.log("let:", j), 0);
}
```

**実行結果**

```
var: 3
var: 3
var: 3
let: 0
let: 1
let: 2
```

- **`var`は、関数全体で、1つの変数を共有する**。ループが終わった後の`i`（3）をすべてのコールバックが参照する。
- **`let`は、ループの反復ごとに別の変数**になる。

```js
console.log(typeof a);
var a = 1;

try {
  console.log(b);
  let b = 2;
} catch (e) {
  console.log(e.name);
}
```

**実行結果**

```
undefined
ReferenceError
```

- **`var`は、宣言が、スコープの先頭に巻き上げられる**（値は`undefined`）。**`let`・`const`は、宣言より前に参照すると`ReferenceError`**になる。**`var`は使わない**。

## 4. `forEach`の中の`await`は待たれない

```js
const sleep = (ms) => new Promise(r => setTimeout(r, ms));

async function bad() {
  [1, 2, 3].forEach(async (n) => {
    await sleep(10);
    console.log("forEach", n);
  });
  console.log("bad 終了");
}

async function good() {
  for (const n of [1, 2, 3]) {
    await sleep(10);
    console.log("for...of", n);
  }
  console.log("good 終了");
}

await bad();
await sleep(50);
await good();
```

**実行結果**

```
bad 終了
forEach 1
forEach 2
forEach 3
for...of 1
for...of 2
for...of 3
good 終了
```

- **`forEach`は、コールバックが返すPromiseを待たない**。「bad 終了」が先に表示され、各処理は後から勝手に進む。
- **順番に待ちたいときは`for...of`**、**並列に待ちたいときは`Promise.all`と`map`**を使う。

## 5. `NaN`とオブジェクトの比較

```js
console.log(NaN === NaN, Number.isNaN(NaN));
console.log({} === {}, [] === []);
const a = { x: 1 };
const b = a;
console.log(a === b);
console.log(JSON.stringify({ x: 1 }) === JSON.stringify({ x: 1 }));
```

**実行結果**

```
false true
false false
true
true
```

- **`NaN`は、自分自身とも等しくない**。判定には`Number.isNaN`を使う。
- **オブジェクト・配列の`===`は、「同じ実体か」を比較**する（中身が同じかどうかではない）。

## 6. `Date`の月は0始まり

```js
const d = new Date(2026, 0, 15);
console.log(d.getMonth(), d.getDate(), d.getFullYear());
console.log(new Date(2026, 12, 1).getFullYear());
```

**実行結果**

```
0 15 2026
2027
```

- **月は0（1月）〜11（12月）**。日（`getDate`）は1始まり。
- 範囲を超えると**繰り上がる**（13番目の月＝翌年の1月）。

## 7. `+`による、意図しない文字列連結

```js
const input = "5";            // 入力欄の値は、常に文字列
console.log(input + 1);
console.log(Number(input) + 1);
```

**実行結果**

```
51
6
```

- **フォームの入力値（`input.value`）は数字に見えても、常に文字列**。計算の前に`Number()`で変換する。

## まとめ（習慣）

- 比較は**`===`**。変数は**`const`**（必要なら`let`）。
- 数値の`sort`は**比較関数付き**。`parseInt`は**基数付き**。
- 非同期の繰り返しは、**`for...of` + `await`**か、**`Promise.all`**。
- 外部のデータは、`textContent`で入れ、`JSON.parse`は`try...catch`で囲む。
- 迷ったら、**`console.log`と`typeof`で、実際の値と型を確認**する。

[← JavaScriptに戻る](./)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
