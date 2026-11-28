---
layout: default
title: 標準ライブラリ早見表
parent: C言語：基礎
grand_parent: C言語
nav_order: 12
date: 2026-11-28
---

{% raw %}
# 標準ライブラリ早見表

よく使う関数を、ヘッダごとにまとめます。詳細は、`man 3 関数名`（Linux/macOS）で調べられます。

## `<stdio.h>`：入出力

| 関数 | 内容 |
| --- | --- |
| `printf` / `fprintf` / `snprintf` | 書式付き出力（標準出力／ファイル／文字列） |
| `scanf` / `sscanf` | 書式付き入力（標準入力／文字列から） |
| `fgets` / `fputs` | 1行の入力／出力 |
| `getchar` / `putchar` | 1文字の入出力 |
| `fopen` / `fclose` | ファイルを開く／閉じる（[ファイル操作](./file.html)） |
| `fread` / `fwrite` | バイナリの読み書き |
| `fseek` / `ftell` / `rewind` | ファイル位置の操作 |
| `perror` | エラーメッセージの表示 |

## `<stdlib.h>`：汎用

| 関数 | 内容 |
| --- | --- |
| `malloc` / `calloc` / `realloc` / `free` | メモリ確保（[動的メモリ確保](./memory.html)） |
| `exit` / `abort` / `atexit` | 終了処理 |
| `strtol` / `strtod` | 文字列→数値（エラー検査つき） |
| `abs` / `labs` | 絶対値 |
| `rand` / `srand` | 疑似乱数 |
| `qsort` / `bsearch` | ソート／二分探索 |
| `getenv` | 環境変数の取得 |

## `<string.h>`：文字列とメモリ

`strlen` `strcmp` `strncmp` `strcpy` `strncpy` `strcat` `strchr` `strrchr` `strstr` `strtok` `memcpy` `memmove` `memset` `memcmp`。詳細は、[文字列](./strings.html)を参照。

## `<math.h>`：数学（`-lm`でリンク）

| 関数 | 内容 |
| --- | --- |
| `sqrt` / `cbrt` | 平方根／立方根 |
| `pow(x, y)` | `x`の`y`乗 |
| `sin` / `cos` / `tan` / `atan2` | 三角関数（ラジアン） |
| `exp` / `log` / `log10` | 指数／自然対数／常用対数 |
| `floor` / `ceil` / `round` | 切り捨て／切り上げ／四捨五入 |
| `fabs` | 浮動小数点数の絶対値 |

## `<ctype.h>`：文字の分類

`isdigit` `isalpha` `isalnum` `isspace` `isupper` `islower` `toupper` `tolower`

## `<time.h>`：時刻

| 関数 | 内容 |
| --- | --- |
| `time` | 現在の時刻（エポック秒） |
| `clock` | プログラムのCPU時間（処理時間の計測に） |
| `localtime` / `gmtime` | 時刻の構造体への変換 |
| `strftime` | 時刻の書式付き文字列化 |

## `<limits.h>` / `<float.h>` / `<stdint.h>`

| 定数・型 | 内容 |
| --- | --- |
| `INT_MAX` / `INT_MIN` / `LONG_MAX` | 整数の上限・下限 |
| `DBL_EPSILON` | 倍精度の計算の最小誤差 |
| `int32_t` / `uint64_t` | 固定幅の整数型 |
| `SIZE_MAX` | `size_t`の最大値 |

## `<errno.h>` / `<assert.h>`

- `errno`：直前のエラーの番号。`strerror(errno)`で文字列にできる。
- `assert(条件)`：条件が偽なら、プログラムを停止する。デバッグ用（`-DNDEBUG`で無効になる）。

## 使用例

```c
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>

typedef struct { const char *name; int score; } Rec;

static int by_score_desc(const void *a, const void *b)
{
    const Rec *x = a, *y = b;
    return (y->score > x->score) - (y->score < x->score);
}

static int cmp_int(const void *a, const void *b)
{
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

int main(void)
{
    // 数学
    printf("sqrt(2)=%.4f pow(2,10)=%.0f round(2.5)=%.0f\n", sqrt(2.0), pow(2, 10), round(2.5));

    // qsort で構造体をソート（点数の高い順）
    Rec r[] = {{"A", 70}, {"B", 95}, {"C", 82}};
    qsort(r, 3, sizeof(r[0]), by_score_desc);
    for (int i = 0; i < 3; i++) printf("%s:%d ", r[i].name, r[i].score);
    printf("\n");

    // bsearch：整列済みの配列から二分探索する
    int a[] = {1, 3, 5, 7, 9};
    int key = 7;
    int *found = bsearch(&key, a, 5, sizeof(a[0]), cmp_int);
    if (found != NULL) printf("見つかった: 添字=%td\n", found - a);

    // 処理時間の計測
    clock_t t0 = clock();
    volatile long s = 0;
    for (long i = 0; i < 1000000; i++) s += i;
    double ms = (double)(clock() - t0) * 1000.0 / CLOCKS_PER_SEC;
    printf("計測できた: %s\n", ms >= 0 ? "yes" : "no");
    return 0;
}
```

**実行結果**

```
sqrt(2)=1.4142 pow(2,10)=1024 round(2.5)=3
B:95 C:82 A:70 
見つかった: 添字=3
計測できた: yes
```
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
