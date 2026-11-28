---
layout: default
title: 配列
parent: C言語：基礎
grand_parent: C言語
nav_order: 5
date: 2026-11-28
---

{% raw %}
# 配列

同じ型の要素を、**連続したメモリ**に並べたものが配列です。添字は**0から始まります**。

## 宣言と初期化

```c
#include <stdio.h>

int main(void)
{
    int a[5] = {10, 20, 30, 40, 50};     // 要素数を指定して初期化
    int b[] = {1, 2, 3};                 // 要素数は自動（3）
    int c[5] = {0};                      // すべて0で初期化
    int d[5] = {[2] = 7};                // 指示付き初期化子（C99）：d[2]だけ7、残りは0

    printf("a[0]=%d a[4]=%d\n", a[0], a[4]);
    printf("bの要素数: %zu\n", sizeof(b) / sizeof(b[0]));
    printf("c[3]=%d d[2]=%d d[3]=%d\n", c[3], d[2], d[3]);
    return 0;
}
```

**実行結果**

```
a[0]=10 a[4]=50
bの要素数: 3
c[3]=0 d[2]=7 d[3]=0
```

- **要素数は、`sizeof(配列) / sizeof(配列[0])`で求める**（その配列が宣言されている関数内でのみ有効）。
- 初期化しない**ローカル配列の中身は不定**です。

## 範囲外アクセスに注意

`a[5]`（要素数5の配列の6番目）にアクセスしても、**コンパイラはエラーにしません**。未定義動作になり、プログラムが落ちる、他の変数が書き換わる、セキュリティ上の問題になる、といった結果を招きます。

## 配列を使った例

```c
#include <stdio.h>

int main(void)
{
    int score[] = {72, 85, 60, 93, 78};
    int n = (int)(sizeof(score) / sizeof(score[0]));
    int sum = 0, max = score[0];

    for (int i = 0; i < n; i++) {
        sum += score[i];
        if (score[i] > max) max = score[i];
    }
    printf("合計=%d 平均=%.1f 最大=%d\n", sum, (double)sum / n, max);
    return 0;
}
```

**実行結果**

```
合計=388 平均=77.6 最大=93
```

## 2次元配列

```c
#include <stdio.h>

int main(void)
{
    int m[2][3] = {
        {1, 2, 3},
        {4, 5, 6}
    };
    for (int i = 0; i < 2; i++) {
        for (int j = 0; j < 3; j++) {
            printf("%d ", m[i][j]);
        }
        printf("\n");
    }
    return 0;
}
```

**実行結果**

```
1 2 3 
4 5 6 
```

2次元配列は、メモリ上で**行ごとに連続**して並びます（行優先）。

## 配列を関数に渡す

配列を関数に渡すと、**先頭要素へのポインタ**として渡されます。**要素数は渡されない**ので、別の引数で渡します。

```c
#include <stdio.h>

int sum(const int a[], int n)    // int *a と同じ意味
{
    int s = 0;
    for (int i = 0; i < n; i++) s += a[i];
    return s;
}

void reverse(int a[], int n)     // 配列の中身は、呼び出し元でも変わる
{
    for (int i = 0; i < n / 2; i++) {
        int t = a[i];
        a[i] = a[n - 1 - i];
        a[n - 1 - i] = t;
    }
}

int main(void)
{
    int a[] = {1, 2, 3, 4, 5};
    int n = (int)(sizeof(a) / sizeof(a[0]));
    printf("合計: %d\n", sum(a, n));
    reverse(a, n);
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");
    return 0;
}
```

**実行結果**

```
合計: 15
5 4 3 2 1 
```

## コピーとソート

配列は`=`でコピーできません。`memcpy`を使います。並べ替えは`qsort`が使えます。

```c
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

static int cmp_int(const void *x, const void *y)
{
    int a = *(const int *)x, b = *(const int *)y;
    return (a > b) - (a < b);          // 引き算は、オーバーフローの恐れがあるので避ける
}

int main(void)
{
    int src[] = {5, 2, 9, 1, 7};
    int dst[5];
    memcpy(dst, src, sizeof(src));     // 配列のコピー

    qsort(dst, 5, sizeof(dst[0]), cmp_int);
    for (int i = 0; i < 5; i++) printf("%d ", dst[i]);
    printf("\n");
    return 0;
}
```

**実行結果**

```
1 2 5 7 9 
```

## 配列の長さが実行時に決まるとき

要素数が実行時にしか分からないときは、[動的メモリ確保](./memory.html)（`malloc`）を使います。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
