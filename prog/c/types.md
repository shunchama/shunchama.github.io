---
layout: default
title: 変数とデータ型
parent: C言語：基礎
grand_parent: C言語
nav_order: 2
date: 2026-11-28
---

{% raw %}
# 変数とデータ型

## 主なデータ型

| 型 | 内容 | 目安（一般的な64bit環境） |
| --- | --- | --- |
| `char` | 文字（小さな整数） | 1バイト |
| `short` | 短い整数 | 2バイト |
| `int` | 整数 | 4バイト |
| `long` | 長い整数 | 8バイト（Linux/macOS）。Windowsでは4バイト |
| `long long` | さらに長い整数 | 8バイト |
| `float` | 単精度の浮動小数点数 | 4バイト |
| `double` | 倍精度の浮動小数点数 | 8バイト |
| `size_t` | サイズや個数を表す符号なし整数 | 8バイト |

**型の大きさは環境で異なります**。`sizeof`で確認できます。

```c
#include <stdio.h>
#include <limits.h>

int main(void)
{
    printf("char      : %zu byte\n", sizeof(char));
    printf("short     : %zu byte\n", sizeof(short));
    printf("int       : %zu byte\n", sizeof(int));
    printf("long      : %zu byte\n", sizeof(long));
    printf("long long : %zu byte\n", sizeof(long long));
    printf("float     : %zu byte\n", sizeof(float));
    printf("double    : %zu byte\n", sizeof(double));
    printf("int の範囲: %d 〜 %d\n", INT_MIN, INT_MAX);
    return 0;
}
```

**実行結果**

```
char      : 1 byte
short     : 2 byte
int       : 4 byte
long      : 8 byte
long long : 8 byte
float     : 4 byte
double    : 8 byte
int の範囲: -2147483648 〜 2147483647
```

（上の結果は、x86-64のLinuxの例です。）

## 固定幅の整数型（`stdint.h`）

サイズを明確にしたいときは、`<stdint.h>`の型を使います。

| 型 | 内容 |
| --- | --- |
| `int8_t` / `uint8_t` | 8bit整数（符号あり／なし） |
| `int32_t` / `uint32_t` | 32bit整数 |
| `int64_t` / `uint64_t` | 64bit整数 |

## `printf`の書式指定子

| 指定子 | 型 |
| --- | --- |
| `%d` | `int` |
| `%u` | `unsigned int` |
| `%ld` / `%lld` | `long` / `long long` |
| `%zu` | `size_t` |
| `%f` | `double`（`printf`では`float`も`double`に昇格される） |
| `%c` | 文字 |
| `%s` | 文字列 |
| `%x` | 16進数 |
| `%p` | ポインタ |
| `%%` | `%`そのもの |

幅や精度は、`%5d`（5桁）、`%05d`（0埋め）、`%.2f`（小数点以下2桁）のように指定します。

```c
#include <stdio.h>

int main(void)
{
    int n = 42;
    double pi = 3.14159265;
    printf("[%5d] [%-5d] [%05d]\n", n, n, n);
    printf("[%f] [%.2f] [%8.3f]\n", pi, pi, pi);
    printf("%x %X %o\n", 255, 255, 8);
    printf("%c %s\n", 'A', "text");
    return 0;
}
```

**実行結果**

```
[   42] [42   ] [00042]
[3.141593] [3.14] [   3.142]
ff FF 10
A text
```

## 型変換

- **暗黙の型変換**：式の中で、小さい型は大きい型に自動で変換される。
- **整数どうしの除算は、小数点以下が切り捨て**られる。
- 明示的に変換するには、**キャスト**（`(double)x`）を使う。

```c
#include <stdio.h>

int main(void)
{
    int a = 7, b = 2;
    printf("a / b           = %d\n", a / b);
    printf("(double)a / b   = %f\n", (double)a / b);
    printf("a %% b           = %d\n", a % b);
    return 0;
}
```

**実行結果**

```
a / b           = 3
(double)a / b   = 3.500000
a % b           = 1
```

## 符号なし整数とオーバーフロー

- **符号なし整数**（`unsigned`）の溢れは、規格で**ラップアラウンド**（剰余）と決まっている。
- **符号あり整数**の溢れは、**未定義動作**（何が起きても不思議ではない）。

```c
#include <stdio.h>
#include <limits.h>

int main(void)
{
    unsigned int u = UINT_MAX;
    u = u + 1;            // 0 に戻る（規格で保証）
    printf("UINT_MAX + 1 = %u\n", u);
    return 0;
}
```

**実行結果**

```
UINT_MAX + 1 = 0
```

## `const`と定数

- `const int N = 10;`：変更できない変数。
- `#define N 10`：プリプロセッサによる置き換え（[プリプロセッサ](./preprocessor.html)を参照）。
- `enum`：関連する整数定数をまとめる（[構造体・列挙型](./structs.html)を参照）。

## 真偽値

C99以降は、`<stdbool.h>`で`bool`、`true`、`false`が使えます。なお、C言語では**`0`が偽、`0`以外が真**として扱われます。

```c
#include <stdio.h>
#include <stdbool.h>

int main(void)
{
    bool ok = (3 > 2);
    printf("ok = %d\n", ok);
    if (5) printf("0以外は真\n");
    if (!0) printf("0は偽\n");
    return 0;
}
```

**実行結果**

```
ok = 1
0以外は真
0は偽
```
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
