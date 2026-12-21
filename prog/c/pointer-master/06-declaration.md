---
layout: default
title: 6. 複雑な宣言の読み方
parent: C言語：ポインタマスター講座
grand_parent: C言語
nav_order: 6
date: 2026-12-21
---

# 6. 複雑な宣言の読み方（右左ルール・`const`・`typedef`）

## 6-1. 右左ルール

**宣言は変数名から出発して、右（`[]`、`()`）を読み、次に左（`*`）を読み、括弧があれば、外側へ**進みます。

```c
int *a[3];            /* a は、[3]の配列で、*の、intへのポインタ → 「intへのポインタの配列（3個）」 */
int (*b)[3];          /* b は、*のポインタで、[3]の配列を指す → 「int 3個の配列へのポインタ」 */
int (*c)(int);        /* c は、ポインタで、(int)を取り、intを返す関数を指す */
int *(*d[2])(void);   /* d は、[2]の配列で、各要素は、ポインタで、(void)の関数を指し、int *を返す */
```

| 宣言 | 読み方 |
| --- | --- |
| `int *a[3]` | **a は、intへのポインタの配列（3個）** |
| `int (*b)[3]` | **b は、int 3個の配列へのポインタ** |
| `int (*c)(int)` | **c は、int→intの関数へのポインタ** |
| `int *(*d[2])(void)` | **d は、「引数なしで`int *`を返す関数」へのポインタの配列（2個）** |

```c
printf("%d sizeof(a)=%zu sizeof(b)=%zu\n", c(1), sizeof a, sizeof b);
```

```text
2 sizeof(a)=24 sizeof(b)=8
```

- **`a`は、ポインタ3個分（24バイト）**、**`b`は、ポインタ1個分（8バイト）**。**括弧の有無でまったく別物**です。

## 6-2. `const`の位置

**`const`は、「すぐ左」を修飾します**（**左に何もなければ、右**）。

| 宣言 | 意味 |
| --- | --- |
| `const int *p` | **指す先がconst** |
| `int const *p` | **同じ**（上と同じ意味） |
| `int *const p` | **ポインタがconst** |
| `const int *const p` | **両方、const** |

**覚え方**：**`*`を境にして、左の`const`は、指す先**、**右の`const`は、ポインタ自身**。

## 6-3. `typedef`で読みやすくする

```c
typedef int (*binop)(int, int);          /* 関数ポインタ型に、名前を付ける */
binop ops[] = {add, mul};

int apply(binop op, int a, int b) { return op(a, b); }
```

- **複雑な宣言は、`typedef`で段階的に分ける**のが、よい。
- **ポインタ自体を、`typedef`で隠すと、`const`の効きが、分かりにくくなる**（**`typedef int *IP; const IP p;`は、「ポインタがconst」**）。

## 6-4. ポインタのポインタ

```c
void alloc_int(int **out)           /* 呼び出し元のポインタ変数を、書き換える */
{
    *out = malloc(sizeof **out);
    if (*out) **out = 123;
}

int *p = NULL;
alloc_int(&p);                      /* pのアドレスを渡す */
```

- **「ポインタ変数を書き換えたい」ときは、そのポインタへのポインタを渡す**（**値渡しの1段上**）。
- **用途**：**関数内での確保、リストの先頭の更新**。

## 6-5. `cdecl`という道具

**`cdecl`というコマンド（`cdecl`や`cdecl.org`）で、宣言を英語に直せます**。**インストールの有無は環境による**（**確認できず**）。**慣れるまでの補助**として。

## 6-6. まとめ

- **宣言は名前から、右、左、括弧の外**の順に読む。
- **`const`は、すぐ左**。**`*`の左右で意味が変わる**。
- **複雑なものは、`typedef`で分ける**。

## 練習問題

次の宣言を**日本語で読んで**ください。

1. `char **argv;`
2. `int (*fp[4])(void);`
3. `const char *const names[3];`
4. `void (*signal(int, void (*)(int)))(int);`（**`signal`の宣言**。**難問**）

**答え**
1. **`char`へのポインタ**へのポインタ。
2. **引数なし・int戻りの関数へのポインタの配列（4個）**。
3. **`const char`へのconstポインタの配列（3個）**。
4. **`signal`は、「int と、`void (*)(int)`を受け取り、`void (*)(int)`を返す関数」**。

## 関連ページ
- [前：動的メモリとポインタ](./05-heap.html)
- [次：落とし穴とデバッグ](./07-pitfalls.html)

[← 講座の目次に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
