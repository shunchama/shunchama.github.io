---
layout: default
title: 変数とデータ型
parent: JavaScript
grand_parent: プログラミング
nav_order: 2
date: 2026-12-17
---

{% raw %}
# 変数とデータ型

## データ型

| 型 | 例 | 備考 |
| --- | --- | --- |
| **number** | `42`、`3.14` | 整数も小数も、同じ`number`型（64ビット浮動小数点） |
| **bigint** | `123n` | 大きな整数用 |
| **string** | `"abc"`、`'abc'` | 文字列 |
| **boolean** | `true`、`false` | 真偽値 |
| **undefined** | `undefined` | 値が未設定 |
| **null** | `null` | 「値がない」ことを明示的に表す |
| **symbol** | `Symbol("id")` | 一意の識別子 |
| **object** | `{}`、`[]`、関数など | 上記以外すべて |

```js
console.log(typeof 42);
console.log(typeof "abc");
console.log(typeof true);
console.log(typeof undefined);
console.log(typeof null);
console.log(typeof {});
console.log(typeof [], Array.isArray([]));
console.log(typeof function () {});
```

**実行結果**

```
number
string
boolean
undefined
object
object
object true
function
```

- **`typeof null`が`"object"`になる**のは、言語の初期からの仕様上の不具合で、修正されずに残っている。`null`の判定は`=== null`で行う。
- 配列も`typeof`では`"object"`になる。配列の判定には`Array.isArray`を使う。

## `==`と`===`

```js
console.log(1 == "1");
console.log(1 === "1");
console.log(0 == false);
console.log(0 === false);
console.log(null == undefined);
console.log(null === undefined);
```

**実行結果**

```
true
false
true
false
true
false
```

- **`==`は、型を自動変換してから比較**する。意図しない結果になりやすい。
- **`===`は、型も含めて厳密に比較**する。**基本は`===`を使う**。

## truthyとfalsy

条件式では、真偽値以外も、真（truthy）か偽（falsy）かに変換される。

```js
const values = [
  ["0", 0], ['""', ""], ["null", null], ["undefined", undefined],
  ["NaN", NaN], ["[]", []], ["{}", {}], ['"0"', "0"], ['"false"', "false"],
];
for (const [label, v] of values) {
  console.log(label, "→", v ? "truthy" : "falsy");
}
```

**実行結果**

```
0 → falsy
"" → falsy
null → falsy
undefined → falsy
NaN → falsy
[] → truthy
{} → truthy
"0" → truthy
"false" → truthy
```

- **falsyなのは、`false`、`0`（`-0`と`0n`を含む）、`""`、`null`、`undefined`、`NaN`**。これ以外はすべてtruthy。
- **空の配列`[]`や空のオブジェクト`{}`、文字列`"0"`・`"false"`は、truthy**。

## 型変換

```js
console.log(Number("42"), Number(""), Number("abc"));
console.log(String(123), String(null));
console.log(parseInt("42px"), parseFloat("3.14abc"));
console.log("5" + 3, "5" - 3, "5" * "2");
```

**実行結果**

```
42 0 NaN
123 null
42 3.14
53 2 10
```

- **`+`は、片方が文字列なら文字列の連結**になる。`-`や`*`は、数値に変換して計算する。
- 変換できない文字列を`Number`に渡すと**`NaN`**（Not a Number）になる。

## 数値の精度

```js
console.log(0.1 + 0.2);
console.log(0.1 + 0.2 === 0.3);
console.log(Math.abs(0.1 + 0.2 - 0.3) < Number.EPSILON);
console.log(Number.MAX_SAFE_INTEGER);
console.log(9007199254740993n + 1n);
```

**実行結果**

```
0.30000000000000004
false
true
9007199254740991
9007199254740994n
```

- **小数は、2進数の浮動小数点で表されるため、誤差が出る**（JavaScriptに限らず、多くの言語で共通）。
- 比較するときは、**差が十分小さいかどうか**で判定する。
- 安全に扱える整数は、`Number.MAX_SAFE_INTEGER`まで。それ以上は`bigint`（`n`を付ける）を使う。
- **お金の計算は小数を避け、最小単位（円・セント）の整数で扱う**のが基本。

## `null`と`undefined`

```js
let a;
const obj = { x: 1 };
console.log(a);
console.log(obj.y);
console.log(obj?.y?.z);
console.log(obj.y ?? "デフォルト");
console.log(0 || "デフォルト", 0 ?? "デフォルト");
```

**実行結果**

```
undefined
undefined
undefined
デフォルト
デフォルト 0
```

- 初期化していない変数や、存在しないプロパティは`undefined`。
- **`?.`（オプショナルチェーン）**：途中が`null`／`undefined`なら、エラーにせず`undefined`を返す。
- **`??`（Null合体演算子）**：左が`null`／`undefined`のときだけ、右の値を使う。**`||`は`0`や`""`でも右になる**ので、**0が有効な値のときは`??`**が適切。

## 次に読む

[制御構文と関数](./functions.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
