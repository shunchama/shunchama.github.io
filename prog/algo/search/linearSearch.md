---
layout: default
title: 全探索（線形探索）
parent: 探索
grand_parent: アルゴリズムとデータ構造
nav_order: 1
date: 2026-11-28
---

{% raw %}
# 全探索（線形探索）

**先頭から順に、1つずつ調べていく**、最も単純な探索です。データが整列されている必要はありません。

## アルゴリズム

```c
#include <stdio.h>

// 見つかったら添字、なければ -1 を返す
int linearSearch(const int A[], int n, int key)
{
    for (int i = 0; i < n; i++) {
        if (A[i] == key) return i;
    }
    return -1;
}

int main(void)
{
    int A[] = {7, 3, 9, 1, 5};
    int n = (int)(sizeof(A) / sizeof(A[0]));

    printf("9の位置: %d\n", linearSearch(A, n, 9));
    printf("4の位置: %d\n", linearSearch(A, n, 4));
    return 0;
}
```

**実行結果**

```
9の位置: 2
4の位置: -1
```

## 計算量

| | 計算量 |
| --- | --- |
| 最良（先頭にある） | O(1) |
| 最悪・平均 | O(n) |
| 追加メモリ | O(1) |

## 番兵（ばんぺい）を使った高速化

ループのたびに、**「配列の終わりに達したか」と「一致したか」の2つ**を判定する代わりに、**末尾に探したい値（番兵）を置いておく**と、判定が1つになります。

```c
#include <stdio.h>

// A は、要素数 n + 1 の領域を持っていること（末尾に番兵を置く）
int sentinelSearch(int A[], int n, int key)
{
    int last = A[n];     // 末尾の値を保存
    A[n] = key;          // 番兵を置く
    int i = 0;
    while (A[i] != key) i++;
    A[n] = last;         // 元に戻す
    return i == n ? -1 : i;
}

int main(void)
{
    int A[6] = {7, 3, 9, 1, 5, 0};     // 最後の 0 は番兵用の領域
    printf("%d\n", sentinelSearch(A, 5, 1));
    printf("%d\n", sentinelSearch(A, 5, 8));
    return 0;
}
```

**実行結果**

```
3
-1
```

## 使いどころ

- 要素数が少ない。
- データが**整列されていない**。
- **1回しか探さない**（探索のために並べ替えるほうが、遅くなる）。

整列済みなら、[二分探索](./binarySearch.html)のほうがはるかに高速です。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
