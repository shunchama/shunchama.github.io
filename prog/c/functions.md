---
layout: default
title: 関数
parent: C言語：基礎
grand_parent: C言語
nav_order: 4
date: 2026-11-28
---

{% raw %}
# 関数

## 定義と呼び出し

```c
#include <stdio.h>

// 関数の定義：戻り値の型 関数名(引数)
int add(int a, int b)
{
    return a + b;
}

void greet(const char *name)   // 戻り値がないときは void
{
    printf("こんにちは、%sさん\n", name);
}

int main(void)
{
    printf("%d\n", add(3, 4));
    greet("太郎");
    return 0;
}
```

**実行結果**

```
7
こんにちは、太郎さん
```

## プロトタイプ宣言

関数は、**使う前に宣言**されている必要があります。定義を`main`の後ろに書くときは、先に**プロトタイプ宣言**を書きます。

```c
#include <stdio.h>

int square(int x);        // プロトタイプ宣言

int main(void)
{
    printf("%d\n", square(7));
    return 0;
}

int square(int x)
{
    return x * x;
}
```

**実行結果**

```
49
```

## 値渡し

引数は**コピーが渡されます**（値渡し）。関数の中で引数を変えても、呼び出し元の変数は変わりません。呼び出し元の変数を変えたいときは、[ポインタ](./pointers.html)を渡します。

```c
#include <stdio.h>

void try_change(int x)
{
    x = 100;               // コピーを変えるだけ
    printf("関数の中: x = %d\n", x);
}

int main(void)
{
    int a = 1;
    try_change(a);
    printf("a = %d\n", a); // 1のまま
    return 0;
}
```

**実行結果**

```
関数の中: x = 100
a = 1
```

## 再帰

関数が、自分自身を呼び出すことを**再帰**といいます。**終了条件**が必要です。

```c
#include <stdio.h>

long long factorial(int n)
{
    if (n <= 1) return 1;                 // 終了条件
    return n * factorial(n - 1);
}

int fib(int n)
{
    if (n < 2) return n;
    return fib(n - 1) + fib(n - 2);       // 素朴な実装は遅い（指数時間）
}

int main(void)
{
    printf("10! = %lld\n", factorial(10));
    printf("fib(20) = %d\n", fib(20));
    return 0;
}
```

**実行結果**

```
10! = 3628800
fib(20) = 6765
```

## 変数のスコープと`static`

| 種類 | 内容 |
| --- | --- |
| **ローカル変数** | 関数（ブロック）内で宣言。関数を抜けると消える |
| **グローバル変数** | 関数の外で宣言。プログラム全体で使えるが、**多用は避ける** |
| **`static`なローカル変数** | 関数を抜けても値が残る |
| **`static`な関数・グローバル変数** | そのファイル内だけで使える（外部に公開しない） |

```c
#include <stdio.h>

int counter(void)
{
    static int count = 0;    // 最初の1回だけ初期化される
    count++;
    return count;
}

int main(void)
{
    counter();
    counter();
    printf("3回目: %d\n", counter());
    return 0;
}
```

**実行結果**

```
3回目: 3
```

## `main`関数の引数

コマンドライン引数を受け取るときは、`int main(int argc, char *argv[])`と書きます。`argc`は引数の個数、`argv`は引数の文字列の配列です（`argv[0]`はプログラム名）。

```c
#include <stdio.h>

int main(int argc, char *argv[])
{
    printf("引数の数: %d\n", argc);
    for (int i = 0; i < argc; i++) {
        (void)argv[i];
    }
    return 0;
}
```

**実行結果**

```
引数の数: 1
```

## 可変長引数

`printf`のように、引数の数が決まっていない関数は、`<stdarg.h>`で作れます。

```c
#include <stdio.h>
#include <stdarg.h>

int sum(int count, ...)
{
    va_list ap;
    va_start(ap, count);
    int total = 0;
    for (int i = 0; i < count; i++) {
        total += va_arg(ap, int);
    }
    va_end(ap);
    return total;
}

int main(void)
{
    printf("%d\n", sum(3, 10, 20, 30));
    return 0;
}
```

**実行結果**

```
60
```
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
