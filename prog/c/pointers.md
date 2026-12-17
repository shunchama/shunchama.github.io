---
layout: default
title: ポインタ
parent: C言語：基礎
grand_parent: C言語
nav_order: 7
date: 2026-11-29
---

{% raw %}
# ポインタ

**ポインタ**は、**メモリ上の場所（アドレス）を入れる変数**です。C言語で最も重要で、つまずきやすい部分です。

## 基本：`&`と`*`

| 記号 | 意味 |
| --- | --- |
| `&x` | 変数`x`の**アドレス** |
| `int *p` | `int`へのポインタを宣言する |
| `*p` | `p`が指す先の**値**（間接参照） |

```c
#include <stdio.h>

int main(void)
{
    int x = 10;
    int *p = &x;            // p は x のアドレスを持つ

    printf("x = %d\n", x);
    printf("*p = %d\n", *p);
    *p = 99;                // p を通して x を書き換える
    printf("x = %d\n", x);
    return 0;
}
```

**実行結果**

```
x = 10
*p = 10
x = 99
```

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 600 204" style="width:100%;max-width:600px;height:auto" role="img" aria-label="ポインタとアドレスの関係">
<text x="60" y="20" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アドレス（例）</text><text x="260" y="20" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">メモリの中身</text><text x="60" y="64" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">0x1000</text><rect x="160" y="40" width="200" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.1"/><text x="260" y="66" text-anchor="middle" font-size="16" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">42</text><text x="400" y="66" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">← int x = 42;</text><text x="60" y="134" text-anchor="middle" font-size="13" font-family="sans-serif" fill="currentColor" stroke="none">0x1008</text><rect x="160" y="110" width="200" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.18"/><text x="260" y="136" text-anchor="middle" font-size="15" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">0x1000</text><text x="400" y="136" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">← int *p = &x;</text><polyline points="240,110 240,95 375,95 375,60 362,60" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="360,60 369,55 369,65" fill="currentColor"/><text x="260" y="188" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">p は、x の「場所（アドレス）」を持つ。*p でその場所の中身（42）を読み書きできる</text>
</svg>
</figure>

## ポインタを関数に渡す（参照渡しの代わり）

C言語は値渡しだけですが、**アドレスを渡すと、呼び出し元の変数を変更できます**。

```c
#include <stdio.h>

void swap(int *a, int *b)
{
    int t = *a;
    *a = *b;
    *b = t;
}

void div_mod(int x, int y, int *q, int *r)   // 複数の結果を返す
{
    *q = x / y;
    *r = x % y;
}

int main(void)
{
    int a = 1, b = 2;
    swap(&a, &b);
    printf("a=%d b=%d\n", a, b);

    int q, r;
    div_mod(17, 5, &q, &r);
    printf("17 / 5 = %d 余り %d\n", q, r);
    return 0;
}
```

**実行結果**

```
a=2 b=1
17 / 5 = 3 余り 2
```

## ポインタと配列

配列名は多くの場面で**先頭要素へのポインタ**として扱われます。`a[i]`は`*(a + i)`と同じ意味です。

```c
#include <stdio.h>

int main(void)
{
    int a[] = {10, 20, 30};
    int *p = a;                     // &a[0] と同じ

    printf("%d %d %d\n", p[0], *(p + 1), *(a + 2));

    // ポインタを進めて走査する
    for (int *q = a; q < a + 3; q++) {
        printf("%d ", *q);
    }
    printf("\n");
    return 0;
}
```

**実行結果**

```
10 20 30
10 20 30 
```

### ポインタ演算

- `p + 1`は、**次の要素**のアドレス（`sizeof(*p)`バイト分進む）。
- ポインタどうしの引き算は**要素数の差**になる。
- 同じ配列の範囲（と末尾の1つ先）を超えると未定義動作。

## NULLポインタ

何も指していないことを表すのが`NULL`です。**`NULL`を間接参照すると、プログラムが異常終了します**。使う前に確認します。

```c
#include <stdio.h>
#include <string.h>

int main(void)
{
    const char *p = strchr("abc", 'z');    // 見つからないと NULL
    if (p == NULL) {
        printf("見つからない\n");
    }
    return 0;
}
```

**実行結果**

```
見つからない
```

## `const`とポインタ

| 宣言 | 意味 |
| --- | --- |
| `const int *p` | `p`の指す先の値を**変更できない**（`p`自体は変更可） |
| `int *const p` | `p`自体を**変更できない**（指す先の値は変更可） |
| `const int *const p` | 両方変更できない |

読み取るだけの引数には、`const`を付けると、**意図しない変更をコンパイラが防いでくれます**。

## ポインタのポインタ

```c
#include <stdio.h>

int main(void)
{
    int x = 5;
    int *p = &x;
    int **pp = &p;
    **pp = 6;
    printf("x = %d\n", x);
    return 0;
}
```

**実行結果**

```
x = 6
```

## 関数ポインタ

関数のアドレスを変数に入れて、**後から呼び出す関数を切り替える**ことができます（`qsort`の比較関数など）。

```c
#include <stdio.h>

int add(int a, int b) { return a + b; }
int mul(int a, int b) { return a * b; }

int apply(int (*op)(int, int), int x, int y)
{
    return op(x, y);
}

int main(void)
{
    printf("%d\n", apply(add, 3, 4));
    printf("%d\n", apply(mul, 3, 4));
    return 0;
}
```

**実行結果**

```
7
12
```

## `void *`

`void *`は、**任意の型のポインタを入れられる汎用のポインタ**です。使うときに、元の型にキャストして使います。`malloc`の戻り値や、`qsort`の引数で使われます。

## よくあるミス

- **未初期化のポインタを使う**：`int *p; *p = 1;`は、どこに書き込むか分からない。
- **ローカル変数のアドレスを関数から返す**：関数を抜けるとその変数は消える（ダングリングポインタ）。
- **解放済みのメモリを使う**（[動的メモリ確保](./memory.html)を参照）。
- **範囲外のアクセス**。

```c
int *bad(void)
{
    int x = 10;
    return &x;      // 誤り：関数を抜けると x は消える
}
```
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
