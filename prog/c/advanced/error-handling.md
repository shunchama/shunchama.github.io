---
layout: default
title: エラー処理の設計
parent: C言語：中上級テクニック
grand_parent: C言語
nav_order: 6
date: 2026-11-28
---

{% raw %}
# エラー処理の設計

C言語には、例外がありません。**エラーを、どう伝えて、どう後始末するか**は、設計の重要な要素です。

## 1. 戻り値とエラーコード

| 方式 | 例 | 注意 |
| --- | --- | --- |
| 成功`0`、失敗`-1`（または負のエラーコード） | `open`、`close` | 呼び出し側が、必ず確認する |
| `NULL`を返す | `malloc`、`fopen` | `NULL`の確認が必要 |
| `errno`を設定 | 標準ライブラリ、POSIX | **成功時には、変更されない**ので、呼び出し前に`0`にする |
| **結果と状態を分ける** | `bool f(T *out)` | **戻り値とエラーを混同しない**。有効な範囲全体が、結果になる関数に向く |

```c
#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <string.h>
#include <limits.h>

typedef enum { OK = 0, ERR_EMPTY, ERR_FORMAT, ERR_RANGE } Status;

static const char *status_str(Status s)
{
    static const char *t[] = {"成功", "空の文字列", "数値の形式が不正", "範囲外"};
    return t[s];
}

// 結果は out に入れ、戻り値で、成否と原因を返す
static Status parse_int(const char *s, int *out)
{
    if (s == NULL || *s == '\0') return ERR_EMPTY;
    char *end;
    errno = 0;
    long v = strtol(s, &end, 10);
    if (*end != '\0') return ERR_FORMAT;
    if (errno == ERANGE || v < INT_MIN || v > INT_MAX) return ERR_RANGE;
    *out = (int)v;
    return OK;
}

int main(void)
{
    const char *inputs[] = {"123", "", "12ab", "99999999999999999999"};
    for (int i = 0; i < 4; i++) {
        int v = 0;
        Status st = parse_int(inputs[i], &v);
        printf("\"%s\" -> %s", inputs[i], status_str(st));
        if (st == OK) printf(" (%d)", v);
        printf("\n");
    }
    return 0;
}
```

**実行結果**

```
"123" -> 成功 (123)
"" -> 空の文字列
"12ab" -> 数値の形式が不正
"99999999999999999999" -> 範囲外
```

## 2. `goto cleanup`パターン

**複数のリソースを確保する関数**では、途中の失敗で、確保済みのものを解放しなければなりません。`goto`で、**後始末を1か所にまとめる**書き方は、Linuxカーネルなどで広く使われています。

```c
#include <stdio.h>
#include <stdlib.h>

static int process(const char *path)
{
    int rc = -1;
    FILE *fp = NULL;
    char *buf = NULL;

    fp = fopen(path, "r");
    if (fp == NULL) { fprintf(stderr, "開けない: %s\n", path); goto cleanup; }

    buf = malloc(1024);
    if (buf == NULL) goto cleanup;

    if (fgets(buf, 1024, fp) == NULL) { fprintf(stderr, "読めない\n"); goto cleanup; }
    printf("1行目: %s", buf);
    rc = 0;                                  // 成功

cleanup:                                      // 成功でも失敗でも、必ずここを通る
    free(buf);                                // NULL なら何も起きない
    if (fp) fclose(fp);
    return rc;
}

int main(void)
{
    printf("rc=%d\n", process("/nonexistent/file.txt"));
    return 0;
}
```

**実行結果**

```
rc=-1
```

**ポイント**：ポインタを、**`NULL`で初期化**しておけば、後始末は、どの地点から飛んできても安全です（`free(NULL)`は何もしない）。

## 3. 呼び出し元に、エラー情報を伝える設計

```c
#include <stdio.h>
#include <string.h>

typedef struct {
    int code;
    char message[64];
} Error;

static int safe_div(int a, int b, int *out, Error *err)
{
    if (b == 0) {
        if (err) { err->code = 1; snprintf(err->message, sizeof(err->message), "0で割れません (%d / %d)", a, b); }
        return -1;
    }
    *out = a / b;
    return 0;
}

int main(void)
{
    int r;
    Error e = {0, ""};
    if (safe_div(10, 2, &r, &e) == 0) printf("結果: %d\n", r);
    if (safe_div(1, 0, &r, &e) != 0) printf("エラー(%d): %s\n", e.code, e.message);
    return 0;
}
```

**実行結果**

```
結果: 5
エラー(1): 0で割れません (1 / 0)
```

## 4. `setjmp` / `longjmp`（非局所ジャンプ）

**深い呼び出しの途中から、一気に脱出**できます。**例外の簡易版**ですが、`free`などの後始末が飛ばされるため、**使いどころは限定的**です（パーサの致命的エラー、`libpng`などが使用）。

```c
#include <stdio.h>
#include <setjmp.h>

static jmp_buf env;

// depth の深さまで再帰し、fail_at に達したらエラーとして脱出する
static void deep(int depth, int fail_at)
{
    if (depth == fail_at) {
        printf("深さ %d でエラー発生：一気に脱出する\n", depth);
        longjmp(env, 42);
    }
    if (depth < 100) deep(depth + 1, fail_at);
}

int main(void)
{
    int code = setjmp(env);          // 最初は 0 を返す。longjmp されると、その値で戻ってくる
    if (code == 0) {
        deep(0, 50);
        printf("ここには来ない\n");
    } else {
        printf("復帰: code=%d\n", code);
    }
    return 0;
}
```

**実行結果**

```
深さ 50 でエラー発生：一気に脱出する
復帰: code=42
```

**注意**：`setjmp`の後に変更したローカル変数は、`volatile`にしないと、値が不定になることがあります。

## 5. `atexit`と終了処理

```c
#include <stdio.h>
#include <stdlib.h>

static void cleanup1(void) { printf("後始末1\n"); }
static void cleanup2(void) { printf("後始末2\n"); }

int main(void)
{
    atexit(cleanup1);
    atexit(cleanup2);              // 登録と逆の順に呼ばれる
    printf("main の処理\n");
    return 0;
}
```

**実行結果**

```
main の処理
後始末2
後始末1
```

## 6. エラーメッセージ

- **どこで、何が、なぜ**失敗したかを書く（`"cannot open 'x.txt': No such file or directory"`）。
- `errno`の文字列は、`strerror(errno)`、または`perror("メッセージ")`。
- エラーは**`stderr`**に出力する。`stdout`と区別でき、リダイレクトしても残る。

```c
#include <stdio.h>
#include <errno.h>
#include <string.h>

int main(void)
{
    FILE *fp = fopen("/nonexistent/x.txt", "r");
    if (!fp) {
        fprintf(stderr, "cannot open file: %s\n", strerror(errno));
        printf("errno=%d (ENOENT=%d)\n", errno, ENOENT);
    }
    return 0;
}
```

**実行結果**

```
errno=2 (ENOENT=2)
```

## 7. 契約による設計（`assert`との使い分け）

| | 使いどころ |
| --- | --- |
| `assert` | **プログラマのミス**（内部の前提条件の違反）。リリースでは無効にできる |
| 戻り値のエラー | **実行時に起こりうる事態**（ファイルがない、入力が不正、メモリ不足） |

**外部からの入力を、`assert`で検査してはいけません**（`-DNDEBUG`で消えます）。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
