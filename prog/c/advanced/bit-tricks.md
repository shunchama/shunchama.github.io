---
layout: default
title: ビット操作とデータ表現
parent: C言語：中上級テクニック
grand_parent: C言語
nav_order: 5
date: 2026-11-28
---

{% raw %}
# ビット操作とデータ表現

## 基本のイディオム

| 操作 | 式 |
| --- | --- |
| `n`ビット目を立てる | `x \| (1u << n)` |
| `n`ビット目を下ろす | `x & ~(1u << n)` |
| `n`ビット目を反転する | `x ^ (1u << n)` |
| `n`ビット目を調べる | `(x >> n) & 1u` |
| 下位`k`ビットを取り出す | `x & ((1u << k) - 1)` |
| 最下位の1のビットだけを残す | `x & -x` |
| 最下位の1のビットを消す | `x & (x - 1)` |
| 2の冪か（`x > 0`） | `(x & (x - 1)) == 0` |

**符号付き整数のシフトには、注意が必要**です（負の数の左シフトは未定義、右シフトは実装定義）。ビット操作は、**`unsigned`で行う**のが基本です。

```c
#include <stdio.h>
#include <stdint.h>

static void print_bits(uint8_t x)
{
    for (int i = 7; i >= 0; i--) putchar((x >> i) & 1 ? '1' : '0');
}

int main(void)
{
    uint8_t x = 0x2C;                 // 00101100
    printf("x        = "); print_bits(x); printf("\n");
    printf("bit2 立てる = "); print_bits(x | (1u << 0)); printf("\n");
    printf("bit3 下ろす = "); print_bits(x & ~(1u << 3)); printf("\n");
    printf("最下位の1  = "); print_bits(x & -x); printf("\n");
    printf("最下位を消す = "); print_bits(x & (x - 1)); printf("\n");
    printf("16は2の冪? %d / 12は? %d\n", (16 & 15) == 0, (12 & 11) == 0);
    return 0;
}
```

**実行結果**

```
x        = 00101100
bit2 立てる = 00101101
bit3 下ろす = 00100100
最下位の1  = 00000100
最下位を消す = 00101000
16は2の冪? 1 / 12は? 0
```

## ビットフラグ

**複数のオン／オフの状態を、1つの整数にまとめる**方法です。

```c
#include <stdio.h>

enum {
    PERM_READ  = 1u << 0,
    PERM_WRITE = 1u << 1,
    PERM_EXEC  = 1u << 2,
};

static void show(unsigned p)
{
    printf("%c%c%c\n", p & PERM_READ ? 'r' : '-', p & PERM_WRITE ? 'w' : '-', p & PERM_EXEC ? 'x' : '-');
}

int main(void)
{
    unsigned p = PERM_READ | PERM_WRITE;
    show(p);
    p |= PERM_EXEC;            // 追加
    show(p);
    p &= ~PERM_WRITE;          // 削除
    show(p);
    return 0;
}
```

**実行結果**

```
rw-
rwx
r-x
```

## ビットの数え方と、組み込み関数

GCC/Clangには、**CPUの専用命令を使う組み込み関数**があります（**標準ではありません**）。

| 関数 | 内容 |
| --- | --- |
| `__builtin_popcount(x)` | 立っているビットの数 |
| `__builtin_clz(x)` | 先頭の0のビットの数（`x != 0`） |
| `__builtin_ctz(x)` | 末尾の0のビットの数（`x != 0`） |
| `__builtin_add_overflow(a, b, &r)` | **オーバーフローを検出**して加算 |

```c
#include <stdio.h>
#include <limits.h>

// 標準だけで書いた popcount（Brian Kernighan の方法）：立っているビットの数だけ繰り返す
static int popcount_std(unsigned x)
{
    int c = 0;
    while (x) { x &= x - 1; c++; }
    return c;
}

int main(void)
{
    unsigned x = 0xF0F0u;
    printf("popcount: %d %d\n", popcount_std(x), __builtin_popcount(x));
    printf("clz=%d ctz=%d\n", __builtin_clz(8u), __builtin_ctz(8u));

    int r;
    if (__builtin_add_overflow(INT_MAX, 1, &r)) printf("オーバーフローを検出\n");
    return 0;
}
```

**実行結果**

```
popcount: 8 8
clz=28 ctz=3
オーバーフローを検出
```

## ビット集合：集合演算を高速に

要素数が少ない（64個まで）集合は、`uint64_t`1つで表せ、**和・積・差が、1命令**になります。

```c
#include <stdio.h>
#include <stdint.h>

typedef uint64_t Set;

static Set set_add(Set s, int i) { return s | (1ULL << i); }
static int set_has(Set s, int i) { return (s >> i) & 1; }

static void set_print(const char *name, Set s)
{
    printf("%s = {", name);
    int first = 1;
    for (int i = 0; i < 64; i++) if (set_has(s, i)) { printf(first ? "%d" : ", %d", i); first = 0; }
    printf("}\n");
}

int main(void)
{
    Set a = 0, b = 0;
    for (int i = 0; i < 10; i += 2) a = set_add(a, i);       // 0 2 4 6 8
    for (int i = 0; i < 10; i += 3) b = set_add(b, i);       // 0 3 6 9
    set_print("A", a);
    set_print("B", b);
    set_print("A∪B", a | b);
    set_print("A∩B", a & b);
    set_print("A−B", a & ~b);
    return 0;
}
```

**実行結果**

```
A = {0, 2, 4, 6, 8}
B = {0, 3, 6, 9}
A∪B = {0, 2, 3, 4, 6, 8, 9}
A∩B = {0, 6}
A−B = {2, 4, 8}
```

## 全部分集合の列挙

ビットで「その要素を選ぶか」を表すと、**`0`から`2^n - 1`までの整数**が、すべての部分集合に対応します。

```c
#include <stdio.h>

int main(void)
{
    const char *items[] = {"A", "B", "C"};
    int n = 3;
    for (int mask = 0; mask < (1 << n); mask++) {
        printf("{");
        for (int i = 0; i < n; i++) if (mask >> i & 1) printf("%s", items[i]);
        printf("}\n");
    }
    return 0;
}
```

**実行結果**

```
{}
{A}
{B}
{AB}
{C}
{AC}
{BC}
{ABC}
```

## エンディアン（バイト順）

多バイトの整数を、**メモリにどの順で置くか**の違いです。**リトルエンディアン**（x86、ARMの多く）は、下位のバイトが先、**ビッグエンディアン**（ネットワークバイトオーダー）は、上位のバイトが先です。

```c
#include <stdio.h>
#include <stdint.h>

int main(void)
{
    uint32_t x = 0x12345678;
    unsigned char *p = (unsigned char *)&x;      // char* は、別名として許される
    printf("メモリ上の並び: %02X %02X %02X %02X\n", p[0], p[1], p[2], p[3]);
    printf("%s\n", p[0] == 0x78 ? "リトルエンディアン" : "ビッグエンディアン");

    // バイト順に依存しない書き方：シフトで取り出す
    unsigned char buf[4];
    buf[0] = x >> 24; buf[1] = x >> 16; buf[2] = x >> 8; buf[3] = x;   // ビッグエンディアンで書き出す
    printf("書き出し: %02X %02X %02X %02X\n", buf[0], buf[1], buf[2], buf[3]);
    return 0;
}
```

**実行結果**

```
メモリ上の並び: 78 56 34 12
リトルエンディアン
書き出し: 12 34 56 78
```

**ファイルや通信でバイナリを扱うときは、バイト順を決めて、シフトで組み立てる**のが安全です（構造体をそのまま書き出すと、パディングとバイト順に依存します）。

## ビットフィールド

構造体のメンバに**ビット幅を指定**できます。ただし、**並び順やパディングは実装依存**で、通信プロトコルなどの外部仕様には向きません（シフトとマスクを使います）。

```c
#include <stdio.h>

typedef struct {
    unsigned int r : 5;
    unsigned int g : 6;
    unsigned int b : 5;
} Rgb565;

int main(void)
{
    Rgb565 c = {.r = 31, .g = 0, .b = 31};
    printf("r=%u g=%u b=%u / sizeof=%zu\n", c.r, c.g, c.b, sizeof(c));
    return 0;
}
```

**実行結果**

```
r=31 g=0 b=31 / sizeof=4
```

## 固定小数点数

浮動小数点数を使えない環境（組み込み）では、**整数で小数を表します**（例：Q16.16形式。上位16ビットが整数部、下位16ビットが小数部）。

```c
#include <stdio.h>
#include <stdint.h>

typedef int32_t fix16;                            // Q16.16
#define FIX(x)   ((fix16)((x) * 65536))
#define TO_DBL(x) ((double)(x) / 65536.0)

static fix16 fix_mul(fix16 a, fix16 b) { return (fix16)(((int64_t)a * b) >> 16); }

int main(void)
{
    fix16 a = FIX(1.5), b = FIX(2.25);
    printf("%.4f + %.4f = %.4f\n", TO_DBL(a), TO_DBL(b), TO_DBL(a + b));
    printf("%.4f * %.4f = %.4f\n", TO_DBL(a), TO_DBL(b), TO_DBL(fix_mul(a, b)));
    return 0;
}
```

**実行結果**

```
1.5000 + 2.2500 = 3.7500
1.5000 * 2.2500 = 3.3750
```
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
