---
layout: default
title: 3. 関数とポインタ
parent: C言語：ポインタマスター講座
grand_parent: C言語
nav_order: 3
date: 2026-12-21
---

# 3. 関数とポインタ（参照渡し・関数ポインタ・`qsort`）

## 3-1. Cは「値渡し」

**Cの関数引数はすべて、値のコピー**です。**呼び出し元の変数を書き換えたいときは、その番地（ポインタ）を渡します**（**これを一般に参照渡しと呼ぶ**。**Cの文法としては、ポインタの値渡し**）。

```c
#include <stdio.h>

void swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }

/* 戻り値でエラー、結果は出力引数で返す */
int div_mod(int a, int b, int *q, int *r)
{
    if (b == 0) return -1;
    *q = a / b;
    *r = a % b;
    return 0;
}

int main(void)
{
    int a = 1, b = 2;
    swap(&a, &b);
    printf("a=%d b=%d\n", a, b);

    int q, r;
    if (div_mod(17, 5, &q, &r) == 0) printf("17/5=%d..%d\n", q, r);
    return 0;
}
```

```text
a=2 b=1
17/5=3..2
```

- **出力引数**：**複数の結果を返す、エラーを戻り値にする**ときによく使う。
- **大きな構造体はコピーを避けて、ポインタで渡す**（**読むだけなら、`const`を付ける**）。

## 3-2. `const`で「書き換えない」を約束する

| 宣言 | 意味 |
| --- | --- |
| `const int *p` | **指す先を書き換えない**（`*p = 1`は、エラー）。**`p`自体は動かせる** |
| `int *const p` | **ポインタ自体を動かさない**。**指す先は書き換えられる** |
| `const int *const p` | **両方、不可** |

**読み取り専用の引数は、`const T *`**にすると**呼び出す側が安心**し、**誤って、書き換えると、コンパイルエラー**になります。

## 3-3. 関数ポインタ

**関数にも、番地があり、その番地を変数に入れて、呼べます**。

```c
int add(int a, int b) { return a + b; }
int mul(int a, int b) { return a * b; }
int apply(int (*op)(int, int), int a, int b) { return op(a, b); }

int (*ops[])(int, int) = {add, mul};     /* 関数ポインタの配列 */
printf("apply add=%d mul=%d\n", apply(ops[0], 3, 4), apply(ops[1], 3, 4));
```

```text
apply add=7 mul=12
```

- **宣言は、`戻り値 (*名前)(引数)`**。**括弧の位置が重要**（[6章](./06-declaration.html)）。
- **用途**：**コールバック、処理の切り替え（テーブル駆動）、`qsort`の比較関数**。

## 3-4. `qsort`と比較関数

```c
#include <stdlib.h>

int cmp_int(const void *a, const void *b)
{
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);          /* 引き算は、オーバーフローしうるので避ける */
}

int v[] = {5, 2, 9, 1, 7};
qsort(v, 5, sizeof v[0], cmp_int);     /* 配列, 個数, 1要素の大きさ, 比較関数 */
```

```text
1 2 5 7 9 
```

- **`qsort`は、型を知らない**（`void *`）ので、**要素の大きさと、比較関数を受け取る**。
- **比較関数で、`a - b`を使うとオーバーフローし、結果が不定**になる場合がある。**`(x > y) - (x < y)`**が、安全。

## 3-5. ローカル変数のポインタを返さない

```c
int *bad(void) { int x = 5; return &x; }   /* xは、関数を抜けると消える */
```

- **関数を抜けるとローカル変数の領域は無効**になる。**その番地を使うと未定義動作**（**ダングリングポインタ**）。
- **対処**：**呼び出し側が用意した領域を引数で渡す**、**`static`を使う**、**`malloc`で確保して、呼び出し側が`free`する**。

## 3-6. まとめ

- **Cは値渡し**。**書き換えたいときは、ポインタを渡す**。
- **読むだけなら、`const T *`**。
- **関数ポインタ＋`void *`**で**汎用的な処理**（`qsort`など）が書ける。
- **ローカル変数の番地を返さない**。

## 練習問題

1. 配列の最大値と最小値を出力引数で返す関数`minmax`を書く。
2. `int *f(void)`で、`static int x`の番地を返すと何が起きるか？（**有効だが、呼び出しごとに同じ領域を共有**）
3. `qsort`で文字列の配列（`const char *names[]`）を辞書順に並べるには？（比較関数で、`strcmp(*(const char **)a, *(const char **)b)`）

## 関連ページ
- [前：ポインタと配列](./02-array.html)
- [次：文字列とポインタ](./04-string.html)
- [ポインタの応用技法（コールバックとコンテキスト）](../advanced/pointer-techniques.html)

[← 講座の目次に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
