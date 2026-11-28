---
layout: default
title: シェルソート(ShellSort)
parent: ソート
grand_parent: アルゴリズムとデータ構造
nav_order: 5
date: 2026-11-28
---

{% raw %}
# シェルソート

**挿入ソートを改良した**アルゴリズムです。挿入ソートは、**ほぼ整列済みのデータなら高速**という性質を持ちます。シェルソートは、**離れた要素どうし（間隔 *g*）で、挿入ソートを行って、大まかに整列**させ、**間隔を段階的に狭めて**、最後に間隔1（通常の挿入ソート）で仕上げます。

## アルゴリズム

1. 間隔の列 *G* = {*g*₁, *g*₂, ... , 1} を決める（例：…、40、13、4、1）。
2. 各間隔 *g* について、**間隔*g*だけ離れた要素の組**に対して、挿入ソートを行う。
3. 最後の間隔は`1`にする。

```c
#include <stdio.h>

long cnt;   // 要素の移動回数

// 間隔 g で挿入ソート
void insertionSortG(int A[], int n, int g)
{
    for (int i = g; i < n; i++) {
        int v = A[i];
        int j = i - g;
        while (j >= 0 && A[j] > v) {
            A[j + g] = A[j];
            j -= g;
            cnt++;
        }
        A[j + g] = v;
    }
}

void shellSort(int A[], int n)
{
    // Knuth の間隔列：1, 4, 13, 40, ...（g = 3g + 1）
    int g = 1;
    while (g <= n / 3) g = 3 * g + 1;

    for (; g >= 1; g /= 3) {
        insertionSortG(A, n, g);
    }
}

int main(void)
{
    int A[] = {5, 1, 4, 3, 2, 9, 7, 8, 6, 0, 15, 12, 11, 14, 13, 10};
    int n = (int)(sizeof(A) / sizeof(A[0]));

    shellSort(A, n);
    for (int i = 0; i < n; i++) printf("%d ", A[i]);
    printf("\n移動回数: %ld\n", cnt);
    return 0;
}
```

**実行結果**

```
0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 
移動回数: 18
```

## 計算量

| | 計算量 |
| --- | --- |
| 最悪 | 間隔列による（Knuthの列で約 O(n^1.5)） |
| 平均 | 間隔列による（おおよそ O(n^1.25) 〜 O(n^1.5)） |
| 追加メモリ | O(1) |
| 安定性 | **安定ではない**（離れた要素を入れ替えるため） |

間隔列の選び方で性能が変わります。**間隔が単純に2の累乗（…、4、2、1）だと、効率が悪くなる**ことが知られています。

## 挿入ソートとの比較

要素数が多く、逆順に近いデータだと、挿入ソートより、**シェルソートのほうが、移動回数が少なくなる**傾向があります。

```c
#include <stdio.h>

long cnt;

void insertionSortG(int A[], int n, int g)
{
    for (int i = g; i < n; i++) {
        int v = A[i];
        int j = i - g;
        while (j >= 0 && A[j] > v) {
            A[j + g] = A[j];
            j -= g;
            cnt++;
        }
        A[j + g] = v;
    }
}

int main(void)
{
    enum { N = 2000 };
    static int A[N], B[N];
    for (int i = 0; i < N; i++) A[i] = B[i] = N - i;      // 逆順のデータ

    cnt = 0;
    insertionSortG(A, N, 1);                               // 通常の挿入ソート
    printf("挿入ソート : %ld回\n", cnt);

    cnt = 0;
    int g = 1;
    while (g <= N / 3) g = 3 * g + 1;
    for (; g >= 1; g /= 3) insertionSortG(B, N, g);        // シェルソート
    printf("シェルソート: %ld回\n", cnt);
    return 0;
}
```

**実行結果**

```
挿入ソート : 1999000回
シェルソート: 7284回
```

関連：[挿入ソート](./insertionSort.html)、[安定ソート](./stableSort.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
