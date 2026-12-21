---
layout: default
title: 4. 文字列とポインタ
parent: C言語：ポインタマスター講座
grand_parent: C言語
nav_order: 4
date: 2026-12-21
---

# 4. 文字列とポインタ（`char a[]`と`char *p`の違い）

## 4-1. 文字列は、`\0`で終わる`char`の列

**Cに文字列型はありません**。**`char`の配列で末尾に、`'\0'`（ヌル文字）が、ある**ものを文字列と呼びます。

## 4-2. 配列とポインタの違い

```c
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

int main(void)
{
    char a[] = "hello";          /* 配列：6バイトを確保し、文字列をコピー */
    const char *p = "hello";     /* ポインタ：文字列リテラルを指す */
    printf("sizeof(a)=%zu sizeof(p)=%zu strlen(a)=%zu\n", sizeof(a), sizeof(p), strlen(a));

    a[0] = 'H';                  /* 配列は、書き換えられる */
    printf("%s %s\n", a, p);

    char *d = strdup(p);         /* ヒープに、コピーを作る（POSIX） */
    d[0] = 'J';
    printf("%s %s\n", d, p);
    free(d);
    return 0;
}
```

```text
sizeof(a)=6 sizeof(p)=8 strlen(a)=5
Hello hello
Jello hello
```

| | `char a[] = "hello"` | `const char *p = "hello"` |
| --- | --- | --- |
| **実体** | **6バイトの配列（コピー）** | **ポインタ（8バイト）がリテラルを指す** |
| **書き換え** | **できる** | **できない（未定義動作）** |
| **`sizeof`** | **6** | **8（64ビット）** |
| **代入** | **`a = ...`は、不可**（配列は代入できない） | **`p = ...`は、可** |

- **文字列リテラルを指す、ポインタは、`const char *`で受ける**。**書き換えると未定義動作**（**多くの環境でクラッシュ**）。
- **`strdup`は、POSIXの関数**（C23で標準化）。**使った後、`free`が、必要**。

## 4-3. 文字列の配列

```c
const char *names[] = {"alice", "bob", "carol"};
for (int i = 0; i < 3; i++) printf("%s(%zu) ", names[i], strlen(names[i]));
```

```text
alice(5) bob(3) carol(5) 
```

- **`names`は、「`const char`へのポインタ」の配列**。**各要素は、別々の文字列リテラルを指す**。

## 4-4. `argv`

```c
int main(int argc, char **argv)
{
    printf("argc=%d\n", argc);
    /* argv[0] はプログラム名、argv[argc] は NULL */
}
```

- **`argv`は、`char *`の配列の先頭**。**`char **argv`と、`char *argv[]`は、同じ**。

## 4-5. `strtok`と元の文字列の破壊

```c
char buf[16];
strcpy(buf, "a,b,c");
for (char *t = strtok(buf, ","); t; t = strtok(NULL, ","))
    printf("[%s]", t);
```

```text
[a][b][c]
```

- **`strtok`は、区切り文字を、`\0`に書き換える**。**元の文字列が壊れる**ので、**リテラルを直接、渡してはいけない**（**配列にコピーしてから**）。
- **内部状態を持つので、スレッドセーフではない**（**`strtok_r`を使う**）。

## 4-6. バッファオーバーフロー

```c
char buf[8];
strcpy(buf, "this is too long");     /* 範囲外に書く：未定義動作 */
```

- **`strcpy`・`gets`・`sprintf`は、長さを確認しない**。**`snprintf`・`strncpy`（使い方に注意）・長さを渡す、方式**を使う。
- **セキュリティ上の脆弱性の代表的な原因**です（[セキュリティ入門](../../../security/)）。

## 4-7. まとめ

- **`char a[]`は、配列（書き換え可）。`char *p`は、ポインタ（リテラルは書き換え不可）**。
- **リテラルを指すときは、`const char *`**。
- **`\0`と長さの管理がすべて**。**範囲外への書き込みは、未定義動作**。

## 練習問題

1. 自作の`my_strlen(const char *s)`をポインタだけで書く。
2. `my_strcpy(char *dst, const char *src)`を書き、**`dst`の大きさを考える必要がある理由**を説明する。
3. `char *s = "abc"; s[0] = 'X';`は、**なぜ、危ないか**？（**リテラルは、読み取り専用の領域**にあることが、多い）

## 関連ページ
- [前：関数とポインタ](./03-function.html)
- [次：動的メモリとポインタ](./05-heap.html)
- [C言語：文字列](../strings.html)

[← 講座の目次に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
