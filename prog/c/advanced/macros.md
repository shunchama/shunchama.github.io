---
layout: default
title: マクロと言語機能の活用
parent: C言語：中上級テクニック
grand_parent: C言語
nav_order: 4
date: 2026-11-28
---

{% raw %}
# マクロと言語機能の活用

[プリプロセッサ](../preprocessor.html)の基本を踏まえて、**実務で使われるテクニック**を紹介します。

## 1. `do { ... } while (0)`イディオム

**複数の文を含むマクロ**は、`if`文の後ろで使うと壊れます。`do { ... } while (0)`で包むと、**1つの文**として扱えます。

```c
#include <stdio.h>

#define BAD_SWAP(a, b)  int t = a; a = b; b = t
#define SWAP(a, b)      do { int t_ = (a); (a) = (b); (b) = t_; } while (0)

int main(void)
{
    int x = 1, y = 2;
    if (x < y)
        SWAP(x, y);          // do-while のおかげで、if の直後に置ける
    else
        printf("not swapped\n");
    printf("%d %d\n", x, y);
    return 0;
}
```

**実行結果**

```
2 1
```

## 2. 文字列化（`#`）とトークン連結（`##`）

```c
#include <stdio.h>

#define SHOW(expr)  printf("%s = %d\n", #expr, (expr))      // # : 式を文字列にする
#define COUNTER(n)  int counter_##n = n                      // ## : 識別子を連結する

int main(void)
{
    int a = 3, b = 4;
    SHOW(a + b);
    SHOW(a * b + 1);

    COUNTER(7);
    printf("%d\n", counter_7);
    return 0;
}
```

**実行結果**

```
a + b = 7
a * b + 1 = 13
7
```

## 3. 可変長引数マクロ（`__VA_ARGS__`）

ログ出力のマクロでよく使われます。`__FILE__`、`__LINE__`、`__func__`と組み合わせると、**呼び出し位置**が分かります。

```c
#include <stdio.h>

#define LOG(fmt, ...) \
    fprintf(stdout, "[%s:%d %s] " fmt "\n", __FILE__, __LINE__, __func__, __VA_ARGS__)

// 引数が0個のときも使えるように、##__VA_ARGS__ は GNU 拡張。C23 では __VA_OPT__ が標準
#define LOG0(msg) LOG("%s", msg)

int main(void)
{
    LOG("x=%d y=%d", 1, 2);
    LOG0("引数なしのメッセージ");
    return 0;
}
```

**実行結果**

```
[a.c:11 main] x=1 y=2
[a.c:12 main] 引数なしのメッセージ
```

## 4. X-マクロ

**データの一覧を1か所に定義**し、それを使って、**列挙型、文字列の表、関数などを自動生成**する方法です。追加漏れを防げます。

```c
#include <stdio.h>

// 一覧は、ここだけに書く
#define COLOR_LIST(X) \
    X(RED,   0xFF0000) \
    X(GREEN, 0x00FF00) \
    X(BLUE,  0x0000FF)

// 1) 列挙型を生成
#define AS_ENUM(name, value) COLOR_##name,
typedef enum { COLOR_LIST(AS_ENUM) COLOR_COUNT } Color;

// 2) 名前の表を生成
#define AS_NAME(name, value) #name,
static const char *color_names[] = { COLOR_LIST(AS_NAME) };

// 3) 値の表を生成
#define AS_VALUE(name, value) value,
static const unsigned color_values[] = { COLOR_LIST(AS_VALUE) };

int main(void)
{
    for (int i = 0; i < COLOR_COUNT; i++) {
        printf("%d: %-5s #%06X\n", i, color_names[i], color_values[i]);
    }
    return 0;
}
```

**実行結果**

```
0: RED   #FF0000
1: GREEN #00FF00
2: BLUE  #0000FF
```

色を1つ追加するときは、`COLOR_LIST`の1行を足すだけで、列挙型、名前、値のすべてが更新されます。

## 5. コンパイル時のチェック：`static_assert`（C11）

**実行前に、前提条件を検査**します。構造体のサイズや、型の大きさの前提を、コードに書いておけます。

```c
#include <stdio.h>
#include <assert.h>
#include <stdint.h>

typedef struct { uint32_t id; uint32_t flags; } Header;

static_assert(sizeof(Header) == 8, "Header は 8 バイトでなければならない");
static_assert(sizeof(int) >= 4, "int は 4 バイト以上を前提とする");

int main(void)
{
    printf("OK: sizeof(Header)=%zu\n", sizeof(Header));
    return 0;
}
```

**実行結果**

```
OK: sizeof(Header)=8
```

## 6. 複合リテラルと指示付き初期化子（C99）

```c
#include <stdio.h>

typedef struct { int x, y; } Point;

static void print_point(Point p) { printf("(%d, %d)\n", p.x, p.y); }
static int sum(const int *a, int n) { int s = 0; for (int i = 0; i < n; i++) s += a[i]; return s; }

int main(void)
{
    print_point((Point){.x = 3, .y = 4});               // 複合リテラル：一時的な構造体を、その場で作る
    printf("%d\n", sum((int[]){1, 2, 3, 4}, 4));        // 一時的な配列

    // 指示付き初期化子：読みやすく、順序に依存しない
    int table[10] = {[0] = 1, [5] = 6, [9] = 10};
    for (int i = 0; i < 10; i++) printf("%d ", table[i]);
    printf("\n");
    return 0;
}
```

**実行結果**

```
(3, 4)
10
1 0 0 0 0 6 0 0 0 10 
```

## 7. `static inline`関数とマクロの使い分け

| 方法 | 型検査 | 引数の多重評価 | デバッグ |
| --- | --- | --- | --- |
| マクロ | なし | **起こる** | 難しい |
| `static inline`関数 | **あり** | 起こらない | 容易 |

**可能なら`static inline`関数**を使います。マクロが必要なのは、**型に依存しない処理、`#`や`##`、`__FILE__`などの利用、コード生成**の場面です。

## 8. `_Generic`による型別の処理

```c
#include <stdio.h>
#include <math.h>

#define ABS(x) _Generic((x), int: abs_i, long: abs_l, double: fabs)(x)

static int  abs_i(int x)   { return x < 0 ? -x : x; }
static long abs_l(long x)  { return x < 0 ? -x : x; }

int main(void)
{
    printf("%d %ld %.1f\n", ABS(-3), ABS(-4L), ABS(-2.5));
    return 0;
}
```

**実行結果**

```
3 4 2.5
```

詳しくは、[ジェネリックなデータ構造](./generic-containers.html)を参照してください。

## 9. GNU拡張（`typeof`、文式）

GCCとClangは、**`typeof`**と**文式（`({ ... })`）**を使った、型安全なマクロをサポートします（**C標準ではなく、可搬性は下がります**。C23では`typeof`が標準になりました）。

```c
#include <stdio.h>

#define MAX(a, b) ({ typeof(a) _a = (a); typeof(b) _b = (b); _a > _b ? _a : _b; })

int main(void)
{
    int i = 3;
    printf("%d\n", MAX(i++, 2));        // i++ は 1 回しか評価されない
    printf("%d\n", i);
    printf("%.1f\n", MAX(1.5, 2.5));
    return 0;
}
```

**実行結果**

```
3
4
2.5
```

## 10. マクロの落とし穴（まとめ）

- **引数と全体を括弧で囲む**。
- **引数の副作用**（`i++`）に注意する。
- **`;`を、マクロの中に含めない**（呼び出し側が付ける）。
- 複数文は**`do { } while (0)`**。
- マクロ名は**大文字**にして、関数と区別する。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
