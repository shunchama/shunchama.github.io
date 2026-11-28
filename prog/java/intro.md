---
layout: default
title: はじめに（環境とHello World）
parent: Java：基礎
grand_parent: Java
nav_order: 1
date: 2026-11-28
---

{% raw %}
# Javaのはじめに

Javaは、**オブジェクト指向**の言語で、**JVM（Java仮想マシン）上で動く**ため、OSが違っても同じプログラムが動きます（"Write once, run anywhere"）。業務システム、Webアプリ、Androidアプリなど、幅広く使われています。

- **メリット**：型が厳密で、大規模開発に向く。ライブラリが豊富。メモリは自動管理（ガベージコレクション）。
- **特徴**：コンパイルでバイトコード（`.class`）にして、JVMが実行する。

## バージョン

| バージョン | 内容 |
| --- | --- |
| Java 8 | ラムダ式、Stream APIが導入された。今も、古いシステムでは現役 |
| Java 11 | LTS（長期サポート） |
| **Java 17** | LTS。`record`、`sealed`、テキストブロックなど |
| **Java 21** | LTS。switchのパターンマッチング、仮想スレッドなど |

このサイトのコード例は、**Java 21**で動作を確認しています。

## 環境

JDK（Java Development Kit）を入れます。**Eclipse Temurin**などのOpenJDKが、無料で使えます。

```bash
java -version      # 実行環境のバージョン
javac -version     # コンパイラのバージョン
```

## Hello World

```java
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}
```

**実行結果**

```
Hello, World!
```

- `public class Hello`：**クラス名は、ファイル名（`Hello.java`）と一致**させる。
- `public static void main(String[] args)`：プログラムの開始点。
- `System.out.println`：標準出力に表示して、改行する。

## コンパイルと実行

```bash
javac Hello.java      # Hello.class ができる
java Hello            # 実行（クラス名を指定。.class は付けない）
```

**Java 11以降は、1ファイルなら、コンパイルを省略して実行できます。**

```bash
java Hello.java
```

## 基本のルール

- 文の最後は`;`。
- 大文字と小文字は区別される。
- クラス名は**UpperCamelCase**（`HelloWorld`）、変数・メソッド名は**lowerCamelCase**（`userName`）、定数は**UPPER_SNAKE_CASE**（`MAX_SIZE`）。
- `//`は1行コメント、`/* ... */`は複数行、`/** ... */`はJavadoc。

## 変数を使った例

```java
public class Hello2 {
    public static void main(String[] args) {
        String name = "太郎";
        int age = 20;
        System.out.println(name + "さんは" + age + "歳です");
        System.out.printf("来年は%d歳です%n", age + 1);
    }
}
```

**実行結果**

```
太郎さんは20歳です
来年は21歳です
```

## 学習の進め方

1. [基本文法（型・変数・演算子）](./basics.html)
2. [制御構文](./control.html)
3. [文字列](./strings.html)
4. [配列とコレクション](./collections.html)
5. [クラスとオブジェクト](./classes.html)
6. [継承とインターフェース](./inheritance.html)
7. [例外処理](./exceptions.html)
8. [ジェネリクス・ラムダ・Stream](./lambda-stream.html)
9. [ファイル入出力](./io.html)
10. [モダンJava（record・sealedなど）](./modern.html)
11. [並行処理](./concurrency.html)
12. [ビルドとテスト](./build-test.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
