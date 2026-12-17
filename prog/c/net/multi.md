---
layout: default
title: 4. 複数のクライアントを扱う（poll）
parent: C言語：ネットワークプログラミング
grand_parent: C言語
nav_order: 4
date: 2026-12-17
---

{% raw %}
# 4. 複数のクライアントを扱う（poll）

前のページのサーバーは、**1つの接続を処理し終えるまで、次の接続を受け付けられません**。実用のサーバーは、**複数のクライアントを同時に扱う**必要があります。

## 3つの方法

| 方法 | 仕組み | 特徴 |
| --- | --- | --- |
| **`fork`**（接続ごとにプロセス） | 接続が来るたびに、**子プロセスを作って処理** | **単純で隔離が強い**。プロセスの生成が重く、大量の接続には向かない |
| **スレッド**（接続ごとにスレッド） | 接続ごとに**スレッドを作る** | `fork`より軽い。**共有データの排他制御が必要**（[マルチスレッド](../advanced/concurrency-pthread.html)） |
| **I/O多重化**（`poll`・`select`・`epoll`） | **1つのスレッドで、複数の接続を順に処理** | **大量の接続を少ないメモリで扱える**。**処理が長いと全体が止まる** |

このページでは、**I/O多重化の`poll`**を実際に動かします。

## `poll`の考え方

**複数のファイルディスクリプタ（待ち受けソケットと、各クライアントのソケット）をまとめて見張り**、**どれかが読める（データが来た・新しい接続が来た）ようになったら、起こしてもらう**仕組みです。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 680 278" style="width:100%;max-width:680px;height:auto" role="img" aria-label="pollによる複数クライアントの処理">
<rect x="20" y="24" width="150" height="48" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="95" y="44" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">待ち受け</text><text x="95" y="62" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">fds[0]</text><polyline points="170,48 250,128" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="250,128 243.4,125.7 247.7,121.4" fill="currentColor" stroke="none"/><rect x="20" y="86" width="150" height="48" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="95" y="106" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">クライアントA</text><text x="95" y="124" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">fds[1]</text><polyline points="170,110 250,128" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="250,128 243.2,129.6 244.5,123.6" fill="currentColor" stroke="none"/><rect x="20" y="148" width="150" height="48" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="95" y="168" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">クライアントB</text><text x="95" y="186" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">fds[2]</text><polyline points="170,172 250,128" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="250,128 245.9,133.7 243.0,128.4" fill="currentColor" stroke="none"/><rect x="20" y="210" width="150" height="48" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="95" y="230" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">クライアントC</text><text x="95" y="248" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">fds[3]</text><polyline points="170,234 250,128" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="250,128 248.6,134.9 243.8,131.2" fill="currentColor" stroke="none"/><rect x="250" y="92" width="140" height="72" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.12"/><text x="320" y="122" text-anchor="middle" font-size="16" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">poll()</text><text x="320" y="144" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">どれかが読めるまで待つ</text><polyline points="390,128 420,128" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><rect x="450" y="40" width="200" height="56" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="550" y="62" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">待ち受けが読める</text><text x="550" y="82" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">→ accept() で新規接続</text><rect x="450" y="160" width="200" height="56" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="550" y="182" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">クライアントが読める</text><text x="550" y="202" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">→ read() → 処理 → write()</text><polyline points="420,128 420,68 450,68" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="450,68 442.8,71.5 442.8,64.5" fill="currentColor" stroke="none"/><polyline points="420,128 420,188 450,188" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="450,188 442.8,191.5 442.8,184.5" fill="currentColor" stroke="none"/><text x="380" y="246" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">1つのプロセス（1スレッド）で、複数の接続を扱える</text><text x="380" y="266" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">処理が終わったら、また poll() に戻る（ループ）</text>
</svg>
</figure>

```c
int poll(struct pollfd *fds, nfds_t nfds, int timeout);

struct pollfd { int fd; short events; short revents; };
```

- `events`：**見張りたい出来事**（`POLLIN`＝読める）。
- `revents`：**実際に起きた出来事**（`poll`が書き込む）。
- `timeout`：待つ時間（ミリ秒）。**`-1`なら、永久に待つ**。

## 複数クライアントのサーバー

**受け取った1行を、`echo:`を付けて返す**サーバーです。**3件のクライアントを処理したら、終了**します（動作確認しやすいように）。

```c
#include <arpa/inet.h>
#include <netinet/in.h>
#include <poll.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

#define PORT 18082
#define MAX_CLIENTS 16

int main(int argc, char *argv[])
{
    int serve_total = argc > 1 ? atoi(argv[1]) : 3;   /* 何件のクライアントを処理したら終わるか */

    int srv = socket(AF_INET, SOCK_STREAM, 0);
    int on = 1;
    setsockopt(srv, SOL_SOCKET, SO_REUSEADDR, &on, sizeof(on));
    struct sockaddr_in addr;
    memset(&addr, 0, sizeof(addr));
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    addr.sin_port = htons(PORT);
    if (bind(srv, (struct sockaddr *)&addr, sizeof(addr)) < 0) { perror("bind"); return 1; }
    listen(srv, 8);
    printf("待ち受け開始: 127.0.0.1:%d（%d件で終了）\n", PORT, serve_total);
    fflush(stdout);

    struct pollfd fds[MAX_CLIENTS + 1];
    int nfds = 1;
    fds[0].fd = srv;                                  /* fds[0]は、待ち受け用 */
    fds[0].events = POLLIN;
    int closed = 0;

    while (closed < serve_total) {
        if (poll(fds, (nfds_t)nfds, -1) < 0) { perror("poll"); return 1; }

        if (fds[0].revents & POLLIN) {                /* 新しい接続 */
            int c = accept(srv, NULL, NULL);
            if (c >= 0) {
                if (nfds <= MAX_CLIENTS) {
                    fds[nfds].fd = c;
                    fds[nfds].events = POLLIN;
                    nfds++;
                } else {
                    close(c);                         /* 上限なら断る */
                }
            }
        }

        for (int i = 1; i < nfds; i++) {              /* 既存のクライアントのデータ */
            if (!(fds[i].revents & (POLLIN | POLLHUP))) continue;
            char buf[128];
            ssize_t n = read(fds[i].fd, buf, sizeof(buf) - 1);
            if (n <= 0) {                             /* 切断 */
                close(fds[i].fd);
                fds[i] = fds[nfds - 1];               /* 最後の要素を詰める */
                nfds--;
                closed++;
                printf("切断（接続中: %d件）\n", nfds - 1);
                i--;
                continue;
            }
            buf[n] = '\0';
            buf[strcspn(buf, "\r\n")] = '\0';
            printf("メッセージ「%s」（接続中: %d件）\n", buf, nfds - 1);
            char reply[160];
            int m = snprintf(reply, sizeof(reply), "echo:%s\n", buf);
            if (write(fds[i].fd, reply, (size_t)m) < 0) perror("write");
        }
    }
    close(srv);
    return 0;
}
```

- **`fds[0]`は、待ち受けソケット**。**読めるときは、`accept`で、新しい接続を受け付ける**。
- **残りの`fds[1]…`は、各クライアント**。**読めたら`read`し、`0`以下なら、切断として、配列から外す**。
- **`POLLHUP`**（相手が切断した）も、見ている。
- **配列の要素を消すときは、最後の要素をその位置に移して詰める**（`fds[i] = fds[nfds - 1]`）。**詰めた要素も、検査するため、`i--`する**。

## テスト用のクライアント

**接続したまま、指定した時間だけ待ってから、1行送る**クライアントです。**3つを同時に動かし**、**3つの接続が、同時に開いている状態**をつくります。

```c
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

/* 使い方: line_client ポート 待ち時間(ms) メッセージ */
int main(int argc, char *argv[])
{
    if (argc < 4) { fprintf(stderr, "使い方: %s ポート 待ち時間ms メッセージ\n", argv[0]); return 2; }
    int fd = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in addr;
    memset(&addr, 0, sizeof(addr));
    addr.sin_family = AF_INET;
    addr.sin_port = htons((unsigned short)atoi(argv[1]));
    inet_pton(AF_INET, "127.0.0.1", &addr.sin_addr);
    if (connect(fd, (struct sockaddr *)&addr, sizeof(addr)) < 0) { perror("connect"); return 1; }

    usleep((useconds_t)atoi(argv[2]) * 1000);         /* 接続したまま、しばらく待つ */
    char line[128];
    int m = snprintf(line, sizeof(line), "%s\n", argv[3]);
    if (write(fd, line, (size_t)m) < 0) { perror("write"); return 1; }

    char buf[160];
    ssize_t n = read(fd, buf, sizeof(buf) - 1);
    if (n > 0) { buf[n] = '\0'; buf[strcspn(buf, "\n")] = '\0'; printf("[%s] 返事: %s\n", argv[3], buf); }
    close(fd);
    return 0;
}
```

## 実行する

```bash
gcc -std=gnu11 -Wall -Wextra -Werror -o poll_server poll_server.c
gcc -std=gnu11 -Wall -Wextra -Werror -o line_client line_client.c

./poll_server 3 &                       # サーバーを起動（3件で終了）
./line_client 18082 300 A1 &            # 300ms後にA1を送る
./line_client 18082 600 B2 &            # 600ms後にB2を送る
./line_client 18082 900 C3 &            # 900ms後にC3を送る
wait
```

**クライアント側の出力**

```
[A1] 返事: echo:A1
[B2] 返事: echo:B2
[C3] 返事: echo:C3
```

**サーバー側のログ**

```
待ち受け開始: 127.0.0.1:18082（3件で終了）
メッセージ「A1」（接続中: 3件）
切断（接続中: 2件）
メッセージ「B2」（接続中: 2件）
切断（接続中: 1件）
メッセージ「C3」（接続中: 1件）
切断（接続中: 0件）
```

- **A1を処理した時点で、「接続中: 3件」**＝**3つのクライアントが同時に接続している**。**1つのプロセスで、同時に処理できている**。
- 各クライアントが切断するたびに接続数が減っていく（2件 → 1件 → 0件）。

## 注意点

- **`poll`のループの中で時間のかかる処理（重い計算、ブロックする呼び出し）をすると、全クライアントが待たされる**。
- **`write`も、相手の受信が詰まると、ブロックすることがある**。大量のデータを送るサーバーでは、**ソケットを非ブロッキングにして、`POLLOUT`（書ける）も見張る**。
- **接続数が数千以上になる場合はLinuxでは`epoll`**が、効率的（`poll`は、毎回、全要素を調べるため）。
- **同時接続数に上限を設け**、**上限を超えたら、断る**（このコードでは、16件）。

## 次に読む

[5. メッセージの区切りと部分的な送受信](./framing.html)

{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
