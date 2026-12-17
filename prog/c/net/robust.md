---
layout: default
title: 7. 堅牢にするために（エラー・タイムアウト・シグナル）
parent: C言語：ネットワークプログラミング
grand_parent: C言語
nav_order: 7
date: 2026-12-17
---

{% raw %}
# 7. 堅牢にするために（エラー・タイムアウト・シグナル）

**ネットワークは失敗するもの**です。**相手が突然切れる、返事が来ない、再起動が詰まる**。実際のサーバーで必ず出会う問題と対処を確認します。

**以下の4つのデモは、1つのプログラムにまとめて、動作を確認**しました。

```c
#define _GNU_SOURCE
#include <netinet/in.h>
#include <signal.h>
#include <sys/time.h>
#include <sys/wait.h>
#include <time.h>
#include "netutil.h"

static int make_listener(unsigned short port, int reuse, struct sockaddr_in *out)
{
    int s = socket(AF_INET, SOCK_STREAM, 0);
    if (reuse) {
        int on = 1;
        setsockopt(s, SOL_SOCKET, SO_REUSEADDR, &on, sizeof(on));
    }
    memset(out, 0, sizeof(*out));
    out->sin_family = AF_INET;
    out->sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    out->sin_port = htons(port);
    if (bind(s, (struct sockaddr *)out, sizeof(*out)) < 0) { close(s); return -errno; }
    listen(s, 4);
    return s;
}

static long now_ms(void)
{
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec * 1000L + ts.tv_nsec / 1000000L;
}

/* 1. 相手が先に閉じた接続へ送る：MSG_NOSIGNALなら、シグナルでなくエラーになる */
static void demo_epipe(void)
{
    struct sockaddr_in a;
    int srv = make_listener(0, 1, &a);
    socklen_t al = sizeof(a);
    getsockname(srv, (struct sockaddr *)&a, &al);
    pid_t pid = fork();
    if (pid == 0) {                                      /* 受け付けて、すぐ閉じるサーバー役 */
        int c = accept(srv, NULL, NULL);
        close(c);
        _exit(0);
    }
    close(srv);
    int fd = socket(AF_INET, SOCK_STREAM, 0);
    connect(fd, (struct sockaddr *)&a, sizeof(a));
    usleep(200 * 1000);
    ssize_t r1 = send(fd, "a", 1, MSG_NOSIGNAL);
    printf("1回目の送信: %zd\n", r1);
    usleep(200 * 1000);
    ssize_t r2 = send(fd, "b", 1, MSG_NOSIGNAL);
    printf("2回目の送信: %zd（%s）\n", r2, r2 < 0 ? strerror(errno) : "成功");
    close(fd);
    waitpid(pid, NULL, 0);
}

/* 2. 受信のタイムアウト */
static void demo_timeout(void)
{
    struct sockaddr_in a;
    int srv = make_listener(0, 1, &a);
    socklen_t al = sizeof(a);
    getsockname(srv, (struct sockaddr *)&a, &al);
    pid_t pid = fork();
    if (pid == 0) {                                      /* 返事をしないサーバー役 */
        int c = accept(srv, NULL, NULL);
        sleep(1);
        close(c);
        _exit(0);
    }
    close(srv);
    int fd = socket(AF_INET, SOCK_STREAM, 0);
    connect(fd, (struct sockaddr *)&a, sizeof(a));
    struct timeval tv = { .tv_sec = 0, .tv_usec = 300 * 1000 };
    setsockopt(fd, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof(tv));
    char buf[8];
    long t0 = now_ms();
    ssize_t n = recv(fd, buf, sizeof(buf), 0);
    long dt = now_ms() - t0;
    if (n < 0 && (errno == EAGAIN || errno == EWOULDBLOCK))
        printf("受信がタイムアウト（約%ldミリ秒で諦めた）\n", (dt + 50) / 100 * 100);
    else
        printf("想定外: n=%zd\n", n);
    close(fd);
    waitpid(pid, NULL, 0);
}

/* 3. SO_REUSEADDR：サーバーを再起動したときに、同じポートでbindできるか */
static void demo_reuse(int reuse)
{
    struct sockaddr_in a;
    int srv = make_listener(0, reuse, &a);               /* 1回目の起動 */
    socklen_t al = sizeof(a);
    getsockname(srv, (struct sockaddr *)&a, &al);
    unsigned short port = ntohs(a.sin_port);
    pid_t pid = fork();
    if (pid == 0) {
        int c = socket(AF_INET, SOCK_STREAM, 0);
        connect(c, (struct sockaddr *)&a, sizeof(a));
        usleep(300 * 1000);
        close(c);
        _exit(0);
    }
    int conn = accept(srv, NULL, NULL);
    close(conn);                                         /* サーバー側から先に閉じる（→ TIME_WAIT） */
    close(srv);                                          /* サーバーを止める */
    waitpid(pid, NULL, 0);

    struct sockaddr_in b;
    int s2 = make_listener(port, reuse, &b);             /* 同じポートで再起動 */
    printf("SO_REUSEADDR%s で再起動（再bind）: %s\n", reuse ? "あり" : "なし",
           s2 < 0 ? strerror(-s2) : "成功");
    if (s2 >= 0) close(s2);
}

int main(int argc, char *argv[])
{
    if (argc > 1 && strcmp(argv[1], "sigpipe") == 0) {
        /* MSG_NOSIGNALを使わずに、閉じた相手へ2回書くと、SIGPIPEで終了する */
        struct sockaddr_in a;
        int srv = make_listener(0, 1, &a);
        socklen_t al = sizeof(a);
        getsockname(srv, (struct sockaddr *)&a, &al);
        if (fork() == 0) { int c = accept(srv, NULL, NULL); close(c); _exit(0); }
        int fd = socket(AF_INET, SOCK_STREAM, 0);
        connect(fd, (struct sockaddr *)&a, sizeof(a));
        usleep(200 * 1000);
        if (write(fd, "a", 1) < 0) perror("write1");
        usleep(200 * 1000);
        printf("2回目の write を実行する\n");
        fflush(stdout);
        if (write(fd, "b", 1) < 0) perror("write2");
        printf("ここには来ない（SIGPIPEで終了する）\n");
        return 0;
    }
    demo_epipe();
    demo_timeout();
    demo_reuse(0);
    demo_reuse(1);
    return 0;
}
```

```bash
gcc -std=gnu11 -Wall -Wextra -Werror -o robust_demo robust_demo.c
./robust_demo
```

**実行結果**

```
1回目の送信: 1
2回目の送信: -1（Broken pipe）
受信がタイムアウト（約300ミリ秒で諦めた）
SO_REUSEADDRなし で再起動（再bind）: Address already in use
SO_REUSEADDRあり で再起動（再bind）: 成功
```

## 1. `SIGPIPE`と`EPIPE`

**相手がすでに閉じた接続へ、`write`／`send`するとOSは`SIGPIPE`シグナルを送ります**。**既定の動作はプロセスの終了**です。**サーバーが、クライアントの切断1つで落ちてしまいます**。

- **対策1**：**`send`に`MSG_NOSIGNAL`を付ける**。**シグナルの代わりに、`-1`を返し、`errno`が`EPIPE`**になる（上の結果の「Broken pipe」）。
- **対策2**：**`signal(SIGPIPE, SIG_IGN)`で、シグナルを無視**する（プログラム全体で）。

**対策をしない場合**（`write`を使い、2回目で閉じた相手に書く）：

```
2回目の write を実行する
終了コード: 141
```

- **終了コード141（＝128 ＋ シグナル番号13（SIGPIPE））で、プロセスが強制終了**した。**「ここには来ない」の行が表示されていない**。

**初回の送信が成功する理由**：**1回目の送信で、相手のOSが「もう閉じた」と、`RST`を返し**、**2回目以降がエラーになる**ため（**1回目は、まだ相手の状態を知らない**）。**送信の成功は、「相手が受け取った」を意味しない**。

## 2. タイムアウト

**`read`や`recv`は、データが来るまで永久に待ちます**。**返事をしない相手（落ちた、悪意がある）に、サーバーのスレッドや接続を占有され続けない**よう、**タイムアウトを設定**します。

```c
struct timeval tv = { .tv_sec = 0, .tv_usec = 300 * 1000 };
setsockopt(fd, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof(tv));
```

- **タイムアウトすると、`recv`が`-1`を返し、`errno`が`EAGAIN`（または`EWOULDBLOCK`）**（上の結果：約300ミリ秒で諦めた）。
- **送信側は`SO_SNDTIMEO`**。**`poll`の`timeout`引数でも、待ち時間を制限できる**。
- **「接続しただけで何も送ってこないクライアント」を一定時間で切断する**のは、**サービス拒否（DoS）対策の基本**。

## 3. `SO_REUSEADDR`

**サーバーを再起動したとき、同じポートをすぐ使えない**ことがあります。**サーバー側から先に接続を閉じるとそのポートに、`TIME_WAIT`という状態の接続がしばらく残る**ためです。

- **設定なしでは、再起動時の`bind`が、`Address already in use`で失敗**した（上の結果）。
- **`SO_REUSEADDR`を、`bind`の前に設定すると成功**した。
- **サーバーでは、ほぼ必ず設定する**。

## 4. エラーの種類

| `errno` | 意味 | 対処 |
| --- | --- | --- |
| `ECONNREFUSED` | **接続先で、待ち受けていない** | サーバーが起動しているか、ポートが正しいか |
| `ECONNRESET` | **相手が接続を強制的に切った**（RST） | 接続を閉じ、必要なら再接続 |
| `EPIPE` | **閉じた接続へ書いた** | 接続を閉じる（`MSG_NOSIGNAL`） |
| `ETIMEDOUT` | **応答がなく、タイムアウトした** | 再接続、または諦める |
| `EINTR` | **シグナルで中断された** | **やり直す** |
| `EAGAIN`／`EWOULDBLOCK` | **今は読み書きできない**（非ブロッキング、またはタイムアウト） | 後で再試行（`poll`で待つ） |
| `EADDRINUSE` | **そのアドレス・ポートは使用中** | `SO_REUSEADDR`、ポートの変更 |

- **`perror`や`strerror(errno)`でメッセージにする**。**`errno`は、失敗した直後にすぐ読む**（次の関数呼び出しで上書きされる）。

## 5. セキュリティのチェックリスト

- [ ] **学習用・テスト用は、`127.0.0.1`だけで待ち受ける**（`INADDR_LOOPBACK`）。
- [ ] **受け取るデータの大きさに上限を設ける**（バッファ、メッセージの長さ、ヘッダの数・長さ）。
- [ ] **バッファの大きさを必ず確認する**（`read(fd, buf, sizeof(buf) - 1)`、`snprintf`）。
- [ ] **受け取った文字列はそのまま信用しない**（検証、エスケープ、パスの正規化）。
- [ ] **タイムアウトを設定する**（遅いクライアントによる、接続の占有を防ぐ）。
- [ ] **同時接続数に上限を設ける**。
- [ ] **1024番未満のポートが必要でも、特権（root）のまま動かさない**。**ポートを開いた後、権限を落とす**（`setuid`など）。
- [ ] **パスワードなどを平文で流さない**。**暗号化（TLS）を使う**（OpenSSLなど）。
- [ ] **戻り値を必ず確認する**。

## 6. 調べるときの道具

| コマンド | 用途 |
| --- | --- |
| `ss -tlnp` | **待ち受け中のポート**とプロセスを表示 |
| `nc`（netcat） | **手動で、TCP/UDPの送受信** |
| `curl -i` | **HTTPのヘッダと本文を確認** |
| `strace -e trace=network ./a.out` | **プログラムが呼ぶ、ネットワーク関連のシステムコール**を確認 |
| **Wireshark／`tcpdump`** | **実際に流れるパケット**を見る（[通信を見る](../../../security/network.html)） |

## まとめ

| ページ | 学んだこと |
| --- | --- |
| [1. ソケットの基本](./basics.html) | `socket`・`bind`・`listen`・`accept`・`connect`、バイトオーダー |
| [2. 名前解決](./resolve.html) | `getaddrinfo`、IPv4・IPv6 |
| [3. UDP](./udp.html) | `sendto`・`recvfrom`、区切りが保たれる |
| [4. 複数のクライアント](./multi.html) | `poll`による多重化 |
| [5. メッセージの区切り](./framing.html) | ストリーム、`send_all`・`recv_all`、長さ付き形式 |
| [6. HTTPサーバー](./http.html) | テキストのプロトコル、`curl`での確認 |
| **7. 堅牢にするために** | `SIGPIPE`、タイムアウト、`SO_REUSEADDR`、エラー、チェックリスト |

**関連**：[POSIXのシステムプログラミング](../advanced/posix-io.html)、[マルチスレッド](../advanced/concurrency-pthread.html)、[性能の考え方](../advanced/performance.html)

[← C言語：ネットワークプログラミングに戻る](./)

{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
