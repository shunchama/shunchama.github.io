---
layout: default
title: 5. メッセージの区切りと、部分的な送受信
parent: C言語：ネットワークプログラミング
grand_parent: C言語
nav_order: 5
date: 2026-12-17
---

{% raw %}
# 5. メッセージの区切りと部分的な送受信

**TCPで、最もつまずきやすい点**です。**TCPはバイトの「流れ」**で、**「メッセージ」という単位を持ちません**。

## 2回の`write`が、1回の`read`にまとまる

**クライアントが`AB`と`CD`を別々に2回送り、サーバーは少し遅れて、1回だけ`read`する**プログラム：

```c
#define _GNU_SOURCE
#include <netinet/in.h>
#include <sys/wait.h>
#include "netutil.h"

int main(void)
{
    int srv = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in addr;
    memset(&addr, 0, sizeof(addr));
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    if (bind(srv, (struct sockaddr *)&addr, sizeof(addr)) < 0) { perror("bind"); return 1; }
    listen(srv, 1);
    socklen_t alen = sizeof(addr);
    getsockname(srv, (struct sockaddr *)&addr, &alen);

    pid_t pid = fork();
    if (pid == 0) {
        close(srv);
        int c = socket(AF_INET, SOCK_STREAM, 0);
        connect(c, (struct sockaddr *)&addr, sizeof(addr));
        send_all(c, "AB", 2);                            /* 別々に2回送る */
        send_all(c, "CD", 2);
        close(c);
        _exit(0);
    }

    int conn = accept(srv, NULL, NULL);
    usleep(200 * 1000);                                  /* 受け取りを少し遅らせる */
    char buf[16];
    ssize_t n = read(conn, buf, sizeof(buf) - 1);
    buf[n] = '\0';
    printf("1回のreadで %zd バイト：%s\n", n, buf);
    close(conn);
    close(srv);
    waitpid(pid, NULL, 0);
    return 0;
}
```

**実行結果**

```
1回のreadで 4 バイト：ABCD
```

- **2回の送信が受信側では、1回の`read`で、4バイトとして返った**。**送信の区切りは、受信側に伝わらない**。
- 逆に**1回の`write`が、複数の`read`に分かれる**こともある（**大きなデータ、ネットワークの状況による**）。
- この挙動は、**環境・タイミングで変わる**ため、**「1回の`write`＝1回の`read`」を前提にしたコードは不安定**になる。

## 部分的な送受信

`send`や`write`は、**要求した全部を送り切るとは限りません**。戻り値（**送れたバイト数**）を見て、**残りを繰り返し送る**必要があります。`recv`や`read`も、**要求より少なく返る**ことがあります。

| 処理 | 戻り値の意味 |
| --- | --- |
| `send`／`write` | **送れたバイト数**（要求より少ないことがある）。**-1はエラー** |
| `recv`／`read` | **受け取ったバイト数**。**0は相手が閉じた**。**-1はエラー** |

- **`EINTR`（シグナルで中断された）**のときは、**やり直す**。

## 区切りを決める3つの方法

| 方式 | 内容 | 例 |
| --- | --- | --- |
| **固定長** | **毎回、同じバイト数** | 単純なバイナリプロトコル |
| **区切り文字** | **特定の文字（改行など）で、1件の終わりを示す** | **HTTPのヘッダ、SMTP、Redis（の一部）**。本文に、区切り文字が現れる場合の扱いが必要 |
| **長さ付き** | **先頭に、本文の長さを置く** | **バイナリ・プロトコル全般**。**任意のデータを送れる** |

## 長さ付きメッセージを実装する

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 620 196" style="width:100%;max-width:620px;height:auto" role="img" aria-label="長さ付きメッセージの形式">
<rect x="20" y="40" width="96" height="48" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.18"/><text x="68" y="60" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">長さ（4B）</text><text x="68" y="78" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">値：5</text><rect x="118" y="40" width="100" height="48" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.0"/><text x="168" y="60" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">本文（5B）</text><text x="168" y="78" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">Hello</text><rect x="220" y="40" width="96" height="48" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.18"/><text x="268" y="60" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">長さ（4B）</text><text x="268" y="78" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">値：0</text><rect x="318" y="40" width="96" height="48" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.18"/><text x="366" y="60" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">長さ（4B）</text><text x="366" y="78" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">値：27</text><rect x="416" y="40" width="190" height="48" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.0"/><text x="511" y="60" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">本文（27B）</text><text x="511" y="78" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">日本語のメッセージ</text><text x="20" y="24" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">TCPの上を流れるバイトの列（区切りはない）</text><text x="20" y="120" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">受信側の手順：</text><text x="40" y="142" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">①まず4バイト読む → 本文の長さ（ネットワーク順）を知る</text><text x="40" y="162" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">②その長さ分だけ、ちょうど読む（recv_all）→ 1件のメッセージが完成</text><text x="40" y="182" text-anchor="start" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">③長さが上限を超えていたら、読まずに拒否する（メモリを使い果たされないため）</text>
</svg>
</figure>

**ヘッダ（共通のユーティリティ）**：`send_all`（全部送り切る）、`recv_all`（ちょうど指定バイト数を受け取る）、`send_msg`・`recv_msg`（長さ付きメッセージ）。

```c
#ifndef NETUTIL_H
#define NETUTIL_H
#include <arpa/inet.h>
#include <errno.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

/* len バイトを、すべて送り切る（途中までしか送れなくても繰り返す） */
static inline int send_all(int fd, const void *buf, size_t len)
{
    const char *p = buf;
    while (len > 0) {
        ssize_t n = send(fd, p, len, MSG_NOSIGNAL);
        if (n < 0) {
            if (errno == EINTR) continue;             /* シグナルで中断されたら、やり直す */
            return -1;
        }
        p += n;
        len -= (size_t)n;
    }
    return 0;
}

/* ちょうど len バイトを、受け取り切る。相手が先に閉じたら -1 */
static inline int recv_all(int fd, void *buf, size_t len)
{
    char *p = buf;
    while (len > 0) {
        ssize_t n = recv(fd, p, len, 0);
        if (n == 0) return -1;                        /* 相手が接続を閉じた */
        if (n < 0) {
            if (errno == EINTR) continue;
            return -1;
        }
        p += n;
        len -= (size_t)n;
    }
    return 0;
}

/* [4バイト：本文の長さ（ネットワーク順）][本文] の形式で送る */
static inline int send_msg(int fd, const char *body, uint32_t len)
{
    uint32_t be = htonl(len);
    if (send_all(fd, &be, sizeof(be)) < 0) return -1;
    return send_all(fd, body, len);
}

/* 1件受け取る。戻り値：本文の長さ。上限を超える長さは拒否して -2、通信エラーは -1 */
static inline long recv_msg(int fd, char *out, size_t cap)
{
    uint32_t be;
    if (recv_all(fd, &be, sizeof(be)) < 0) return -1;
    uint32_t len = ntohl(be);
    if (len >= cap) {
        printf("拒否: 長さ %u は上限（%zu）を超える\n", len, cap - 1);
        return -2;
    }
    if (recv_all(fd, out, len) < 0) return -1;
    out[len] = '\0';
    return (long)len;
}
#endif
```

- **`MSG_NOSIGNAL`**：**相手が閉じた接続へ送ったとき、プロセスが`SIGPIPE`で終了するのを防ぐ**（[堅牢にするために](./robust.html)）。
- **長さは、4バイトの整数で、`htonl`を通して、ネットワーク順で送る**。
- **`recv_msg`は、本文を読む前に、長さを検査**している（`len >= cap`）。**悪意のある相手が巨大な長さを送ってきても、巨大なメモリを確保したり、バッファからあふれたりしない**ように、**上限を超える長さは、読まずに拒否する**。

**使ってみる**（クライアントが4件のメッセージを送る。最後の1件は上限より大きい）：

```c
#define _GNU_SOURCE
#include <netinet/in.h>
#include <sys/wait.h>
#include "netutil.h"

int main(void)
{
    int srv = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in addr;
    memset(&addr, 0, sizeof(addr));
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    addr.sin_port = 0;                                   /* OSに空きポートを選ばせる */
    if (bind(srv, (struct sockaddr *)&addr, sizeof(addr)) < 0) { perror("bind"); return 1; }
    listen(srv, 1);
    socklen_t alen = sizeof(addr);
    getsockname(srv, (struct sockaddr *)&addr, &alen);

    pid_t pid = fork();
    if (pid == 0) {                                      /* クライアント */
        close(srv);
        int c = socket(AF_INET, SOCK_STREAM, 0);
        if (connect(c, (struct sockaddr *)&addr, sizeof(addr)) < 0) _exit(1);
        send_msg(c, "Hello", 5);
        send_msg(c, "", 0);                              /* 空のメッセージも区別できる */
        const char *jp = "日本語のメッセージ";
        send_msg(c, jp, (uint32_t)strlen(jp));
        char big[600];
        memset(big, 'x', sizeof(big));
        send_msg(c, big, sizeof(big));                   /* 上限より大きい本文 */
        close(c);
        _exit(0);
    }

    int conn = accept(srv, NULL, NULL);
    char buf[256];
    long n;
    int count = 0;
    while ((n = recv_msg(conn, buf, sizeof(buf))) >= 0) {
        count++;
        printf("メッセージ%d: %ld バイト「%s」\n", count, n, buf);
    }
    if (n == -2) printf("不正な長さのメッセージを受けたので、接続を切る\n");
    close(conn);
    close(srv);
    waitpid(pid, NULL, 0);
    return 0;
}
```

**実行結果**

```
メッセージ1: 5 バイト「Hello」
メッセージ2: 0 バイト「」
メッセージ3: 27 バイト「日本語のメッセージ」
拒否: 長さ 600 は上限（255）を超える
不正な長さのメッセージを受けたので、接続を切る
```

- **空のメッセージ（0バイト）も、区別できた**。**日本語（UTF-8で27バイト）も、そのまま届いた**。
- **上限を超える（600バイトの）メッセージは拒否され、接続を切った**。

## 注意点

- **長さのフィールドは符号なし整数で**。**符号付きだと負の値で、検査をすり抜ける**脆弱性になる。
- **受け取った長さをそのまま`malloc`に渡さない**。**上限を決める**。
- **文字列として扱うなら、末尾の`'\0'`を自分で付ける**（このコードの`out[len] = '\0'`）。
- **プロトコルに、バージョン番号やメッセージの種類を最初から入れておく**と後で拡張しやすい。

## 次に読む

[6. HTTPサーバーを手書きする](./http.html)

{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
