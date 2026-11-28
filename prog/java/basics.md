---
layout: default
title: 基本文法（型・変数・演算子）
parent: Java：基礎
grand_parent: Java
nav_order: 2
date: 2026-11-28
---

{% raw %}
# 基本文法（型・変数・演算子）

## 基本データ型（プリミティブ型）

| 型 | 内容 | 大きさ・範囲 |
| --- | --- | --- |
| `byte` | 整数 | 8bit（-128〜127） |
| `short` | 整数 | 16bit |
| `int` | 整数（**標準**） | 32bit（約±21億） |
| `long` | 整数 | 64bit（`100L`のように`L`を付ける） |
| `float` | 浮動小数点数 | 32bit（`1.5f`） |
| `double` | 浮動小数点数（**標準**） | 64bit |
| `char` | 1文字（UTF-16） | 16bit（`'A'`） |
| `boolean` | 真偽 | `true` / `false` |

**C言語と違い、サイズが決まっています**（環境で変わらない）。それ以外の型（`String`など）は、**参照型**です。

```java
public class Types {
    public static void main(String[] args) {
        int i = 42;
        long big = 3_000_000_000L;        // 桁区切りの _ が使える
        double d = 3.14;
        char c = 'A';
        boolean ok = true;
        String s = "text";

        System.out.println(i + " " + big + " " + d + " " + c + " " + ok + " " + s);
        System.out.println("int の範囲: " + Integer.MIN_VALUE + " 〜 " + Integer.MAX_VALUE);
        System.out.println("long の最大: " + Long.MAX_VALUE);
    }
}
```

**実行結果**

```
42 3000000000 3.14 A true text
int の範囲: -2147483648 〜 2147483647
long の最大: 9223372036854775807
```

## `var`（型推論、Java 10以降）

ローカル変数は、右辺から型が決まるときに、`var`と書けます。

```java
import java.util.*;

public class VarDemo {
    public static void main(String[] args) {
        var n = 10;                       // int
        var list = new ArrayList<String>();   // ArrayList<String>
        list.add("a");
        var s = "text";                   // String
        System.out.println(n + " " + list + " " + s);
    }
}
```

**実行結果**

```
10 [a] text
```

## 型変換

```java
public class Cast {
    public static void main(String[] args) {
        int a = 7, b = 2;
        System.out.println(a / b);              // 3（整数の除算は切り捨て）
        System.out.println((double) a / b);     // 3.5（キャスト）
        System.out.println(a % b);              // 1

        long l = a;                             // 小さい型から大きい型へは、自動で変換
        int x = (int) 3.99;                     // 大きい型から小さい型へは、キャストが必要（切り捨て）
        System.out.println(l + " " + x);

        char c = 'A';
        System.out.println(c + 1);              // 66（int になる）
        System.out.println((char) (c + 1));     // B
    }
}
```

**実行結果**

```
3
3.5
1
7 3
66
B
```

## 演算子

| 種類 | 演算子 |
| --- | --- |
| 算術 | `+ - * / %` |
| 比較 | `== != < > <= >=` |
| 論理 | `&& \|\| !`（`&&`と`\|\|`は短絡評価） |
| ビット | `& \| ^ ~ << >> >>>` |
| 代入 | `= += -= *= /= %=` |
| インクリメント | `++ --` |
| 三項 | `条件 ? a : b` |
| 型の判定 | `instanceof` |

```java
public class Ops {
    public static void main(String[] args) {
        int a = 6, b = 3;
        System.out.println(a > b ? a : b);
        System.out.println((a & b) + " " + (a | b) + " " + (a ^ b));
        System.out.println(a << 1);
        System.out.println(-8 >> 1);      // 算術シフト：-4
        System.out.println(-8 >>> 28);    // 論理シフト：15
        int i = 5;
        System.out.println(i++ + " " + i);
    }
}
```

**実行結果**

```
6
2 7 5
12
-4
15
5 6
```

## 整数のオーバーフロー

`int`の範囲を超えると、**エラーにならず、値が一周します**。

```java
public class Overflow {
    public static void main(String[] args) {
        int max = Integer.MAX_VALUE;
        System.out.println(max + 1);                       // -2147483648
        try {
            Math.addExact(max, 1);                         // 溢れたら例外にする
        } catch (ArithmeticException e) {
            System.out.println("例外: " + e.getMessage());
        }
    }
}
```

**実行結果**

```
-2147483648
例外: integer overflow
```

## 浮動小数点数の誤差と`BigDecimal`

```java
import java.math.BigDecimal;

public class Decimal {
    public static void main(String[] args) {
        System.out.println(0.1 + 0.2);                               // 0.30000000000000004
        System.out.println(new BigDecimal("0.1").add(new BigDecimal("0.2")));   // 0.3
    }
}
```

**実行結果**

```
0.30000000000000004
0.3
```

**お金の計算には、`double`を使わず、`BigDecimal`**（文字列から作る）を使います。

## ラッパークラスと`null`

| プリミティブ | ラッパー |
| --- | --- |
| `int` | `Integer` |
| `double` | `Double` |
| `boolean` | `Boolean` |
| `char` | `Character` |

ラッパークラスは、`List<Integer>`のようにコレクションに入れるときに必要です。`int`と`Integer`は自動で変換されます（オートボクシング）。**`Integer`は`null`になれる**ので、変換のときに`NullPointerException`が起きることがあります。

```java
public class Boxing {
    public static void main(String[] args) {
        Integer a = 127, b = 127;
        Integer c = 1000, d = 1000;
        System.out.println(a == b);          // true（小さい値はキャッシュされる）
        System.out.println(c == d);          // false（参照の比較になる）
        System.out.println(c.equals(d));     // true（値の比較は equals）

        int n = Integer.parseInt("123");     // 文字列 → 数値
        String s = String.valueOf(n);        // 数値 → 文字列
        System.out.println(n + 1 + " " + s + "!");
    }
}
```

**実行結果**

```
true
false
true
124 123!
```

**参照型の比較は、`==`ではなく`equals`**を使います。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
