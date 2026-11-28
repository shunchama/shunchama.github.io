---
layout: default
title: 演算子と制御構文
parent: C言語：基礎
grand_parent: C言語
nav_order: 3
date: 2026-11-28
---

{% raw %}
# 演算子と制御構文

## 演算子

| 種類 | 演算子 | 例 |
| --- | --- | --- |
| 算術 | `+ - * / %` | `a % b`（剰余） |
| 比較 | `== != < > <= >=` | `a == b` |
| 論理 | `&& \|\| !` | `a > 0 && b > 0` |
| ビット | `& \| ^ ~ << >>` | `x << 2` |
| 代入 | `= += -= *= /= %=` | `x += 3` |
| インクリメント | `++ --` | `i++`（後置）、`++i`（前置） |
| 条件（三項） | `? :` | `a > b ? a : b` |

### 注意点

- `=`は代入、`==`は比較。**`if (a = 3)`は代入になる**ので注意（`-Wall`で警告される）。
- **同じ式の中で、同じ変数を2回使って変更しない**（`printf("%d %d", i++, i)`は未定義動作）。
- `&&`と`||`は**短絡評価**。左だけで結果が決まれば、右は評価されない。
- 整数の除算は切り捨て。負の数の剰余の符号は、割られる数に従う（C99以降）。

```c
#include <stdio.h>

int main(void)
{
    int a = 6, b = 3;
    printf("%d\n", a > b ? a : b);        // 大きい方
    printf("%d %d\n", a & b, a | b);        // ビット演算
    printf("%d %d\n", a << 1, a >> 1);      // シフト
    int i = 5;
    printf("%d\n", i++);                    // 5（使った後に増える）
    printf("%d\n", i);                      // 6
    printf("%d\n", -7 % 3);                 // -1
    return 0;
}
```

**実行結果**

```
6
2 7
12 3
5
6
-1
```

## if文

```c
#include <stdio.h>

int main(void)
{
    int score = 72;
    if (score >= 80) {
        printf("A\n");
    } else if (score >= 60) {
        printf("B\n");
    } else {
        printf("C\n");
    }
    return 0;
}
```

**実行結果**

```
B
```

## switch文

`break`を書かないと、**次のcaseに処理が続く（フォールスルー）**。

```c
#include <stdio.h>

int main(void)
{
    int day = 6;
    switch (day) {
    case 6:
    case 7:
        printf("休日\n");
        break;
    case 1: case 2: case 3: case 4: case 5:
        printf("平日\n");
        break;
    default:
        printf("不正な値\n");
    }
    return 0;
}
```

**実行結果**

```
休日
```

## 繰り返し

```c
#include <stdio.h>

int main(void)
{
    // for
    int sum = 0;
    for (int i = 1; i <= 10; i++) {
        sum += i;
    }
    printf("1〜10の合計: %d\n", sum);

    // while
    int n = 1;
    while (n < 100) {
        n *= 2;
    }
    printf("100以上になる最初の2の累乗: %d\n", n);

    // do-while（最低1回は実行される）
    int k = 10;
    do {
        printf("k = %d\n", k);
        k++;
    } while (k < 10);

    // break / continue
    for (int i = 1; i <= 10; i++) {
        if (i % 2 == 0) continue;   // 偶数は飛ばす
        if (i > 7) break;           // 7を超えたら終了
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}
```

**実行結果**

```
1〜10の合計: 55
100以上になる最初の2の累乗: 128
k = 10
1 3 5 7 
```

## 例題：FizzBuzz

```c
#include <stdio.h>

int main(void)
{
    for (int i = 1; i <= 15; i++) {
        if (i % 15 == 0)      printf("FizzBuzz\n");
        else if (i % 3 == 0)  printf("Fizz\n");
        else if (i % 5 == 0)  printf("Buzz\n");
        else                  printf("%d\n", i);
    }
    return 0;
}
```

**実行結果**

```
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

## 例題：素数の判定

```c
#include <stdio.h>

int is_prime(int n)
{
    if (n < 2) return 0;
    for (int d = 2; d * d <= n; d++) {
        if (n % d == 0) return 0;
    }
    return 1;
}

int main(void)
{
    for (int n = 1; n <= 30; n++) {
        if (is_prime(n)) printf("%d ", n);
    }
    printf("\n");
    return 0;
}
```

**実行結果**

```
2 3 5 7 11 13 17 19 23 29 
```

## goto

`goto`は、**複数のリソースを確保する関数の、エラー時の後始末**など、限られた場面でのみ使われます。通常は使いません。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
