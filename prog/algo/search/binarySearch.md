---
layout: default
title: 二分探索
parent: 探索
grand_parent: アルゴリズムとデータ構造
nav_order: 2
date: 2026-11-28
---

{% raw %}
# 二分探索

**整列済みの配列**で、**探す範囲を、毎回半分にしながら絞り込む**探索です。

## アルゴリズム

1. 範囲の**真ん中の要素**を見る。
2. 探す値と**等しければ**、終了。
3. 探す値が**小さければ**、左半分を、**大きければ**右半分を、次の範囲にする。
4. 範囲が空になったら、**見つからない**。

```c
#include <stdio.h>

// 整列済み（昇順）の A から key を探す。見つかったら添字、なければ -1
int binarySearch(const int A[], int n, int key)
{
    int lo = 0, hi = n - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2;      // (lo + hi) / 2 は、オーバーフローの恐れがある
        if (A[mid] == key) return mid;
        if (A[mid] < key) lo = mid + 1;
        else              hi = mid - 1;
    }
    return -1;
}

int main(void)
{
    int A[] = {1, 3, 5, 7, 9, 11, 13};
    int n = (int)(sizeof(A) / sizeof(A[0]));

    printf("7の位置: %d\n", binarySearch(A, n, 7));
    printf("8の位置: %d\n", binarySearch(A, n, 8));
    return 0;
}
```

**実行結果**

```
7の位置: 3
8の位置: -1
```

## 計算量

| | 計算量 |
| --- | --- |
| 時間 | **O(log n)**（100万件でも、約20回の比較） |
| 追加メモリ | O(1) |
| 前提 | **整列済み**であること |

## 実装の注意点

- **`mid = (lo + hi) / 2`は、`lo + hi`が`int`の範囲を超えるとバグ**になる。`lo + (hi - lo) / 2`と書く。
- **ループの条件**（`lo <= hi`か`lo < hi`）と、**範囲の更新**（`mid + 1`か`mid`か）を、組み合わせて整合させる。1つずれると、無限ループや、見落としが起こる。

## 応用：条件を満たす最初の位置（lower bound）

重複する値があるときに、**「`key`以上の、最初の位置」**を求めます。範囲を`[lo, hi)`（`hi`は含まない）で考えると書きやすくなります。

```c
#include <stdio.h>

// key 以上の最初の位置を返す（すべて key より小さければ n）
int lowerBound(const int A[], int n, int key)
{
    int lo = 0, hi = n;            // 探索範囲は [lo, hi)
    while (lo < hi) {
        int mid = lo + (hi - lo) / 2;
        if (A[mid] < key) lo = mid + 1;
        else              hi = mid;
    }
    return lo;
}

int main(void)
{
    int A[] = {1, 2, 2, 2, 5, 8};
    int n = (int)(sizeof(A) / sizeof(A[0]));

    int first = lowerBound(A, n, 2);          // 2 の最初の位置
    int after = lowerBound(A, n, 3);          // 2 の最後の次の位置
    printf("2の個数: %d（位置 %d 〜 %d）\n", after - first, first, after - 1);
    printf("4以上の最初: A[%d]=%d\n", lowerBound(A, n, 4), A[lowerBound(A, n, 4)]);
    return 0;
}
```

**実行結果**

```
2の個数: 3（位置 1 〜 3）
4以上の最初: A[4]=5
```

## 標準ライブラリ

- C言語：`bsearch`（`<stdlib.h>`）
- Java：`Arrays.binarySearch`、`Collections.binarySearch`

## 応用：答えを二分探索する

「**ある値が条件を満たすか**」を判定でき、条件が**単調**（小さいうちはNG、大きくなるとOKに変わる）なら、**答えの値そのもの**を二分探索で求められます（例：平方根、「最小の〜を求めよ」型の問題）。

```c
#include <stdio.h>

// 平方根（整数部分）を、二分探索で求める
long isqrt(long n)
{
    long lo = 0, hi = n;
    while (lo < hi) {
        long mid = lo + (hi - lo + 1) / 2;
        if (mid <= n / mid) lo = mid;      // mid*mid <= n を、オーバーフローなしで判定
        else                hi = mid - 1;
    }
    return lo;
}

int main(void)
{
    printf("%ld %ld %ld\n", isqrt(16), isqrt(17), isqrt(1000000000000L));
    return 0;
}
```

**実行結果**

```
4 4 1000000
```
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
