---
layout: default
title: クラスとthis
parent: JavaScript
grand_parent: プログラミング
nav_order: 5
date: 2026-12-17
---

{% raw %}
# クラスと`this`

## クラス

```js
class Account {
  #balance = 0;                 // privateフィールド（クラスの外から触れない）
  static count = 0;             // クラス自体に属する

  constructor(owner, initial = 0) {
    this.owner = owner;
    this.#balance = initial;
    Account.count++;
  }

  deposit(amount) {
    if (amount <= 0) throw new Error("金額は正の数にしてください");
    this.#balance += amount;
    return this;                // メソッドチェーン用
  }

  get balance() {               // getter
    return this.#balance;
  }

  toString() {
    return `${this.owner}: ${this.#balance}円`;
  }
}

const acc = new Account("Taro", 1000);
acc.deposit(500).deposit(250);
console.log(acc.balance);
console.log(String(acc));
console.log(Account.count);
console.log(Object.keys(acc));
try {
  acc.deposit(-1);
} catch (e) {
  console.log(e.message);
}
```

**実行結果**

```
1750
Taro: 1750円
1
[ 'owner' ]
金額は正の数にしてください
```

- `#`で始まる名前は**privateフィールド**。**クラスの外から、読み書きしようとすると構文エラー**になる（`Object.keys`にも出ない）。
- `get`は、プロパティのように読める**getter**。`static`は、インスタンスではなく**クラスに属する**。

## 継承

```js
class Animal {
  constructor(name) {
    this.name = name;
  }
  speak() {
    return `${this.name}が鳴く`;
  }
}

class Dog extends Animal {
  constructor(name, breed) {
    super(name);                 // 親のコンストラクタを呼ぶ
    this.breed = breed;
  }
  speak() {
    return `${super.speak()}：ワン！（${this.breed}）`;
  }
}

const d = new Dog("ポチ", "柴犬");
console.log(d.speak());
console.log(d instanceof Dog, d instanceof Animal);
console.log(typeof Dog);
```

**実行結果**

```
ポチが鳴く：ワン！（柴犬）
true true
function
```

- `extends`で継承し、`super`で親のコンストラクタ・メソッドを呼ぶ。**子のコンストラクタでは、`this`を使う前に`super()`を呼ぶ**必要がある。
- **`class`は、プロトタイプ継承の書き方を整えたもの**で、`typeof Dog`は`"function"`になる。

## `this`は「呼び方」で決まる

`this`は、**関数が定義された場所ではなく、呼ばれ方**によって決まる。

```js
const user = {
  name: "Taro",
  hello() {
    return `Hello, ${this.name}`;
  },
};

console.log(user.hello());          // user.hello() → this は user

const f = user.hello;               // メソッドを取り出す
try {
  console.log(f());                 // 単独の関数として呼ぶ → this が失われる
} catch (e) {
  console.log(e.name);
}
```

**実行結果**

```
Hello, Taro
TypeError
```

- **`オブジェクト.メソッド()`の形で呼ぶと、`this`はそのオブジェクト**になる。
- **メソッドを変数に取り出して呼ぶと、`this`は失われる**（厳格モード・モジュール・クラスの中では`undefined`になり、エラーになる。非厳格モードでは、グローバルオブジェクトになり、エラーにならずに、意図しない値が返ることがある）。

## コールバックで`this`を保つ

```js
class Timer {
  constructor() {
    this.ticks = 0;
  }

  // NG：通常のメソッドをそのまま渡すと this が失われる
  tickBad() {
    this.ticks++;
  }

  // OK：アロー関数のプロパティにする（thisが固定される）
  tickArrow = () => {
    this.ticks++;
  };
}

const t = new Timer();

const bad = t.tickBad;
try {
  bad();
} catch (e) {
  console.log("bad:", e.name);
}

const good = t.tickArrow;
good();
good();
console.log("arrow:", t.ticks);

const bound = t.tickBad.bind(t);    // bind でも固定できる
bound();
console.log("bind:", t.ticks);
```

**実行結果**

```
bad: TypeError
arrow: 2
bind: 3
```

- **解決策は2つ**：①**アロー関数**（定義された場所の`this`をそのまま使う）、②**`bind`**（`this`を固定した新しい関数を作る）。
- **イベントハンドラやコールバックに、クラスのメソッドを渡すときに起こりやすい**。

## 次に読む

[非同期処理](./async.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
