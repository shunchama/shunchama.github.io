---
layout: default
title: 構造体・共用体・列挙型
parent: C言語：基礎
grand_parent: C言語
nav_order: 8
date: 2026-11-28
---

{% raw %}
# 構造体・共用体・列挙型

## 構造体（struct）

関連するデータを、**1つにまとめた型**です。

```c
#include <stdio.h>
#include <string.h>

struct Person {
    char name[32];
    int age;
    double height;
};

int main(void)
{
    struct Person p = {"Taro", 20, 170.5};      // 順に初期化
    printf("%s %d %.1f\n", p.name, p.age, p.height);

    p.age = 21;                                 // メンバへのアクセスは .
    strcpy(p.name, "Jiro");
    printf("%s %d\n", p.name, p.age);

    // 指示付き初期化子（C99）：順序に依存しない
    struct Person q = {.age = 30, .name = "Hanako"};
    printf("%s %d\n", q.name, q.age);
    return 0;
}
```

**実行結果**

```
Taro 20 170.5
Jiro 21
Hanako 30
```

## `typedef`で名前を付ける

```c
#include <stdio.h>

typedef struct {
    int x;
    int y;
} Point;

double dist2(Point a, Point b)
{
    int dx = a.x - b.x, dy = a.y - b.y;
    return dx * dx + dy * dy;
}

int main(void)
{
    Point a = {0, 0}, b = {3, 4};
    printf("距離の2乗: %.0f\n", dist2(a, b));
    return 0;
}
```

**実行結果**

```
距離の2乗: 25
```

## 構造体へのポインタ（`->`）

構造体をポインタで扱うときは、**`->`**でメンバにアクセスします（`p->age`は`(*p).age`と同じ）。大きな構造体を関数に渡すときは、コピーを避けるため、ポインタで渡します。

```c
#include <stdio.h>

typedef struct {
    char name[16];
    int hp;
} Monster;

void damage(Monster *m, int d)
{
    m->hp -= d;
    if (m->hp < 0) m->hp = 0;
}

int main(void)
{
    Monster m = {"slime", 10};
    damage(&m, 4);
    printf("%s hp=%d\n", m.name, m.hp);
    damage(&m, 100);
    printf("%s hp=%d\n", m.name, m.hp);
    return 0;
}
```

**実行結果**

```
slime hp=6
slime hp=0
```

## 構造体の配列

```c
#include <stdio.h>

typedef struct {
    const char *name;
    int score;
} Student;

int main(void)
{
    Student s[] = {{"A", 70}, {"B", 85}, {"C", 90}};
    int n = (int)(sizeof(s) / sizeof(s[0]));
    int total = 0;
    for (int i = 0; i < n; i++) total += s[i].score;
    printf("平均: %.1f\n", (double)total / n);
    return 0;
}
```

**実行結果**

```
平均: 81.7
```

## 構造体のサイズ（パディング）

メンバの間に、**アライメント（配置の制約）のための空き**が入ることがあるため、`sizeof`はメンバの合計より大きくなることがあります。

```c
#include <stdio.h>

struct A { char c; int i; char d; };   // 並びが悪い
struct B { int i; char c; char d; };   // 詰めて並べる

int main(void)
{
    printf("A: %zu byte\n", sizeof(struct A));
    printf("B: %zu byte\n", sizeof(struct B));
    return 0;
}
```

**実行結果**

```
A: 12 byte
B: 8 byte
```

## 列挙型（enum）

関連する**整数定数に名前を付ける**ものです。

```c
#include <stdio.h>

typedef enum { RED, GREEN, BLUE } Color;     // 0, 1, 2

const char *name(Color c)
{
    switch (c) {
    case RED:   return "red";
    case GREEN: return "green";
    case BLUE:  return "blue";
    }
    return "?";
}

int main(void)
{
    Color c = GREEN;
    printf("%s (%d)\n", name(c), c);
    return 0;
}
```

**実行結果**

```
green (1)
```

## 共用体（union）

**すべてのメンバが、同じメモリ領域を共有**します。サイズは、最大のメンバの大きさです。どのメンバが有効かは、プログラム側で管理します。

```c
#include <stdio.h>

typedef struct {
    enum { T_INT, T_DOUBLE } type;     // どちらが入っているか
    union {
        int i;
        double d;
    } v;
} Value;

void print_value(Value x)
{
    if (x.type == T_INT) printf("int: %d\n", x.v.i);
    else                 printf("double: %.2f\n", x.v.d);
}

int main(void)
{
    Value a = {T_INT, {.i = 42}};
    Value b = {T_DOUBLE, {.d = 3.14}};
    print_value(a);
    print_value(b);
    return 0;
}
```

**実行結果**

```
int: 42
double: 3.14
```

## 自己参照構造体（連結リストの部品）

```c
#include <stdio.h>

typedef struct Node {
    int value;
    struct Node *next;       // 次のノードへのポインタ
} Node;

int main(void)
{
    Node c = {3, NULL};
    Node b = {2, &c};
    Node a = {1, &b};
    for (Node *p = &a; p != NULL; p = p->next) {
        printf("%d ", p->value);
    }
    printf("\n");
    return 0;
}
```

**実行結果**

```
1 2 3 
```

動的に確保したノードで作る例は、[双方向リスト](../algo/ds/doublyLinkedList.html)を参照してください。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
