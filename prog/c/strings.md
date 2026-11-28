---
layout: default
title: 文字列
parent: C言語：基礎
grand_parent: C言語
nav_order: 6
date: 2026-11-28
---

{% raw %}
# 文字列

C言語には、文字列専用の型がありません。**終端が`'\0'`（ヌル文字）の`char`配列**が、文字列です。

```c
#include <stdio.h>

int main(void)
{
    char s[] = "abc";     // {'a', 'b', 'c', '\0'} の4バイト
    printf("%s\n", s);
    printf("sizeof=%zu\n", sizeof(s));
    return 0;
}
```

**実行結果**

```
abc
sizeof=4
```

## 文字列リテラル

`"text"`と書いた文字列リテラルは、**書き換えてはいけません**（未定義動作）。

| 書き方 | 意味 |
| --- | --- |
| `char s[] = "abc";` | 配列に**コピー**される。変更できる |
| `const char *p = "abc";` | リテラルを指す。**変更できない**ので`const`を付ける |

## 主な文字列関数（`string.h`）

| 関数 | 内容 |
| --- | --- |
| `strlen(s)` | 文字列の長さ（`'\0'`は含まない） |
| `strcmp(a, b)` | 比較。等しければ`0` |
| `strncmp(a, b, n)` | 先頭`n`文字を比較 |
| `strcpy(dst, src)` | コピー（**長さを検査しない。危険**） |
| `strncpy(dst, src, n)` | `n`文字までコピー（**終端が付かない場合がある**） |
| `strcat(dst, src)` | 連結（長さを検査しない） |
| `strchr(s, c)` / `strrchr` | 文字を探す |
| `strstr(s, sub)` | 部分文字列を探す |
| `memcpy` / `memset` | メモリのコピー／埋め尽くし |

```c
#include <stdio.h>
#include <string.h>

int main(void)
{
    const char *a = "apple";
    const char *b = "banana";
    printf("len=%zu\n", strlen(a));
    printf("cmp=%s\n", strcmp(a, b) < 0 ? "a < b" : "a >= b");

    const char *p = strstr("hello world", "wor");
    if (p != NULL) printf("見つかった: %s\n", p);

    const char *q = strchr("a,b,c", ',');
    printf("最初の , 以降: %s\n", q);
    return 0;
}
```

**実行結果**

```
len=5
cmp=a < b
見つかった: world
最初の , 以降: ,b,c
```

## 安全に文字列を作る：`snprintf`

`strcpy`や`sprintf`は、**コピー先の大きさを確認しない**ため、バッファオーバーフローの原因になります。**`snprintf`**（書き込む最大サイズを指定できる）を使うのが安全です。

```c
#include <stdio.h>

// バッファの大きさ n を超えては、書き込まない
void copy_safe(char *dst, size_t n, const char *src)
{
    snprintf(dst, n, "%s", src);
}

int main(void)
{
    char buf[16];
    int n = snprintf(buf, sizeof(buf), "%s-%d", "item", 12345);
    printf("buf=%s (書こうとした長さ=%d)\n", buf, n);

    // 小さすぎるバッファでも、途切れるだけで安全
    char small[6];
    copy_safe(small, sizeof(small), "overflow");
    printf("small=%s\n", small);
    return 0;
}
```

**実行結果**

```
buf=item-12345 (書こうとした長さ=10)
small=overf
```

## 文字と数値

```c
#include <stdio.h>
#include <ctype.h>
#include <stdlib.h>

int main(void)
{
    // 文字の判定・変換（ctype.h）
    printf("%d %d %d\n", isdigit('7') != 0, isalpha('7') != 0, isspace(' ') != 0);
    printf("%c %c\n", toupper('a'), tolower('Z'));

    // 文字列 → 数値：strtol（エラー検査ができる。atoiは使わない）
    const char *s = "123abc";
    char *end;
    long v = strtol(s, &end, 10);
    printf("値=%ld 変換できなかった残り=\"%s\"\n", v, end);

    double d = strtod("3.14", NULL);
    printf("%f\n", d);

    // 数字の文字 → 数値
    printf("%d\n", '7' - '0');
    return 0;
}
```

**実行結果**

```
1 0 1
A z
値=123 変換できなかった残り="abc"
3.140000
7
```

## 文字列を入力する：`fgets`

`gets`は使ってはいけません（C11で削除）。`scanf("%s")`も、長さを指定しないと危険です。1行読むときは、**`fgets`**を使います。

```c
#include <stdio.h>
#include <string.h>

int main(void)
{
    char line[64];
    if (fgets(line, sizeof(line), stdin) != NULL) {
        line[strcspn(line, "\n")] = '\0';     // 末尾の改行を取り除く
        printf("入力: %s\n", line);
    }
    return 0;
}
```

## 文字列を1文字ずつ処理する

```c
#include <stdio.h>

int main(void)
{
    const char *s = "Hello, C";
    int upper = 0;
    for (int i = 0; s[i] != '\0'; i++) {
        if (s[i] >= 'A' && s[i] <= 'Z') upper++;
    }
    printf("大文字: %d個\n", upper);
    return 0;
}
```

**実行結果**

```
大文字: 2個
```

## 日本語（マルチバイト文字）

`char`は1バイトです。UTF-8の日本語は、1文字が**3バイト**になるため、`strlen("日本語")`は`9`を返します。文字数を数えたい場合は、UTF-8のルールに従って自分で数えるか、ライブラリを使います。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
