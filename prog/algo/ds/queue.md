---
layout: default
title: キュー(Queue)
parent: データ構造
grand_parent: アルゴリズムとデータ構造
nav_order: 2
date: 2026-11-28
---

{% raw %}
# キュー（Queue）

**最初に入れたものを、最初に取り出す**（FIFO：First In First Out）データ構造です。「行列」をイメージします。

| 操作 | 内容 | 計算量 |
| --- | --- | --- |
| `enqueue` | 末尾に追加する | O(1) |
| `dequeue` | 先頭から取り出す | O(1) |
| `peek` | 先頭を見る | O(1) |

## 配列による実装：循環バッファ

単純な配列では、取り出すたびに先頭がずれて、領域が使えなくなります。**添字を、配列の端でぐるりと先頭に戻す**（循環させる）と、固定長の配列で、効率よく実装できます。

```c
#include <stdio.h>
#include <stdbool.h>

#define CAP 5

typedef struct {
    int data[CAP];
    int head;      // 先頭の位置
    int size;      // 要素数
} Queue;

void init(Queue *q) { q->head = 0; q->size = 0; }
bool isEmpty(const Queue *q) { return q->size == 0; }
bool isFull(const Queue *q) { return q->size == CAP; }

bool enqueue(Queue *q, int x)
{
    if (isFull(q)) return false;
    q->data[(q->head + q->size) % CAP] = x;    // 末尾の位置（循環させる）
    q->size++;
    return true;
}

bool dequeue(Queue *q, int *out)
{
    if (isEmpty(q)) return false;
    *out = q->data[q->head];
    q->head = (q->head + 1) % CAP;
    q->size--;
    return true;
}

int main(void)
{
    Queue q;
    init(&q);
    for (int i = 1; i <= 5; i++) enqueue(&q, i * 10);
    printf("満杯のとき追加: %s\n", enqueue(&q, 99) ? "成功" : "失敗");

    int x;
    dequeue(&q, &x); printf("取り出し: %d\n", x);
    dequeue(&q, &x); printf("取り出し: %d\n", x);

    enqueue(&q, 60);                           // 空いた領域に、循環して入る
    enqueue(&q, 70);
    while (dequeue(&q, &x)) printf("%d ", x);
    printf("\n");
    return 0;
}
```

**実行結果**

```
満杯のとき追加: 失敗
取り出し: 10
取り出し: 20
30 40 50 60 70 
```

## 応用：ラウンドロビン（時分割）のシミュレーション

各プロセスに、一定の時間（クォンタム）だけ処理を行わせ、終わらなければ**キューの末尾に戻します**。

```c
#include <stdio.h>

typedef struct { const char *name; int remain; } Proc;

int main(void)
{
    Proc q[16] = {{"A", 5}, {"B", 2}, {"C", 4}};
    int head = 0, tail = 3;                 // [head, tail) が、キューの中身
    const int quantum = 2;
    int time = 0;

    while (head < tail) {
        Proc p = q[head++];
        int t = p.remain < quantum ? p.remain : quantum;
        time += t;
        p.remain -= t;
        if (p.remain > 0) {
            q[tail++] = p;                  // 未完了：末尾に戻す
        } else {
            printf("%s が時刻 %d に完了\n", p.name, time);
        }
    }
    return 0;
}
```

**実行結果**

```
B が時刻 4 に完了
C が時刻 10 に完了
A が時刻 11 に完了
```

## 身近なキュー

- 印刷待ち、リクエストの処理待ち、メッセージキュー。
- **幅優先探索（BFS）**（グラフの最短経路など）。
- OSのプロセススケジューリング。

## 関連するデータ構造

| 種類 | 内容 |
| --- | --- |
| **デック（Deque）** | 両端から、追加・取り出しができる |
| **優先度付きキュー** | 優先度の高いものから取り出す（ヒープで実装） |

関連：[スタック](./stack.html)。Javaでは、`ArrayDeque`、`PriorityQueue`があります（[コレクション](../../../java/collections.html)）。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
