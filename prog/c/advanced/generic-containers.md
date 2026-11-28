---
layout: default
title: ジェネリックなデータ構造
parent: C言語：中上級テクニック
grand_parent: C言語
nav_order: 3
date: 2026-11-28
---

{% raw %}
# ジェネリックなデータ構造

C言語には、テンプレートやジェネリクスがありません。**型を問わないコンテナ**を作る方法は、主に3つあります。

| 方法 | 長所 | 短所 |
| --- | --- | --- |
| `void *`と要素サイズ | 実行時に型を扱える。コードが1つ | 型安全でない。間接参照のコスト |
| マクロで、型ごとに生成 | 型安全で高速 | マクロのデバッグが難しい |
| `_Generic`（C11） | 型に応じて、関数を切り替えられる | 種類を、事前に列挙する必要がある |

## 1. `void *`と要素サイズによる動的配列

`qsort`と同じ方式です。**要素のサイズを保持**して、`memcpy`で出し入れします。

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    unsigned char *data;
    size_t elem_size, len, cap;
} Vec;

static void vec_init(Vec *v, size_t elem_size)
{
    v->data = NULL; v->elem_size = elem_size; v->len = v->cap = 0;
}

static int vec_push(Vec *v, const void *elem)
{
    if (v->len == v->cap) {
        size_t nc = v->cap ? v->cap * 2 : 4;
        void *p = realloc(v->data, nc * v->elem_size);
        if (!p) return -1;
        v->data = p; v->cap = nc;
    }
    memcpy(v->data + v->len * v->elem_size, elem, v->elem_size);
    v->len++;
    return 0;
}

static void *vec_at(const Vec *v, size_t i) { return v->data + i * v->elem_size; }
static void vec_free(Vec *v) { free(v->data); }

typedef struct { const char *name; int score; } Rec;

static int cmp_rec(const void *a, const void *b)
{
    return ((const Rec *)b)->score - ((const Rec *)a)->score;
}

int main(void)
{
    Vec v; vec_init(&v, sizeof(Rec));
    Rec r1 = {"A", 70}, r2 = {"B", 95}, r3 = {"C", 82};
    vec_push(&v, &r1); vec_push(&v, &r2); vec_push(&v, &r3);

    qsort(v.data, v.len, v.elem_size, cmp_rec);       // そのまま qsort に渡せる
    for (size_t i = 0; i < v.len; i++) {
        const Rec *r = vec_at(&v, i);
        printf("%s:%d ", r->name, r->score);
    }
    printf("\n");
    vec_free(&v);
    return 0;
}
```

**実行結果**

```
B:95 C:82 A:70 
```

## 2. マクロで、型ごとのコンテナを生成する

型名を引数に、**構造体と関数のセットを、マクロで生成**します（C++のテンプレート相当）。

```c
#include <stdio.h>
#include <stdlib.h>

#define DEFINE_VEC(T, NAME)                                              \
    typedef struct { T *data; size_t len, cap; } NAME;                   \
    static void NAME##_init(NAME *v) { v->data = NULL; v->len = v->cap = 0; } \
    static int NAME##_push(NAME *v, T x) {                               \
        if (v->len == v->cap) {                                          \
            size_t nc = v->cap ? v->cap * 2 : 4;                         \
            T *p = realloc(v->data, nc * sizeof(T));                     \
            if (!p) return -1;                                           \
            v->data = p; v->cap = nc;                                    \
        }                                                                \
        v->data[v->len++] = x;                                           \
        return 0;                                                        \
    }                                                                    \
    static void NAME##_free(NAME *v) { free(v->data); }

DEFINE_VEC(int, IntVec)           // IntVec_init, IntVec_push, IntVec_free が作られる
DEFINE_VEC(double, DoubleVec)

int main(void)
{
    IntVec iv; IntVec_init(&iv);
    for (int i = 1; i <= 5; i++) IntVec_push(&iv, i * i);
    for (size_t i = 0; i < iv.len; i++) printf("%d ", iv.data[i]);   // 型安全：キャスト不要
    printf("\n");

    DoubleVec dv; DoubleVec_init(&dv);
    DoubleVec_push(&dv, 1.5); DoubleVec_push(&dv, 2.5);
    printf("%.1f\n", dv.data[0] + dv.data[1]);

    IntVec_free(&iv); DoubleVec_free(&dv);
    return 0;
}
```

**実行結果**

```
1 4 9 16 25 
4.0
```

マクロの`\`は、行の続きを表し、`NAME##_init`の`##`は、**トークンの連結**です（[マクロと言語機能](./macros.html)を参照）。

## 3. `_Generic`による型の切り替え（C11）

引数の**型に応じて、呼び出す関数を選べます**（`printf`の書式を、型に合わせる例など）。

```c
#include <stdio.h>

static void print_int(int x)       { printf("int: %d\n", x); }
static void print_double(double x) { printf("double: %.2f\n", x); }
static void print_str(const char *x) { printf("string: %s\n", x); }

#define print(x) _Generic((x),    \
    int: print_int,               \
    double: print_double,         \
    char *: print_str,            \
    const char *: print_str)(x)

int main(void)
{
    print(42);
    print(3.14);
    print("text");
    return 0;
}
```

**実行結果**

```
int: 42
double: 3.14
string: text
```

## 4. ハッシュテーブル（オープンアドレス法）

**文字列をキーとする連想配列**を、自分で実装します。ここでは、**線形探索のオープンアドレス法**と、**FNV-1aハッシュ**を使います。

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef struct {
    char *key;       // NULL なら空きスロット
    int value;
} Entry;

typedef struct {
    Entry *slots;
    size_t cap, len;
} Map;

// strdup は C23 で標準になった（C11 では、自作する）
static char *dup_str(const char *s)
{
    size_t n = strlen(s) + 1;
    char *p = malloc(n);
    if (p) memcpy(p, s, n);
    return p;
}

static uint64_t fnv1a(const char *s)
{
    uint64_t h = 1469598103934665603ULL;
    for (; *s; s++) { h ^= (unsigned char)*s; h *= 1099511628211ULL; }
    return h;
}

static void map_init(Map *m, size_t cap)
{
    m->slots = calloc(cap, sizeof(Entry));
    m->cap = cap; m->len = 0;
}

static void map_put(Map *m, const char *key, int value);

static void map_grow(Map *m)
{
    Map n; map_init(&n, m->cap * 2);
    for (size_t i = 0; i < m->cap; i++) {
        if (m->slots[i].key) {
            map_put(&n, m->slots[i].key, m->slots[i].value);
            free(m->slots[i].key);
        }
    }
    free(m->slots);
    *m = n;
}

static void map_put(Map *m, const char *key, int value)
{
    if ((m->len + 1) * 10 > m->cap * 7) map_grow(m);        // 負荷率 70% を超えたら拡張
    size_t i = fnv1a(key) % m->cap;
    while (m->slots[i].key) {
        if (strcmp(m->slots[i].key, key) == 0) { m->slots[i].value = value; return; }
        i = (i + 1) % m->cap;                                // 線形探索で、次のスロットへ
    }
    m->slots[i].key = dup_str(key);
    m->slots[i].value = value;
    m->len++;
}

static int *map_get(const Map *m, const char *key)
{
    size_t i = fnv1a(key) % m->cap;
    while (m->slots[i].key) {
        if (strcmp(m->slots[i].key, key) == 0) return &m->slots[i].value;
        i = (i + 1) % m->cap;
    }
    return NULL;
}

static void map_free(Map *m)
{
    for (size_t i = 0; i < m->cap; i++) free(m->slots[i].key);
    free(m->slots);
}

int main(void)
{
    Map m; map_init(&m, 4);
    const char *words[] = {"apple", "banana", "apple", "cherry", "banana", "apple", "date"};
    for (int i = 0; i < 7; i++) {
        int *c = map_get(&m, words[i]);
        map_put(&m, words[i], c ? *c + 1 : 1);               // 出現回数を数える
    }
    const char *keys[] = {"apple", "banana", "cherry", "date", "zzz"};
    for (int i = 0; i < 5; i++) {
        int *c = map_get(&m, keys[i]);
        printf("%s: %d\n", keys[i], c ? *c : 0);
    }
    printf("要素数=%zu 容量=%zu\n", m.len, m.cap);
    map_free(&m);
    return 0;
}
```

**実行結果**

```
apple: 3
banana: 2
cherry: 1
date: 1
zzz: 0
要素数=4 容量=8
```

**実装の注意点**

- **削除**を実装するときは、**墓石（tombstone）**を使う（単に空にすると、探索の連鎖が切れる）。
- **負荷率が高い**と、探索が急に遅くなるため、拡張のしきい値を決める。
- ハッシュ関数の質が、性能に直結する。
- 実用では、**既存のライブラリ**（`uthash`、`khash`、GLibの`GHashTable`など）の利用も検討する。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
