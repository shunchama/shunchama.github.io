---
layout: default
title: メモリ管理のテクニック
parent: C言語：中上級テクニック
grand_parent: C言語
nav_order: 2
date: 2026-11-28
---

{% raw %}
# メモリ管理のテクニック

`malloc`と`free`を、**1つずつ個別に管理する**と、バグが増え、遅くもなります。**ライフタイムをまとめる**設計が、実用的です。

## 1. アリーナ（Arena）アロケータ

**大きな領域を最初に1回確保**し、**ポインタを進めるだけで割り当てる**方式です。**解放は、全体を一度に**行います。コンパイラ、パーサ、リクエスト単位の処理で、よく使われます。

- 割り当てが**非常に高速**（ポインタを進めるだけ）。
- **個別に`free`しない**ので、リークや二重解放が起きにくい。
- **同じ寿命のオブジェクト**に向く。

```c
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef struct {
    unsigned char *base;
    size_t size, used;
} Arena;

static int arena_init(Arena *a, size_t size)
{
    a->base = malloc(size);
    a->size = size;
    a->used = 0;
    return a->base != NULL;
}

// align は 2 の冪
static void *arena_alloc(Arena *a, size_t n, size_t align)
{
    size_t p = (a->used + (align - 1)) & ~(align - 1);       // アライメントを揃える
    if (p + n > a->size) return NULL;                         // 領域不足
    a->used = p + n;
    return a->base + p;
}

static char *arena_strdup(Arena *a, const char *s)
{
    size_t n = strlen(s) + 1;
    char *p = arena_alloc(a, n, 1);
    if (p) memcpy(p, s, n);
    return p;
}

static void arena_reset(Arena *a) { a->used = 0; }           // 全体を一瞬で解放
static void arena_free(Arena *a)  { free(a->base); a->base = NULL; }

typedef struct Node { int v; struct Node *next; } Node;

int main(void)
{
    Arena a;
    if (!arena_init(&a, 4096)) return 1;

    Node *head = NULL;
    for (int i = 1; i <= 5; i++) {
        Node *n = arena_alloc(&a, sizeof(*n), _Alignof(Node));
        n->v = i * i;
        n->next = head;
        head = n;
    }
    char *name = arena_strdup(&a, "arena string");

    for (Node *n = head; n; n = n->next) printf("%d ", n->v);
    printf("\n%s\n使用量: %zu / %zu byte\n", name, a.used, a.size);

    arena_reset(&a);          // free を個別に呼ばなくてよい
    arena_free(&a);
    return 0;
}
```

**実行結果**

```
25 16 9 4 1 
arena string
使用量: 93 / 4096 byte
```

## 2. メモリプール（固定サイズのフリーリスト）

**同じ大きさのオブジェクトを大量に確保・解放する**場合、**使い終わった領域を、リスト（フリーリスト）で再利用**します。断片化が起きず、高速です。

```c
#include <stdio.h>
#include <stdlib.h>

typedef union Slot {
    union Slot *next_free;       // 空きのときは、次の空きを指す
    struct { int id; double value; } obj;   // 使用中は、オブジェクトとして使う
} Slot;

typedef struct {
    Slot *slots;
    Slot *free_list;
} Pool;

static int pool_init(Pool *p, size_t n)
{
    p->slots = malloc(n * sizeof(Slot));
    if (!p->slots) return 0;
    for (size_t i = 0; i + 1 < n; i++) p->slots[i].next_free = &p->slots[i + 1];
    p->slots[n - 1].next_free = NULL;
    p->free_list = &p->slots[0];
    return 1;
}

static Slot *pool_alloc(Pool *p)
{
    Slot *s = p->free_list;
    if (s) p->free_list = s->next_free;       // O(1)
    return s;
}

static void pool_release(Pool *p, Slot *s)
{
    s->next_free = p->free_list;              // O(1)
    p->free_list = s;
}

int main(void)
{
    Pool pool;
    if (!pool_init(&pool, 3)) return 1;

    Slot *a = pool_alloc(&pool), *b = pool_alloc(&pool), *c = pool_alloc(&pool);
    printf("4つ目: %s\n", pool_alloc(&pool) ? "取れた" : "空きなし");

    pool_release(&pool, b);
    Slot *d = pool_alloc(&pool);
    printf("解放したスロットを再利用: %s\n", d == b ? "yes" : "no");
    (void)a; (void)c;

    free(pool.slots);
    return 0;
}
```

**実行結果**

```
4つ目: 空きなし
解放したスロットを再利用: yes
```

## 3. アライメント

CPUは、**型の大きさに応じた境界**に置かれたデータを、効率よく扱います。構造体の`sizeof`にパディングが入るのも、これが理由です。

| 機能 | 内容 |
| --- | --- |
| `_Alignof(T)` | 型`T`のアライメント要件 |
| `_Alignas(N)` | 変数や型に、アライメントを指定する |
| `aligned_alloc(align, size)` | 指定した境界に、メモリを確保する（`size`は`align`の倍数） |

```c
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <stdalign.h>

struct S { char c; double d; };

int main(void)
{
    printf("alignof(double)=%zu alignof(struct S)=%zu sizeof(struct S)=%zu\n",
           alignof(double), alignof(struct S), sizeof(struct S));

    alignas(64) char buf[64];                       // キャッシュラインに揃える
    printf("buf は64バイト境界: %s\n", ((uintptr_t)buf % 64 == 0) ? "yes" : "no");

    void *p = aligned_alloc(64, 128);
    printf("aligned_alloc は64バイト境界: %s\n", ((uintptr_t)p % 64 == 0) ? "yes" : "no");
    free(p);
    return 0;
}
```

**実行結果**

```
alignof(double)=8 alignof(struct S)=8 sizeof(struct S)=16
buf は64バイト境界: yes
aligned_alloc は64バイト境界: yes
```

## 4. 参照カウント

**共有されるオブジェクト**は、**参照の数を数えて**、0になったら解放します。「誰が`free`するか」を、動的に決める方法です。

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    int refs;
    char *text;
} Shared;

static Shared *shared_new(const char *s)
{
    Shared *p = malloc(sizeof(*p));
    size_t n = strlen(s) + 1;
    p->refs = 1;
    p->text = malloc(n);              // strdup は C23 で標準になった（C11 では自作する）
    memcpy(p->text, s, n);
    return p;
}

static Shared *retain(Shared *p) { p->refs++; return p; }

static void release(Shared *p)
{
    if (--p->refs == 0) {
        printf("解放: %s\n", p->text);
        free(p->text);
        free(p);
    }
}

int main(void)
{
    Shared *a = shared_new("共有データ");
    Shared *b = retain(a);              // 2つの所有者
    release(a);                         // まだ解放されない
    printf("残り refs=%d\n", b->refs);
    release(b);                         // ここで解放される
    return 0;
}
```

**実行結果**

```
残り refs=1
解放: 共有データ
```

マルチスレッドで使うときは、**カウンタを、アトミックに更新する**必要があります（[並行処理](./concurrency-pthread.html)を参照）。

## 5. 所有権の設計ルール

| ルール | 内容 |
| --- | --- |
| **所有者を1つ決める** | 誰が`free`するのか、ドキュメントやコメントで明示する |
| **確保と解放を対にする** | `xxx_create`／`xxx_destroy`（同じモジュールで） |
| **借りるだけの引数は`const`** | 所有権が移らないことを示す |
| **失敗時の後始末** | 途中で失敗しても、確保済みの分を解放する（[エラー処理](./error-handling.html)の`goto cleanup`） |
| **`free`後に`NULL`を代入** | 二重解放と、解放後の使用を防ぐ |

## 6. `realloc`の落とし穴

```c
p = realloc(p, new_size);        // 誤り：失敗すると、元のポインタを失う（リーク）

void *tmp = realloc(p, new_size);   // 正しい
if (tmp == NULL) { /* p はまだ有効 */ }
else p = tmp;
```

また、`realloc`で**領域が移動すると、以前のアドレスは無効**になります。要素へのポインタを保持していると、**ダングリングポインタ**になります。**ポインタではなく、添字を保持する**のが安全です。

## 7. 整数オーバーフローを避けた確保

`n * size`が溢れると、**小さな領域が確保され、その後の書き込みが範囲外**になる、という脆弱性があります。

```c
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static void *alloc_array(size_t n, size_t size)
{
    if (size != 0 && n > SIZE_MAX / size) return NULL;      // 溢れる場合は、失敗にする
    return malloc(n * size);
}

int main(void)
{
    void *a = alloc_array(1000, sizeof(int));
    void *b = alloc_array(SIZE_MAX / 2, sizeof(int));        // 溢れる
    printf("通常: %s / 溢れる: %s\n", a ? "OK" : "NULL", b ? "OK" : "NULL");
    free(a);
    return 0;
}
```

**実行結果**

```
通常: OK / 溢れる: NULL
```

（`calloc(n, size)`は、溢れを検査してくれます。）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
