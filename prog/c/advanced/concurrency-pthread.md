---
layout: default
title: マルチスレッド（pthreadとatomic）
parent: C言語：中上級テクニック
grand_parent: C言語
nav_order: 7
date: 2026-11-28
---

{% raw %}
# マルチスレッド（pthreadとatomic）

POSIX環境では、**pthread**（POSIX Threads）が標準です。コンパイル時に、**`-pthread`**を付けます。

```bash
gcc -std=c11 -Wall -Wextra -pthread -o app app.c
```

## 1. スレッドの生成と待機

```c
#include <stdio.h>
#include <pthread.h>

typedef struct { int id; long result; } Job;

static void *worker(void *arg)
{
    Job *j = arg;
    long s = 0;
    for (int i = 1; i <= 1000 * j->id; i++) s += i;
    j->result = s;
    return NULL;
}

int main(void)
{
    pthread_t th[3];
    Job jobs[3] = {{1, 0}, {2, 0}, {3, 0}};

    for (int i = 0; i < 3; i++) pthread_create(&th[i], NULL, worker, &jobs[i]);
    for (int i = 0; i < 3; i++) pthread_join(th[i], NULL);       // 終了を待つ

    for (int i = 0; i < 3; i++) printf("job%d: %ld\n", jobs[i].id, jobs[i].result);
    return 0;
}
```

**実行結果**

```
job1: 500500
job2: 2001000
job3: 4501500
```

**スレッドに渡す引数は、スレッドが使い終わるまで有効**でなければなりません（ローカル変数のアドレスを、ループの中で渡すと、危険です）。

## 2. データ競合とミューテックス

**複数のスレッドが、同じ変数を、同時に更新**すると、**データ競合**（未定義動作）です。**ミューテックス**で、排他制御します。

```c
#include <stdio.h>
#include <pthread.h>

static long counter = 0;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

static void *inc(void *arg)
{
    (void)arg;
    for (int i = 0; i < 100000; i++) {
        pthread_mutex_lock(&lock);
        counter++;
        pthread_mutex_unlock(&lock);
    }
    return NULL;
}

int main(void)
{
    pthread_t a, b;
    pthread_create(&a, NULL, inc, NULL);
    pthread_create(&b, NULL, inc, NULL);
    pthread_join(a, NULL);
    pthread_join(b, NULL);
    printf("counter = %ld\n", counter);        // 常に 200000
    return 0;
}
```

**実行結果**

```
counter = 200000
```

## 3. C11のアトミック（`stdatomic.h`）

**ロックなしで、安全にカウンタを更新**できます。単純な加算には、ミューテックスより速くなります。

```c
#include <stdio.h>
#include <pthread.h>
#include <stdatomic.h>

static atomic_long counter = 0;

static void *inc(void *arg)
{
    (void)arg;
    for (int i = 0; i < 100000; i++) atomic_fetch_add(&counter, 1);
    return NULL;
}

int main(void)
{
    pthread_t t[4];
    for (int i = 0; i < 4; i++) pthread_create(&t[i], NULL, inc, NULL);
    for (int i = 0; i < 4; i++) pthread_join(t[i], NULL);
    printf("counter = %ld\n", (long)atomic_load(&counter));
    return 0;
}
```

**実行結果**

```
counter = 400000
```

| 関数 | 内容 |
| --- | --- |
| `atomic_load` / `atomic_store` | 読み書き |
| `atomic_fetch_add` / `_sub` / `_or` | 加算、ビット演算 |
| `atomic_exchange` | 値の入れ替え |
| `atomic_compare_exchange_strong` | **CAS**：期待値と一致したときだけ、書き換える |

### CASによるロックフリーの更新

```c
#include <stdio.h>
#include <pthread.h>
#include <stdatomic.h>

static atomic_int maxval = 0;

// 最大値を、ロックなしで更新する
static void update_max(int v)
{
    int cur = atomic_load(&maxval);
    while (v > cur && !atomic_compare_exchange_weak(&maxval, &cur, v)) {
        // 失敗した場合は cur に最新の値が入るので、再度判定する
    }
}

static void *worker(void *arg)
{
    int base = *(int *)arg;
    for (int i = 0; i < 1000; i++) update_max(base + i);
    return NULL;
}

int main(void)
{
    pthread_t t[3];
    int bases[3] = {0, 5000, 2000};
    for (int i = 0; i < 3; i++) pthread_create(&t[i], NULL, worker, &bases[i]);
    for (int i = 0; i < 3; i++) pthread_join(t[i], NULL);
    printf("max = %d\n", atomic_load(&maxval));
    return 0;
}
```

**実行結果**

```
max = 5999
```

### メモリ順序（`memory_order`）

既定は`memory_order_seq_cst`（最も強く、最も安全）です。**他のスレッドに、書き込みを正しく見せる**ための順序の指定で、**緩和（relaxed）、取得／解放（acquire/release）**などがあります。**理由を説明できない限り、既定のまま**にします。

## 4. 条件変数：生産者・消費者

**ある条件が成り立つまで、スレッドを待たせる**仕組みです。**`pthread_cond_wait`は、必ず`while`で条件を再確認**します（疑似的な起床があるため）。

```c
#include <stdio.h>
#include <pthread.h>

#define CAP 4
#define N 12

static int buf[CAP];
static int head = 0, count = 0;
static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t not_full = PTHREAD_COND_INITIALIZER;
static pthread_cond_t not_empty = PTHREAD_COND_INITIALIZER;

static void *producer(void *arg)
{
    (void)arg;
    for (int i = 1; i <= N; i++) {
        pthread_mutex_lock(&m);
        while (count == CAP) pthread_cond_wait(&not_full, &m);     // 満杯なら待つ
        buf[(head + count) % CAP] = i;
        count++;
        pthread_cond_signal(&not_empty);
        pthread_mutex_unlock(&m);
    }
    return NULL;
}

static void *consumer(void *arg)
{
    long *sum = arg;
    for (int i = 0; i < N; i++) {
        pthread_mutex_lock(&m);
        while (count == 0) pthread_cond_wait(&not_empty, &m);      // 空なら待つ
        int v = buf[head];
        head = (head + 1) % CAP;
        count--;
        pthread_cond_signal(&not_full);
        pthread_mutex_unlock(&m);
        *sum += v;
    }
    return NULL;
}

int main(void)
{
    pthread_t p, c;
    long sum = 0;
    pthread_create(&p, NULL, producer, NULL);
    pthread_create(&c, NULL, consumer, &sum);
    pthread_join(p, NULL);
    pthread_join(c, NULL);
    printf("受け取った合計 = %ld（1〜%dの合計は %d）\n", sum, N, N * (N + 1) / 2);
    return 0;
}
```

**実行結果**

```
受け取った合計 = 78（1〜12の合計は 78）
```

## 5. デッドロックを避ける

**2つ以上のロックを取るとき、取る順序を、全スレッドで統一**します（例：アドレスの小さい順）。

```c
// 誤り：スレッド1は A→B、スレッド2は B→A の順に取ると、デッドロックする
pthread_mutex_lock(&A); pthread_mutex_lock(&B);
pthread_mutex_lock(&B); pthread_mutex_lock(&A);
```

## 6. スレッドローカル記憶域

**スレッドごとに独立した変数**を持てます（C11：`_Thread_local`、GCC：`__thread`）。

```c
#include <stdio.h>
#include <pthread.h>

static _Thread_local int tls_counter = 0;       // スレッドごとに別の変数

static void *worker(void *arg)
{
    int id = *(int *)arg;
    for (int i = 0; i < id; i++) tls_counter++;
    printf("スレッド%d: tls_counter=%d\n", id, tls_counter);
    return NULL;
}

int main(void)
{
    pthread_t t[3];
    int ids[3] = {1, 2, 3};
    // 出力の順序が揃うように、1つずつ実行して待つ
    for (int i = 0; i < 3; i++) {
        pthread_create(&t[i], NULL, worker, &ids[i]);
        pthread_join(t[i], NULL);
    }
    printf("main: tls_counter=%d\n", tls_counter);
    return 0;
}
```

**実行結果**

```
スレッド1: tls_counter=1
スレッド2: tls_counter=2
スレッド3: tls_counter=3
main: tls_counter=0
```

## 7. 競合を検出する：ThreadSanitizer

```bash
gcc -std=c11 -g -fsanitize=thread -pthread -o app app.c
./app
```

**データ競合を、実行時に検出**してくれます（`-fsanitize=address`とは、同時に使えません）。**並行処理のバグは再現しにくい**ので、ツールでの検査が重要です。

## 8. C11標準のスレッド（`threads.h`）

C11には、`<threads.h>`（`thrd_create`、`mtx_lock`など）もありますが、**対応が限定的**です（Linuxのglibcは対応、一部の環境では未対応）。**移植性が必要なら、pthread（Windowsでは別の実装）**が、現実的です。

## 設計の指針

- **共有しない**のが最善（スレッドごとにデータを持つ）。
- 共有するなら、**ロックの範囲を小さく**する。
- **ロックを持ったまま、重い処理やI/Oをしない**。
- **スレッドプール**（固定数のスレッドと、タスクのキュー）で、スレッド数を制御する。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
