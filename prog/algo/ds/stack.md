---
layout: default
title: スタック(Stack)
parent: データ構造
grand_parent: アルゴリズムとデータ構造
nav_order: 1
date: 2026-11-28
---

{% raw %}
# スタック（Stack）

**最後に入れたものを、最初に取り出す**（LIFO：Last In First Out）データ構造です。「本の山」をイメージします。

| 操作 | 内容 | 計算量 |
| --- | --- | --- |
| `push` | 一番上に積む | O(1) |
| `pop` | 一番上を取り出す | O(1) |
| `peek` | 一番上を見る（取り出さない） | O(1) |

## 配列による実装

```c
#include <stdio.h>
#include <stdbool.h>

#define MAX 100

typedef struct {
    int data[MAX];
    int top;           // 次に入れる位置（= 要素数）
} Stack;

void init(Stack *s) { s->top = 0; }
bool isEmpty(const Stack *s) { return s->top == 0; }
bool isFull(const Stack *s) { return s->top == MAX; }

bool push(Stack *s, int x)
{
    if (isFull(s)) return false;       // オーバーフロー
    s->data[s->top++] = x;
    return true;
}

bool pop(Stack *s, int *out)
{
    if (isEmpty(s)) return false;      // アンダーフロー
    *out = s->data[--s->top];
    return true;
}

int main(void)
{
    Stack s;
    init(&s);
    push(&s, 1);
    push(&s, 2);
    push(&s, 3);

    int x;
    while (pop(&s, &x)) printf("%d ", x);     // 3 2 1
    printf("\n");
    return 0;
}
```

**実行結果**

```
3 2 1 
```

## 応用1：括弧の対応のチェック

開き括弧を`push`し、閉じ括弧が来たら`pop`して、対応を確かめます。

```c
#include <stdio.h>
#include <string.h>

int balanced(const char *s)
{
    char st[256];
    int top = 0;
    for (; *s; s++) {
        if (*s == '(' || *s == '[' || *s == '{') {
            st[top++] = *s;
        } else if (*s == ')' || *s == ']' || *s == '}') {
            if (top == 0) return 0;
            char o = st[--top];
            if ((*s == ')' && o != '(') || (*s == ']' && o != '[') || (*s == '}' && o != '{'))
                return 0;
        }
    }
    return top == 0;
}

int main(void)
{
    const char *tests[] = {"(a[b]{c})", "(]", "((", ")("};
    for (int i = 0; i < 4; i++) {
        printf("%-10s -> %s\n", tests[i], balanced(tests[i]) ? "OK" : "NG");
    }
    return 0;
}
```

**実行結果**

```
(a[b]{c})  -> OK
(]         -> NG
((         -> NG
)(         -> NG
```

## 応用2：逆ポーランド記法（RPN）の計算

`3 4 + 2 *`のように、**演算子を後ろに書く**式です。数値を`push`し、演算子が来たら、2つ`pop`して計算し、結果を`push`します。

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void)
{
    char expr[] = "3 4 + 2 * 7 -";      // (3 + 4) * 2 - 7 = 7
    long st[64];
    int top = 0;

    for (char *tok = strtok(expr, " "); tok != NULL; tok = strtok(NULL, " ")) {
        if (strlen(tok) == 1 && strchr("+-*/", tok[0])) {
            long b = st[--top], a = st[--top];
            switch (tok[0]) {
            case '+': st[top++] = a + b; break;
            case '-': st[top++] = a - b; break;
            case '*': st[top++] = a * b; break;
            case '/': st[top++] = a / b; break;
            }
        } else {
            st[top++] = atol(tok);
        }
    }
    printf("結果: %ld\n", st[0]);
    return 0;
}
```

**実行結果**

```
結果: 7
```

## 身近なスタック

- 関数呼び出しの管理（**コールスタック**）。**再帰が深すぎる**と、スタックオーバーフロー。
- ブラウザの「戻る」、エディタの「元に戻す（Undo）」。
- 深さ優先探索（DFS）。

関連：[キュー](./queue.html)、Javaでは`ArrayDeque`を使います（[コレクション](../../../java/collections.html)）。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
