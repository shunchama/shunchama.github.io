---
layout: default
title: よくあるバグとデバッグ
parent: C言語：基礎
grand_parent: C言語
nav_order: 13
date: 2026-11-28
---

{% raw %}
# よくあるバグとデバッグ

## まず、警告を有効にする

```bash
gcc -std=c11 -Wall -Wextra -Wpedantic -g -fsanitize=address,undefined -o app app.c
```

| オプション | 効果 |
| --- | --- |
| `-Wall -Wextra` | 未使用の変数、代入と比較の取り違えなどを警告 |
| `-Wpedantic` | 規格に外れた書き方を警告 |
| `-g` | デバッグ情報（gdb用） |
| `-fsanitize=address` | 範囲外アクセス、use-after-free、リークを実行時に検出 |
| `-fsanitize=undefined` | 符号付き整数のオーバーフローなど、未定義動作を実行時に検出 |

**警告は、すべて直す**のが基本です。

## よくあるバグ

### 1. バッファオーバーフロー（範囲外の書き込み）

```c
char name[8];
strcpy(name, "very long name");    // 誤り：8バイトに収まらない
```

対策：`snprintf`や、サイズを指定する関数を使う。配列の添字の範囲を確認する。

### 2. 未初期化の変数

```c
int sum;                     // 値は不定
for (int i = 0; i < 5; i++) sum += i;   // 誤り：sum の初期値が不定
```

対策：**宣言と同時に初期化する**。

### 3. off-by-one（1つずれる）

```c
int a[5];
for (int i = 0; i <= 5; i++) a[i] = 0;   // 誤り：<= ではなく <
```

### 4. 符号付きと符号なしの比較

```c
unsigned int n = 0;
for (int i = 10; i >= n; i--) { ... }    // n が unsigned なので、i も unsigned に変換される
```

`size_t`（符号なし）と`int`を比べるときは、特に注意します。

### 5. `scanf`の使い方

```c
int x;
scanf("%d", x);        // 誤り：&x が必要
scanf("%s", buf);      // 危険：長さの指定がない（"%63s" のように指定する）
```

`scanf`の戻り値（読み取れた個数）を、必ず確認します。

### 6. 整数のオーバーフロー

```c
int a = INT_MAX;
a = a + 1;             // 未定義動作
```

### 7. 浮動小数点数の比較

```c
#include <stdio.h>
#include <math.h>

int main(void)
{
    double x = 0.1 + 0.2;
    printf("x == 0.3 : %s\n", x == 0.3 ? "true" : "false");           // 誤差のため false
    printf("|x - 0.3| < 1e-9 : %s\n", fabs(x - 0.3) < 1e-9 ? "true" : "false");
    return 0;
}
```

**実行結果**

```
x == 0.3 : false
|x - 0.3| < 1e-9 : true
```

### 8. `=`と`==`の取り違え、`if`の後の`;`

```c
if (x = 5) { ... }         // 代入になる
if (x == 5); { ... }       // 空文の後に、ブロックは常に実行される
```

### 9. 文字列の比較に`==`を使う

```c
if (s == "abc") { ... }    // 誤り：アドレスの比較。strcmp(s, "abc") == 0 を使う
```

### 10. 関数から、ローカル変数のアドレスを返す

[ポインタ](./pointers.html)の「よくあるミス」を参照。

## `assert`で前提を確かめる

```c
#include <stdio.h>
#include <assert.h>

int safe_div(int a, int b)
{
    assert(b != 0);        // 前提：b は 0 でない（違反したら、停止して位置を表示）
    return a / b;
}

int main(void)
{
    printf("%d\n", safe_div(10, 2));
    return 0;
}
```

**実行結果**

```
5
```

リリース用のビルドでは、`-DNDEBUG`を付けると、`assert`が無効になります。

## `printf`デバッグ

標準エラー出力（`stderr`）に、変数の値を出力して確かめます。

```c
fprintf(stderr, "DEBUG: i=%d sum=%d\n", i, sum);
```

## gdbの基本

```bash
gcc -g -O0 -o app app.c
gdb ./app
```

| コマンド | 内容 |
| --- | --- |
| `break main` / `b 25` | ブレークポイントの設定（関数名／行番号） |
| `run` / `r` | 実行 |
| `next` / `n` | 1行進む（関数の中には入らない） |
| `step` / `s` | 1行進む（関数の中に入る） |
| `continue` / `c` | 次のブレークポイントまで実行 |
| `print x` / `p x` | 変数の値を表示 |
| `backtrace` / `bt` | 呼び出しの履歴を表示（クラッシュ時に有効） |
| `watch x` | 変数が変化したら停止 |
| `quit` / `q` | 終了 |

プログラムが「Segmentation fault」で落ちたら、`gdb`で実行して、`bt`で、どこで落ちたか確認します。

## 落ちたときの考え方

1. **再現手順**を、最小限にする。
2. **`-fsanitize=address,undefined`で実行**して、エラーの位置を見る。
3. **`gdb`のバックトレース**で、落ちた場所と、呼び出しの経路を見る。
4. 変数の**値の範囲**（NULL、添字、サイズ）を疑う。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
