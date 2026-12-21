---
layout: default
title: 5. 動的メモリとポインタ
parent: C言語：ポインタマスター講座
grand_parent: C言語
nav_order: 5
date: 2026-12-21
---

# 5. 動的メモリとポインタ（`malloc`・連結リスト・`realloc`）

## 5-1. メモリの4つの領域

| 領域 | 内容 | 寿命 |
| --- | --- | --- |
| 静的領域 | グローバル変数、`static`変数、文字列リテラル | プログラム全体 |
| スタック | ローカル変数、引数 | 関数を抜けるまで |
| ヒープ | `malloc`で確保した領域 | `free`するまで |
| コード領域 | 機械語（関数） | プログラム全体 |

ポインタを使うとスタックの寿命に縛られないデータを扱えます（ヒープ）。

## 5-2. 基本形

```c
#include <stdlib.h>

int *a = malloc(3 * sizeof *a);          /* 3個分を、確保（sizeof *a が、型の変更に強い） */
if (!a) { /* 確保失敗：NULLが返る */ }
for (int i = 0; i < 3; i++) a[i] = i * i;

int *b = realloc(a, 6 * sizeof *a);      /* 6個分に、拡張 */
if (!b) { free(a); return 1; }           /* 失敗時、aは、まだ有効 */
a = b;
free(a);
a = NULL;                                /* 二重解放の防止 */
```

- `malloc`の結果は必ず、`NULL`を確認する（確保失敗）。
- **`sizeof *a`**で**型を書き間違えるミスを減らす**。
- `realloc`の戻り値を元のポインタに直接代入しない（**失敗すると元の領域を失う**）。
- `free(NULL)`は、何もしない（安全）。

## 5-3. 連結リスト

```c
typedef struct Node {
    int v;
    struct Node *next;
} Node;

Node *push(Node *head, int v)
{
    Node *n = malloc(sizeof *n);
    if (!n) exit(1);
    n->v = v;
    n->next = head;
    return n;                       /* 新しい先頭 */
}

void free_all(Node *h)
{
    while (h) {
        Node *n = h->next;          /* 解放前に、次を、保存 */
        free(h);
        h = n;
    }
}
```

```text
3 2 1 
```

（`1,2,3`の順に、`push`した、結果を先頭から表示）

```text
head → [3|•]→[2|•]→[1|NULL]
```

- **`->`は`(*p).`の略記**。
- **解放前に`next`を保存**する（解放済みの領域を読まない）。

## 5-4. 2次元配列を動的に作る

```c
int **g = malloc(2 * sizeof *g);
for (int i = 0; i < 2; i++) {
    g[i] = calloc(3, sizeof **g);   /* 0で初期化 */
    g[i][i] = 1;
}
/* 使い終わったら、各行を free してから、g を free */
```

```text
100
010
```

- **解放の順序**：各行 → 配列本体。
- 行数×列数の連続領域を1回で確保する方法もあります（`int *g = malloc(r * c * sizeof *g)`で、`g[i * c + j]`）。**キャッシュにやさしく、解放も1回**です。

## 5-5. よくある、ヒープのバグ

| バグ | 内容 | 結果 |
| --- | --- | --- |
| メモリリーク | `free`し忘れ | メモリが増え続ける |
| 二重解放（double free） | 同じ領域を2回`free` | 未定義動作（クラッシュ、脆弱性） |
| 解放後の使用（use after free） | `free`後に、そのポインタを読み書き | 未定義動作 |
| 範囲外アクセス（overflow） | 確保した大きさを超えて、読み書き | 未定義動作 |
| `NULL`の確認漏れ | `malloc`の失敗を無視 | `NULL`の参照 |

**対策**：確保と解放の責任者を決める。`free`後に、`NULL`を代入。後述のASan（[7章](./07-pitfalls.html)）で検出。

## 5-6. まとめ

- **ヒープは自分で確保・解放する**。`malloc`→使用→`free`の対応を崩さない。
- `realloc`の結果は別の変数で受ける。
- 連結リストは`next`ポインタでつなぐ。**解放時は先に次を保存**。

## 練習問題

1. 連結リストの**末尾に追加する関数**と指定した値を削除する関数を書く。
2. **リストを反転する関数**（ポインタのつなぎ替えだけで）を書く。
3. `free(p)`の後、`p`はどんな状態か？（**値はそのまま**。指す先が無効）

## 関連ページ
- [前：文字列とポインタ](./04-string.html)
- [次：複雑な宣言の読み方](./06-declaration.html)
- [C言語：動的メモリ](../memory.html)
- [メモリ管理の技法（アリーナなど）](../advanced/memory-techniques.html)

[← 講座の目次に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
