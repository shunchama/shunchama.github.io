---
layout: default
title: プリプロセッサとヘッダファイル
parent: C言語：基礎
grand_parent: C言語
nav_order: 11
date: 2026-11-28
---

{% raw %}
# プリプロセッサとヘッダファイル

`#`で始まる行は、コンパイルの前に処理される**プリプロセッサ指令**です。

## `#include`

| 書き方 | 探す場所 |
| --- | --- |
| `#include <stdio.h>` | 標準ライブラリ（システムのヘッダ） |
| `#include "myheader.h"` | 自分のプロジェクトのヘッダ（まず、カレントディレクトリ） |

## `#define`：定数とマクロ

```c
#include <stdio.h>

#define PI 3.14159                 // 定数
#define SQUARE(x) ((x) * (x))      // 関数形式のマクロ
#define MAX(a, b) ((a) > (b) ? (a) : (b))

int main(void)
{
    printf("%f\n", PI * SQUARE(2));
    printf("%d\n", MAX(3, 8));
    return 0;
}
```

**実行結果**

```
12.566360
8
```

### マクロの落とし穴

- **引数と全体を、括弧で囲む**。`#define SQUARE(x) x * x`は、`SQUARE(1 + 2)`が`1 + 2 * 1 + 2`になり、期待と違う。
- **引数が、複数回評価される**。`SQUARE(i++)`は、`i`が2回増える。
- マクロは型検査されない。可能なら、**`const`変数、`enum`、`static inline`関数**を使う。

```c
#include <stdio.h>

#define BAD_SQUARE(x) x * x
#define GOOD_SQUARE(x) ((x) * (x))

int main(void)
{
    printf("%d\n", BAD_SQUARE(1 + 2));     // 1 + 2 * 1 + 2 = 5
    printf("%d\n", GOOD_SQUARE(1 + 2));    // 9
    return 0;
}
```

**実行結果**

```
5
9
```

## 条件付きコンパイル

```c
#include <stdio.h>

#define DEBUG 1

int main(void)
{
#if DEBUG
    printf("デバッグモード\n");
#endif

#ifdef __linux__
    printf("Linux\n");
#elif defined(_WIN32)
    printf("Windows\n");
#else
    printf("その他のOS\n");
#endif
    return 0;
}
```

**実行結果**

```
デバッグモード
Linux
```

コマンドラインで定義することもできます：`gcc -DDEBUG=1 main.c`。

## 複数のファイルに分ける

プログラムが大きくなったら、**宣言を`.h`（ヘッダ）、実装を`.c`**に分けます。

**mathutil.h**

```c
#ifndef MATHUTIL_H      // インクルードガード：二重取り込みを防ぐ
#define MATHUTIL_H

int add(int a, int b);
int square(int x);

#endif
```

**mathutil.c**

```c
#include "mathutil.h"

int add(int a, int b) { return a + b; }
int square(int x) { return x * x; }
```

**main.c**

```c
#include <stdio.h>
#include "mathutil.h"

int main(void)
{
    printf("%d\n", add(2, 3));
    printf("%d\n", square(4));
    return 0;
}
```

**コンパイル**

```bash
gcc -std=c11 -Wall -Wextra -o app main.c mathutil.c
```

オブジェクトファイルに分けて、段階的にビルドもできます。

```bash
gcc -c -Wall main.c        # main.o を作る
gcc -c -Wall mathutil.c    # mathutil.o を作る
gcc -o app main.o mathutil.o
```

### ヘッダファイルの決まり

- ヘッダには、**宣言**（関数のプロトタイプ、型、`extern`変数、マクロ）を書く。**関数や変数の定義は書かない**。
- 必ず**インクルードガード**（または`#pragma once`）を付ける。
- 外部に公開しない関数は、`.c`の中で`static`にする。

## `Makefile`

ビルドを自動化する、`make`の設定ファイルです。

```make
CC = gcc
CFLAGS = -std=c11 -Wall -Wextra -g

app: main.o mathutil.o
	$(CC) -o app main.o mathutil.o

%.o: %.c mathutil.h
	$(CC) $(CFLAGS) -c $<

clean:
	rm -f app *.o
```

（コマンドの行頭は、**タブ文字**にします。）

## 定義済みマクロ

| マクロ | 内容 |
| --- | --- |
| `__FILE__` | ソースのファイル名 |
| `__LINE__` | 行番号 |
| `__func__` | 関数名（C99） |
| `__DATE__` / `__TIME__` | コンパイルした日時 |

```c
#include <stdio.h>

#define LOG(msg) printf("[%s:%d %s] %s\n", __FILE__, __LINE__, __func__, msg)

int main(void)
{
    LOG("start");
    return 0;
}
```

**実行結果**

```
[a.c:7 main] start
```
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
