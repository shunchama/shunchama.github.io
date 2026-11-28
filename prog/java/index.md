---
layout: default
title: Java
parent: プログラミング
nav_order: 2
has_children: true
---

# Java

Javaの入門から、モダンJava（17／21）までをまとめています。すべてのコード例は、**JDK 21**で、実際に実行して結果を確認したものです。

## 基礎

1. [はじめに（環境とHello World）](./intro.html)：JDK、`javac`、`java`、バージョン
2. [基本文法（型・変数・演算子）](./basics.html)：プリミティブ型、`var`、型変換、`BigDecimal`
3. [制御構文](./control.html)：`if`、**switch式**、ループ、メソッド
4. [文字列](./strings.html)：`String`、`StringBuilder`、書式、テキストブロック、正規表現

## オブジェクト指向

5. [配列とコレクション](./collections.html)：`List`、`Map`、`Set`、`Deque`、並べ替え
6. [クラスとオブジェクト](./classes.html)：カプセル化、`static`、`equals`／`hashCode`
7. [継承とインターフェース](./inheritance.html)：多態性、抽象クラス、`default`メソッド
8. [例外処理](./exceptions.html)：`try-with-resources`、独自の例外

## 実践・モダンJava

9. [ジェネリクス・ラムダ・Stream](./lambda-stream.html)：関数型インターフェース、Stream API、`Optional`
10. [ファイル入出力](./io.html)：`Path`と`Files`、`BufferedReader`
11. [モダンJava（record・sealedなど）](./modern.html)：`record`、`sealed`、パターンマッチング
12. [並行処理](./concurrency.html)：`ExecutorService`、`CompletableFuture`、**仮想スレッド**
13. [ビルドとテスト](./build-test.html)：Maven、Gradle、JUnit 5
14. [標準ライブラリ早見表](./stdlib.html)：`java.time`、`Math`、HTTPクライアント

## 関連

- [アルゴリズムとデータ構造](../algo/)（サンプルはC言語）
- 比較として、[C言語](../c/)

---

© 2026 shunchama. Built with GitHub Pages.
