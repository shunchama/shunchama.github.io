---
layout: default
title: 動的メモリ確保
parent: C言語：基礎
grand_parent: C言語
nav_order: 9
date: 2026-11-28
---

{% raw %}
# 動的メモリ確保

## スタックとヒープ

| 領域 | 内容 |
| --- | --- |
| **スタック** | ローカル変数。関数を抜けると自動的に解放される。大きさに限りがある |
| **ヒープ** | `malloc`などで、**実行時に確保**する領域。**自分で`free`して解放する** |

要素数が実行時に決まる配列や、関数を抜けても残したいデータには、ヒープを使います。

## `malloc`と`free`

`<stdlib.h>`の関数です。

| 関数 | 内容 |
| --- | --- |
| `malloc(size)` | `size`バイトを確保する（**初期化されない**） |
| `calloc(n, size)` | `n * size`バイトを確保し、**0で初期化**する |
| `realloc(p, size)` | 確保済みの領域の大きさを変更する |
| `free(p)` | 解放する |

```c
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int n = 5;
    int *a = malloc(n * sizeof(*a));       // sizeof(*a) と書くと、型の変更に強い
    if (a == NULL) {                       // 確保に失敗したら NULL
        fprintf(stderr, "メモリ不足\n");
        return 1;
    }

    for (int i = 0; i < n; i++) a[i] = i * i;
    for (int i = 0; i < n; i++) printf("%d ", a[i]);
    printf("\n");

    free(a);                               // 使い終わったら必ず解放する
    a = NULL;                              // 解放後は NULL にしておくと安全
    return 0;
}
```

**実行結果**

```
0 1 4 9 16 
```

## 動的に伸びる配列（`realloc`）

```c
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int *data;
    size_t size;      // 使っている要素数
    size_t cap;       // 確保している要素数
} Vec;

int vec_push(Vec *v, int x)
{
    if (v->size == v->cap) {
        size_t new_cap = v->cap == 0 ? 4 : v->cap * 2;   // 倍々に増やす
        int *p = realloc(v->data, new_cap * sizeof(*p));
        if (p == NULL) return -1;                         // 失敗しても、元の領域は残る
        v->data = p;
        v->cap = new_cap;
    }
    v->data[v->size++] = x;
    return 0;
}

int main(void)
{
    Vec v = {NULL, 0, 0};
    for (int i = 1; i <= 10; i++) {
        if (vec_push(&v, i * 10) != 0) return 1;
    }
    printf("size=%zu cap=%zu\n", v.size, v.cap);
    for (size_t i = 0; i < v.size; i++) printf("%d ", v.data[i]);
    printf("\n");
    free(v.data);
    return 0;
}
```

**実行結果**

```
size=10 cap=16
10 20 30 40 50 60 70 80 90 100 
```

**`realloc`の戻り値を、元のポインタに直接代入しない**でください。失敗すると`NULL`が返り、元の領域を見失う（メモリリーク）ためです。

## 2次元配列を動的に確保する

```c
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int rows = 3, cols = 4;
    int *m = malloc((size_t)rows * cols * sizeof(*m));     // 1次元で確保して、添字を計算する
    if (m == NULL) return 1;

    for (int i = 0; i < rows; i++)
        for (int j = 0; j < cols; j++)
            m[i * cols + j] = i * 10 + j;

    printf("m[2][3] = %d\n", m[2 * cols + 3]);
    free(m);
    return 0;
}
```

**実行結果**

```
m[2][3] = 23
```

## よくあるメモリのバグ

| バグ | 内容 |
| --- | --- |
| **メモリリーク** | `free`し忘れる。長時間動くプログラムで、メモリを使い切る |
| **二重解放** | 同じ領域を2回`free`する。異常終了や、脆弱性の原因 |
| **解放後の使用**（use-after-free） | `free`した後に、その領域にアクセスする |
| **範囲外アクセス** | 確保した大きさを超えて読み書きする |
| **NULLの未確認** | `malloc`の失敗に気づかない |

```c
int *p = malloc(sizeof(int));
free(p);
*p = 1;        // 誤り：解放済みの領域への書き込み（use-after-free）
free(p);       // 誤り：二重解放
```

## バグを見つける道具

```bash
# AddressSanitizer：範囲外アクセス、use-after-free、メモリリークを実行時に検出
gcc -std=c11 -g -fsanitize=address,undefined -o app app.c
./app

# Valgrind（Linux）：メモリリークなどの検査
valgrind --leak-check=full ./app
```

**開発中は、常に`-fsanitize=address,undefined`を付けて実行する**ことをおすすめします（実行は遅くなります）。

## 設計のコツ

- **確保した関数が解放する**、または、**所有者を決める**（誰が`free`するのかを明確にする）。
- 確保と解放を、**対になる関数**（`xxx_create`と`xxx_destroy`）にまとめる。
- `free`の後は、ポインタに`NULL`を代入する。`free(NULL)`は、何も起きないので安全。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
