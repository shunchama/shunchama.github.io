---
layout: default
title: 双方向リスト(DoublyLinkedList)
parent: データ構造
grand_parent: アルゴリズムとデータ構造
nav_order: 3
date: 2026-11-28
---

{% raw %}
# 双方向リスト（Doubly Linked List）

各要素（ノード）が、**前のノードと、次のノードの両方へのポインタ**を持つリストです。

| 操作 | 配列 | 双方向リスト |
| --- | --- | --- |
| 先頭・末尾への挿入／削除 | 先頭は O(n) | **O(1)** |
| 途中への挿入／削除（位置が分かっているとき） | O(n)（要素をずらす） | **O(1)** |
| i番目への、ランダムアクセス | O(1) | O(n) |
| 値の探索 | O(n) | O(n) |

## 番兵（ダミーのノード）を使った実装

先頭や末尾を、特別扱いしないで済むように、**何も値を持たない、ダミーのノード（番兵）**を1つ置き、**輪（循環）**にします。空のリストでも、番兵が、自分自身を指します。

```c
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int key;
    struct Node *prev, *next;
} Node;

typedef struct {
    Node nil;              // 番兵
} List;

void init(List *l)
{
    l->nil.next = &l->nil;
    l->nil.prev = &l->nil;
}

// 先頭に挿入
void insertFront(List *l, int key)
{
    Node *x = malloc(sizeof(*x));
    if (x == NULL) exit(1);
    x->key = key;
    x->next = l->nil.next;
    x->prev = &l->nil;
    l->nil.next->prev = x;
    l->nil.next = x;
}

// 末尾に挿入
void insertBack(List *l, int key)
{
    Node *x = malloc(sizeof(*x));
    if (x == NULL) exit(1);
    x->key = key;
    x->prev = l->nil.prev;
    x->next = &l->nil;
    l->nil.prev->next = x;
    l->nil.prev = x;
}

// 値を探す（なければ NULL）
Node *search(List *l, int key)
{
    Node *x = l->nil.next;
    while (x != &l->nil && x->key != key) x = x->next;
    return x == &l->nil ? NULL : x;
}

// ノードを削除
void deleteNode(Node *x)
{
    x->prev->next = x->next;
    x->next->prev = x->prev;
    free(x);
}

void printList(List *l)
{
    for (Node *x = l->nil.next; x != &l->nil; x = x->next) {
        printf("%d ", x->key);
    }
    printf("\n");
}

void freeAll(List *l)
{
    Node *x = l->nil.next;
    while (x != &l->nil) {
        Node *next = x->next;
        free(x);
        x = next;
    }
    init(l);
}

int main(void)
{
    List l;
    init(&l);

    insertBack(&l, 2);
    insertBack(&l, 3);
    insertFront(&l, 1);
    insertBack(&l, 4);
    printList(&l);                      // 1 2 3 4

    Node *x = search(&l, 3);
    if (x != NULL) deleteNode(x);       // 3 を削除
    printList(&l);                      // 1 2 4

    printf("5は%s\n", search(&l, 5) ? "ある" : "ない");

    // 逆順にたどる（prev があるので、できる）
    for (Node *p = l.nil.prev; p != &l.nil; p = p->prev) printf("%d ", p->key);
    printf("\n");

    freeAll(&l);
    return 0;
}
```

**実行結果**

```
1 2 3 4 
1 2 4 
5はない
4 2 1 
```

## 実装のポイント

- **ポインタのつなぎ替えの順序**を間違えると、リストが壊れる。図を描きながら実装する。
- **`malloc`した分は、必ず`free`する**（[動的メモリ確保](../../c/memory.html)）。`-fsanitize=address`で、リークを検出できる。
- 番兵がないと、**空のリスト、先頭、末尾**の場合分けが必要になる。

## 単方向リストとの違い

| | 単方向リスト | 双方向リスト |
| --- | --- | --- |
| ポインタ | `next`だけ | `prev`と`next` |
| メモリ | 少ない | ノードあたり、ポインタ1つ分多い |
| 逆方向の走査 | できない | できる |
| 途中のノードの削除 | **前のノードが必要** | **そのノードだけで可能** |

## 標準ライブラリ

- C++：`std::list`
- Java：`LinkedList`（ただし、実用では`ArrayList`や`ArrayDeque`のほうが速いことが多い）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
