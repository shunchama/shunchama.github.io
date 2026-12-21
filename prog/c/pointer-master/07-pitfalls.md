---
layout: default
title: 7. 落とし穴とデバッグ
parent: C言語：ポインタマスター講座
grand_parent: C言語
nav_order: 7
date: 2026-12-21
---

# 7. 落とし穴とデバッグ（未定義動作・ASan・練習問題）

## 7-1. 未定義動作（UB）とは

言語の規格が「何が起きてもよい」と定めている動作です。クラッシュするとは限らず、「たまたま動く」こともあります。**環境・最適化・別の変更で突然、壊れる**ので「動いたから、よい」は通用しません。

| ポインタの未定義動作 | 例 |
| --- | --- |
| `NULL`・無効な番地の参照 | `*NULL`、解放後の領域 |
| 配列の範囲外のアクセス | `a[5]`（要素数5） |
| 未初期化のポインタの使用 | `int *p; *p = 1;` |
| ローカル変数の番地を関数外で使う | ダングリングポインタ |
| 二重解放 | `free(p); free(p);` |
| 型の合わない、アクセス | 厳密なエイリアシング違反 |
| 整列の違反 | `int`を4バイト境界でない番地から、読む |

## 7-2. AddressSanitizer（ASan）で検出する

gccとclangは、`-fsanitize=address,undefined`で実行時に、多くのバグを検出します。

```bash
gcc -g -fsanitize=address,undefined bad.c -o bad
./bad 1
```

次のプログラムの各ケースをASanで確認しました（`bad.c`、引数`1`〜`4`で切り替え）。

```c
#include <stdlib.h>
#include <stdio.h>

int main(int argc, char **argv)
{
    int which = argc > 1 ? atoi(argv[1]) : 0;
    int *p = malloc(4 * sizeof *p);
    if (which == 1) { p[4] = 1; }                          /* 範囲外 */
    if (which == 2) { free(p); p[0] = 1; }                 /* 解放後の使用 */
    if (which == 3) { free(p); free(p); return 0; }        /* 二重解放 */
    if (which == 4) { int *q; printf("%d\n", *q); }        /* 未初期化 */
    if (which == 0) { free(p); p = NULL; puts("ok"); }
    return 0;
}
```

| 引数 | 検出内容（ASanの出力の要点） |
| --- | --- |
| `0` | `ok`（正常） |
| `1` | `heap-buffer-overflow`（16バイトの領域の0バイト後ろに4バイト書き込み） |
| `2` | `heap-use-after-free`（解放済みの領域に書き込み） |
| `3` | `attempting double-free` |
| `4` | UBSanが`misaligned address`を報告（未初期化ポインタの値による）。さらに、`malloc`した領域のリークも検出 |

- ASanの報告には、「どこで確保され、どこで解放されたか」の呼び出し履歴が付くので**原因の特定が速い**。
- **実行が2倍程度、遅く、メモリも増える**。開発・テスト用で製品版には使わないことが多い。

## 7-3. その他のツール

| ツール | 内容 |
| --- | --- |
| valgrind | コンパイルし直さず、実行時にメモリエラーを検出（遅い） |
| `-Wall -Wextra` | コンパイル時の警告（`sizeof`の誤用、未使用、型の不一致など）。必ず、有効にする |
| gdb | **`print *p`、`x/16xb p`でメモリの中身を見る** |
| `-fsanitize=undefined` | 整数オーバーフロー、整列違反などを検出 |

## 7-4. コーディングの作法

1. **ポインタは宣言と同時に初期化**（`NULL`でも、よい）。
2. **`malloc`の結果を確認**。`free`後に、`NULL`を代入。
3. **配列を渡すときは、要素数も渡す**。
4. **読むだけの引数は、`const`**。
5. **長さを確認する関数を使う**（`snprintf`など）。
6. **確保・解放の責任者（所有者）を決める**。関数のコメントに書く（**`/* */`を使う**）。
7. ASanと`-Wall -Wextra`を常用する。

## 7-5. 総合練習

### 練習1：文字列の反転

`void reverse(char *s)`を**ポインタ2本（先頭と末尾）**で書く。`"hello"`リテラルを直接、渡すとどうなるかも考える。

### 練習2：動的な整数のスタック

`typedef struct { int *data; size_t len, cap; } Stack;`を定義し、`push`（容量が足りなければ、`realloc`で2倍に）、`pop`、`free_stack`を書く。ASanでリークとエラーがないことを確認する。

### 練習3：関数ポインタでソート方向を切り替える

`int (*cmp)(const void *, const void *)`を**昇順と降順で切り替え**て、`qsort`を呼ぶ。

### 練習4：連結リストの反転

**ポインタのつなぎ替えだけで反転**する（`prev`、`cur`、`next`の3本）。

### 練習5：宣言を読む

`int (*(*f)(int))[3];`を**日本語で読む**（答え：`f`は`int`を受け取り、「`int` 3個の配列へのポインタ」を返す、関数へのポインタ）。

## 7-6. 総まとめ

| 章 | キーワード |
| --- | --- |
| 1 | **番地、`&`と`*`、型は指す先の読み方** |
| 2 | **`a[i]`は`*(a+i)`、配列はポインタに変わる、関数に渡すと長さが消える** |
| 3 | 値渡し、`const`、関数ポインタ、`qsort`、ローカルの番地を返さない |
| 4 | **`\0`終端、`char a[]`と`char *p`、リテラルは書き換え不可** |
| 5 | `malloc`/`free`、`realloc`、連結リスト、リーク・二重解放 |
| 6 | 右左ルール、`const`は、すぐ左、`typedef` |
| 7 | 未定義動作、ASan、`-Wall -Wextra` |

**ポインタは「番地を扱う道具」**でメモリの図を頭に描ければ、迷いません。次は[ポインタの応用技法](../advanced/pointer-techniques.html)で、設計の中での使い方へ。

## 関連ページ
- [前：複雑な宣言の読み方](./06-declaration.html)
- [講座の目次](./)
- [C言語：デバッグ](../debug.html)
- [ポインタの応用技法](../advanced/pointer-techniques.html)

[← 講座の目次に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
