---
layout: default
title: C言語
parent: プログラミング
nav_order: 1
has_children: true
---

# C言語

C言語の入門から、実践的なトピックまでをまとめています。すべてのコード例は、`gcc -std=c11 -Wall -Wextra -Werror`で、警告なしにコンパイルでき、実行結果を確認したものです。

## 基礎

1. [はじめに（環境とHello World）](./intro.html)：コンパイルの流れ、オプション
2. [変数とデータ型](./types.html)：整数、浮動小数点数、`printf`の書式、型変換
3. [演算子と制御構文](./control.html)：`if`、`switch`、`for`、`while`、FizzBuzz
4. [関数](./functions.html)：プロトタイプ、値渡し、再帰、`static`、可変長引数

## データ

5. [配列](./arrays.html)：宣言、2次元配列、関数への受け渡し、`qsort`
6. [文字列](./strings.html)：`string.h`、`snprintf`、`strtol`、`fgets`
7. [ポインタ](./pointers.html)：`&`と`*`、配列との関係、`const`、関数ポインタ
8. [構造体・共用体・列挙型](./structs.html)：`struct`、`typedef`、`union`、`enum`

## 実践

9. [動的メモリ確保](./memory.html)：`malloc`、`realloc`、メモリのバグ、AddressSanitizer
10. [ファイル操作](./file.html)：`fopen`、読み込み、書き込み
11. [プリプロセッサとヘッダファイル](./preprocessor.html)：マクロ、複数ファイルへの分割、`Makefile`
12. [標準ライブラリ早見表](./stdlib.html)：`stdio`、`stdlib`、`string`、`math`、`time`
13. [よくあるバグとデバッグ](./debug.html)：警告、sanitizer、`gdb`

## 関連

- [アルゴリズムとデータ構造](../algo/)：ソート、探索、スタック、キュー、リスト（C言語で実装）
- 比較として、[Java](../java/)

---

© 2026 shunchama. Built with GitHub Pages.
