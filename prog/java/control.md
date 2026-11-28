---
layout: default
title: 制御構文
parent: Java：基礎
grand_parent: Java
nav_order: 3
date: 2026-11-28
---

{% raw %}
# 制御構文

## if文

```java
public class IfDemo {
    public static void main(String[] args) {
        int score = 72;
        if (score >= 80) {
            System.out.println("A");
        } else if (score >= 60) {
            System.out.println("B");
        } else {
            System.out.println("C");
        }
    }
}
```

**実行結果**

```
B
```

## switch式（Java 14以降）

従来のswitch文は、`break`を忘れると、次の`case`に処理が続く（フォールスルー）という問題がありました。**switch式は、`->`を使い、値を返せます**。

```java
public class SwitchDemo {
    public static void main(String[] args) {
        int day = 6;
        String kind = switch (day) {
            case 1, 2, 3, 4, 5 -> "平日";
            case 6, 7 -> "休日";
            default -> "不正な値";
        };
        System.out.println(kind);

        // 複数の文が必要なときは、ブロックと yield
        String size = switch (day) {
            case 6 -> {
                String tmp = "土曜日";
                yield tmp + "（半日）";
            }
            default -> "その他";
        };
        System.out.println(size);
    }
}
```

**実行結果**

```
休日
土曜日（半日）
```

## 繰り返し

```java
import java.util.List;

public class Loops {
    public static void main(String[] args) {
        // for
        int sum = 0;
        for (int i = 1; i <= 10; i++) {
            sum += i;
        }
        System.out.println("1〜10の合計: " + sum);

        // 拡張for（配列やコレクションの全要素）
        List<String> names = List.of("A", "B", "C");
        for (String n : names) {
            System.out.print(n + " ");
        }
        System.out.println();

        // while / do-while
        int n = 1;
        while (n < 100) n *= 2;
        System.out.println(n);

        // break / continue
        for (int i = 1; i <= 10; i++) {
            if (i % 2 == 0) continue;
            if (i > 7) break;
            System.out.print(i + " ");
        }
        System.out.println();

        // ラベル付きbreak（二重ループを一度に抜ける）
        outer:
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) {
                if (i * j == 2) {
                    System.out.println("見つかった: " + i + "," + j);
                    break outer;
                }
            }
        }
    }
}
```

**実行結果**

```
1〜10の合計: 55
A B C 
128
1 3 5 7 
見つかった: 1,2
```

## 例題：FizzBuzz

```java
public class FizzBuzz {
    public static void main(String[] args) {
        for (int i = 1; i <= 15; i++) {
            String s = i % 15 == 0 ? "FizzBuzz"
                     : i % 3 == 0 ? "Fizz"
                     : i % 5 == 0 ? "Buzz"
                     : String.valueOf(i);
            System.out.println(s);
        }
    }
}
```

**実行結果**

```
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

## 例題：素数の列挙

```java
public class Primes {
    static boolean isPrime(int n) {
        if (n < 2) return false;
        for (int d = 2; (long) d * d <= n; d++) {
            if (n % d == 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder();
        for (int n = 1; n <= 30; n++) {
            if (isPrime(n)) sb.append(n).append(' ');
        }
        System.out.println(sb.toString().trim());
    }
}
```

**実行結果**

```
2 3 5 7 11 13 17 19 23 29
```

## メソッド

```java
public class Methods {
    // static メソッド：戻り値の型 メソッド名(引数)
    static int add(int a, int b) {
        return a + b;
    }

    // オーバーロード：同じ名前で、引数が違う
    static double add(double a, double b) {
        return a + b;
    }

    // 可変長引数
    static int sum(int... nums) {
        int s = 0;
        for (int n : nums) s += n;
        return s;
    }

    // 再帰
    static long factorial(int n) {
        return n <= 1 ? 1 : n * factorial(n - 1);
    }

    public static void main(String[] args) {
        System.out.println(add(1, 2) + " " + add(1.5, 2.5));
        System.out.println(sum(1, 2, 3, 4));
        System.out.println(factorial(10));
    }
}
```

**実行結果**

```
3 4.0
10
3628800
```

**Javaの引数は、すべて値渡し**です。参照型の場合は、「参照（アドレス）のコピー」が渡されるため、**オブジェクトの中身は変更できますが、変数自体を差し替えることはできません**。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
