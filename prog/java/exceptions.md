---
layout: default
title: 例外処理
parent: Java：基礎
grand_parent: Java
nav_order: 8
date: 2026-11-28
---

{% raw %}
# 例外処理

実行時のエラー（ファイルがない、不正な値など）を、**例外**として扱う仕組みです。

## try / catch / finally

```java
public class TryDemo {
    public static void main(String[] args) {
        try {
            int x = Integer.parseInt("abc");
            System.out.println(x);
        } catch (NumberFormatException e) {
            System.out.println("数値ではない: " + e.getMessage());
        } finally {
            System.out.println("必ず実行される");
        }

        try {
            int[] a = new int[3];
            a[5] = 1;
        } catch (ArrayIndexOutOfBoundsException | ArithmeticException e) {   // まとめて捕まえる
            System.out.println("エラー: " + e.getMessage());
        }
    }
}
```

**実行結果**

```
数値ではない: For input string: "abc"
必ず実行される
エラー: Index 5 out of bounds for length 3
```

## 例外の種類

| 種類 | 例 | 扱い |
| --- | --- | --- |
| **チェック例外** | `IOException`、`SQLException` | **`catch`するか、`throws`で宣言**しないと、コンパイルエラー |
| **非チェック例外** | `NullPointerException`、`IllegalArgumentException`、`IndexOutOfBoundsException`（`RuntimeException`の子） | 宣言は不要。**プログラムのバグ**を表すことが多い |
| **エラー** | `OutOfMemoryError`、`StackOverflowError` | 通常、捕まえない |

## 例外を投げる（`throw`）と、宣言（`throws`）

```java
public class ThrowDemo {

    static class InsufficientFundsException extends Exception {     // 独自の例外
        InsufficientFundsException(String msg) { super(msg); }
    }

    static void withdraw(int balance, int amount) throws InsufficientFundsException {
        if (amount > balance) {
            throw new InsufficientFundsException("残高不足: " + balance + " < " + amount);
        }
        System.out.println("引き出し成功");
    }

    static int parsePositive(String s) {
        int n = Integer.parseInt(s);
        if (n <= 0) throw new IllegalArgumentException("正の数にしてください: " + n);
        return n;
    }

    public static void main(String[] args) {
        try {
            withdraw(1000, 500);
            withdraw(1000, 2000);
        } catch (InsufficientFundsException e) {
            System.out.println(e.getMessage());
        }

        try {
            parsePositive("-3");
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
    }
}
```

**実行結果**

```
引き出し成功
残高不足: 1000 < 2000
正の数にしてください: -3
```

## try-with-resources（リソースの自動クローズ）

ファイルなど、**閉じる必要があるもの**は、`try ( ... )`の中で宣言すると、**自動で`close()`されます**（例外が起きても）。

```java
public class ResourceDemo {

    static class Res implements AutoCloseable {
        final String name;
        Res(String name) { this.name = name; System.out.println("open " + name); }
        @Override public void close() { System.out.println("close " + name); }
    }

    public static void main(String[] args) {
        try (Res a = new Res("A"); Res b = new Res("B")) {
            System.out.println("処理中");
            throw new IllegalStateException("失敗");
        } catch (IllegalStateException e) {
            System.out.println("捕まえた: " + e.getMessage());
        }
    }
}
```

**実行結果**

```
open A
open B
処理中
close B
close A
捕まえた: 失敗
```

閉じる順序は、**宣言と逆順**（B、A）です。

## 例外の連鎖（原因を残す）

```java
public class ChainDemo {
    static void lowLevel() {
        throw new IllegalStateException("低レベルのエラー");
    }

    static void highLevel() {
        try {
            lowLevel();
        } catch (IllegalStateException e) {
            throw new RuntimeException("高レベルの処理に失敗", e);   // 原因（cause）を渡す
        }
    }

    public static void main(String[] args) {
        try {
            highLevel();
        } catch (RuntimeException e) {
            System.out.println(e.getMessage());
            System.out.println("原因: " + e.getCause().getMessage());
        }
    }
}
```

**実行結果**

```
高レベルの処理に失敗
原因: 低レベルのエラー
```

## 心得

- **例外を握りつぶさない**（空の`catch`は避ける）。最低限、ログに出す。
- `catch (Exception e)`のような**広すぎる捕捉**は避け、必要な例外だけを捕まえる。
- **制御の流れに、例外を使わない**（普通の条件分岐で書ける場合）。
- **呼び出し側が回復できない**エラーは、**非チェック例外**にする。
- 例外には、**原因が分かるメッセージ**を付ける。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
