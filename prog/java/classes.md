---
layout: default
title: クラスとオブジェクト
parent: Java：基礎
grand_parent: Java
nav_order: 6
date: 2026-11-28
---

{% raw %}
# クラスとオブジェクト

**クラス**は、データ（フィールド）と処理（メソッド）をまとめた**設計図**です。**オブジェクト（インスタンス）**は、クラスから`new`で作る実体です。

## クラスの定義

```java
public class ClassDemo {

    static class Account {
        private final String owner;     // フィールド（外から直接触れさせない）
        private int balance;

        Account(String owner, int balance) {        // コンストラクタ
            this.owner = owner;
            this.balance = balance;
        }

        void deposit(int amount) {
            if (amount <= 0) throw new IllegalArgumentException("金額は正の数");
            balance += amount;
        }

        boolean withdraw(int amount) {
            if (amount > balance) return false;
            balance -= amount;
            return true;
        }

        int getBalance() { return balance; }        // ゲッター
        String getOwner() { return owner; }
    }

    public static void main(String[] args) {
        Account a = new Account("Taro", 1000);
        a.deposit(500);
        System.out.println(a.withdraw(2000));       // false
        System.out.println(a.getOwner() + " " + a.getBalance());
    }
}
```

**実行結果**

```
false
Taro 1500
```

## アクセス修飾子

| 修飾子 | どこから使えるか |
| --- | --- |
| `public` | どこからでも |
| `protected` | 同じパッケージ、と、サブクラス |
| （なし） | 同じパッケージ |
| `private` | そのクラスの中だけ |

**フィールドは`private`**にして、メソッド経由でアクセスさせる（**カプセル化**）のが基本です。

## `static`

| 種類 | 内容 |
| --- | --- |
| `static`フィールド | クラスで1つ。全インスタンスで共有 |
| `static`メソッド | インスタンスなしで呼べる（`Math.max(...)`など） |
| `static final` | 定数 |

```java
public class StaticDemo {
    static class Counter {
        static int total = 0;          // 全インスタンスで共有
        final int id;
        Counter() { id = ++total; }
    }

    public static void main(String[] args) {
        new Counter(); new Counter();
        Counter c = new Counter();
        System.out.println(c.id + " " + Counter.total);
    }
}
```

**実行結果**

```
3 3
```

## `toString` / `equals` / `hashCode`

すべてのクラスは、`Object`を継承しています。次の3つを、**必要に応じて上書き**します。

| メソッド | 内容 |
| --- | --- |
| `toString()` | 文字列表現（`println`で使われる） |
| `equals(Object)` | 内容が等しいか |
| `hashCode()` | ハッシュ値（**`equals`を上書きしたら、必ず一緒に上書きする**） |

```java
import java.util.*;

public class EqualsDemo {
    static class Point {
        final int x, y;
        Point(int x, int y) { this.x = x; this.y = y; }

        @Override public boolean equals(Object o) {
            if (this == o) return true;
            if (!(o instanceof Point p)) return false;     // パターンマッチング
            return x == p.x && y == p.y;
        }
        @Override public int hashCode() { return Objects.hash(x, y); }
        @Override public String toString() { return "(" + x + "," + y + ")"; }
    }

    public static void main(String[] args) {
        Point a = new Point(1, 2), b = new Point(1, 2);
        System.out.println(a == b);                // false
        System.out.println(a.equals(b));           // true
        Set<Point> set = new HashSet<>(List.of(a));
        System.out.println(set.contains(b));       // true（hashCode と equals のおかげ）
        System.out.println(a);
    }
}
```

**実行結果**

```
false
true
true
(1,2)
```

（`record`を使うと、これらを自動で作れます。[モダンJava](./modern.html)を参照。）

## `this`と、コンストラクタのオーバーロード

```java
public class ThisDemo {
    static class Rect {
        final int w, h;
        Rect(int w, int h) { this.w = w; this.h = h; }
        Rect(int side) { this(side, side); }          // 別のコンストラクタを呼ぶ
        int area() { return w * h; }
    }

    public static void main(String[] args) {
        System.out.println(new Rect(3, 4).area() + " " + new Rect(5).area());
    }
}
```

**実行結果**

```
12 25
```

## パッケージとimport

関連するクラスを、**パッケージ**にまとめます。ディレクトリの構造と対応します。

```java
package com.example.app;          // ファイルの先頭に書く

import java.util.List;           // 他のパッケージのクラスを使う
import java.util.*;              // パッケージ内のすべて（多用は避ける）
```

`java.lang`（`String`、`Math`など）は、`import`なしで使えます。

## ガベージコレクション

使われなくなったオブジェクトは、**JVMが自動で解放（ガベージコレクション）**します。C言語のように、`free`する必要はありません。ただし、ファイルやネットワークの接続のような**外部リソースは、自分で閉じる**必要があります（[例外処理](./exceptions.html)の`try-with-resources`）。

## `null`と`Optional`

参照型の変数は、`null`（何も指していない）になれます。`null`のメソッドを呼ぶと、**`NullPointerException`**です。戻り値が「ない」ことを表すときは、`Optional`を使えます（[ラムダとStream](./lambda-stream.html)を参照）。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
