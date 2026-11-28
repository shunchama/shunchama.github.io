---
layout: default
title: ポインタの応用技法
parent: C言語：中上級テクニック
grand_parent: C言語
nav_order: 1
date: 2026-11-28
---

{% raw %}
# ポインタの応用技法

基本のポインタ（[ポインタ](../pointers.html)）を理解している前提で、**設計に使うテクニック**を紹介します。

## 1. コールバックとコンテキスト（`void *`）

関数ポインタだけでは、**呼び出し側の状態**を渡せません。**`void *ctx`**を一緒に渡す設計が、標準的な書き方です（`qsort_r`、`pthread_create`、GUIライブラリなど）。

```c
#include <stdio.h>

typedef void (*visit_fn)(int value, void *ctx);

static void for_each(const int *a, int n, visit_fn fn, void *ctx)
{
    for (int i = 0; i < n; i++) fn(a[i], ctx);
}

typedef struct { long sum; int count; } Stats;

static void accumulate(int v, void *ctx)
{
    Stats *s = ctx;                  // void* を元の型に戻す
    s->sum += v;
    s->count++;
}

static void print_with_prefix(int v, void *ctx)
{
    printf("%s%d\n", (const char *)ctx, v);
}

int main(void)
{
    int a[] = {3, 1, 4, 1, 5};
    Stats st = {0, 0};
    for_each(a, 5, accumulate, &st);
    printf("合計=%ld 個数=%d\n", st.sum, st.count);
    for_each(a, 2, print_with_prefix, "値: ");
    return 0;
}
```

**実行結果**

```
合計=14 個数=5
値: 3
値: 1
```

## 2. 関数ポインタのテーブル（ディスパッチ）

`switch`の代わりに、**関数ポインタの配列**で分岐すると、追加が容易になります。

```c
#include <stdio.h>
#include <string.h>

typedef int (*op_fn)(int, int);

static int add(int a, int b) { return a + b; }
static int sub(int a, int b) { return a - b; }
static int mul(int a, int b) { return a * b; }

static const struct { const char *name; op_fn fn; } ops[] = {
    {"add", add}, {"sub", sub}, {"mul", mul},
};

int main(void)
{
    const char *cmds[] = {"mul", "add", "div"};
    for (int i = 0; i < 3; i++) {
        op_fn f = NULL;
        for (size_t k = 0; k < sizeof(ops) / sizeof(ops[0]); k++) {
            if (strcmp(cmds[i], ops[k].name) == 0) f = ops[k].fn;
        }
        if (f) printf("%s(6, 3) = %d\n", cmds[i], f(6, 3));
        else   printf("%s: 未対応の操作\n", cmds[i]);
    }
    return 0;
}
```

**実行結果**

```
mul(6, 3) = 18
add(6, 3) = 9
div: 未対応の操作
```

## 3. 擬似オブジェクト指向（関数ポインタを持つ構造体）

構造体に**関数ポインタを持たせる**と、**多態性（ポリモーフィズム）**を表現できます。Linuxカーネルの`file_operations`が、この方式です。

```c
#include <stdio.h>

#define PI 3.14159265358979323846     // M_PI は POSIX の拡張で、C標準ではない

typedef struct Shape Shape;
struct Shape {
    double (*area)(const Shape *self);        // 仮想関数に相当
    const char *name;
};

typedef struct { Shape base; double r; } Circle;       // 先頭メンバが Shape
typedef struct { Shape base; double w, h; } Rect;

static double circle_area(const Shape *s) { return PI * ((const Circle *)s)->r * ((const Circle *)s)->r; }
static double rect_area(const Shape *s)   { return ((const Rect *)s)->w * ((const Rect *)s)->h; }

int main(void)
{
    Circle c = {{circle_area, "circle"}, 1.0};
    Rect   r = {{rect_area, "rect"}, 3.0, 4.0};
    const Shape *shapes[] = {&c.base, &r.base};
    for (int i = 0; i < 2; i++) {
        printf("%s: %.2f\n", shapes[i]->name, shapes[i]->area(shapes[i]));
    }
    return 0;
}
```

**実行結果**

```
circle: 3.14
rect: 12.00
```

**構造体の先頭メンバのアドレスは、構造体自体のアドレスと一致する**ことを利用した、継承のような書き方です。

## 4. 不透明ポインタ（カプセル化）

ヘッダには**型の宣言だけ**を書き、**定義は`.c`の中に隠す**ことで、利用者がメンバに触れないようにできます。

**stack.h**

```c
typedef struct Stack Stack;          // 不完全型：中身は非公開

Stack *stack_new(void);
void   stack_free(Stack *s);
int    stack_push(Stack *s, int v);
int    stack_pop(Stack *s, int *out);
```

**stack.c**

```c
#include "stack.h"
#include <stdlib.h>

struct Stack {                       // 定義は、ここだけ
    int *data;
    size_t size, cap;
};
```

利用者は、`Stack *`のポインタしか扱えません。**実装を変更しても、利用側の再コンパイルが不要**になります。

## 5. 柔軟な配列メンバ（Flexible Array Member）

構造体の末尾に、**長さが可変の配列**を持たせ、**1回の`malloc`で確保**できます（C99）。

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    size_t len;
    char data[];          // 柔軟な配列メンバ（サイズは sizeof に含まれない）
} Str;

static Str *str_new(const char *s)
{
    size_t n = strlen(s);
    Str *p = malloc(sizeof(*p) + n + 1);      // 本体と文字列を、まとめて確保
    if (p == NULL) return NULL;
    p->len = n;
    memcpy(p->data, s, n + 1);
    return p;
}

int main(void)
{
    Str *s = str_new("flexible");
    printf("%s (%zu文字) sizeof(Str)=%zu\n", s->data, s->len, sizeof(Str));
    free(s);                                   // 1回の free で解放できる
    return 0;
}
```

**実行結果**

```
flexible (8文字) sizeof(Str)=8
```

## 6. `offsetof`と`container_of`

**メンバへのポインタから、それを含む構造体のポインタ**を求めます。**侵入型リスト**（intrusive list）などで使われる、Linuxカーネルの定番のテクニックです。

```c
#include <stdio.h>
#include <stddef.h>

#define container_of(ptr, type, member) \
    ((type *)((char *)(ptr) - offsetof(type, member)))

typedef struct ListHead { struct ListHead *next; } ListHead;

typedef struct {
    int id;
    const char *name;
    ListHead link;        // リストのつなぎ部分を、構造体に埋め込む
} Task;

int main(void)
{
    Task t3 = {3, "third", {NULL}};
    Task t2 = {2, "second", {&t3.link}};
    Task t1 = {1, "first", {&t2.link}};

    for (ListHead *p = &t1.link; p != NULL; p = p->next) {
        Task *t = container_of(p, Task, link);     // link から Task に戻す
        printf("%d: %s\n", t->id, t->name);
    }
    return 0;
}
```

**実行結果**

```
1: first
2: second
3: third
```

**同じ構造体を、複数のリストに入れる**（`link`を複数持つ）ことも、追加の`malloc`なしで可能になります。

## 7. `restrict`（別名がないことの約束）

`restrict`は、**「そのポインタを通してだけ、その領域にアクセスする」**という約束です。コンパイラが、より強く最適化できます。約束を破ると、未定義動作です。`memcpy`は`restrict`、`memmove`は重なっても動く、という違いも、これに由来します。

```c
#include <stdio.h>
#include <string.h>

static void add_arrays(int *restrict dst, const int *restrict a, const int *restrict b, int n)
{
    for (int i = 0; i < n; i++) dst[i] = a[i] + b[i];     // dst と a, b は、重ならない約束
}

int main(void)
{
    int a[] = {1, 2, 3}, b[] = {10, 20, 30}, c[3];
    add_arrays(c, a, b, 3);
    printf("%d %d %d\n", c[0], c[1], c[2]);

    char s[] = "abcdef";
    memmove(s + 2, s, 4);              // 重なる領域は、memmove
    printf("%s\n", s);
    return 0;
}
```

**実行結果**

```
11 22 33
ababcd
```

## 8. 厳密なエイリアシング規則

**異なる型のポインタで、同じ領域を読み書きしてはいけません**（`char *`は例外）。違反すると、最適化で、おかしな結果になることがあります。型を変えて中身を見たいときは、**`memcpy`**を使います。

```c
#include <stdio.h>
#include <string.h>
#include <stdint.h>

int main(void)
{
    float f = 1.0f;
    uint32_t bits;
    memcpy(&bits, &f, sizeof bits);       // 正しい方法（最適化で、レジスタ間の移動になる）
    printf("1.0f のビット表現: 0x%08X\n", bits);
    // 誤り：bits = *(uint32_t *)&f;      // 厳密なエイリアシング規則に違反（未定義動作）
    return 0;
}
```

**実行結果**

```
1.0f のビット表現: 0x3F800000
```
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
