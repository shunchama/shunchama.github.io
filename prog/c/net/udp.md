---
layout: default
title: 3. UDP（データグラム通信）
parent: C言語：ネットワークプログラミング
grand_parent: C言語
nav_order: 3
date: 2026-12-17
---

{% raw %}
# 3. UDP（データグラム通信）

**UDP**は、**接続を作らず、1通ずつ（データグラム）送る**通信です。TCPより**軽く、速い**反面、**届く保証がありません**。

## TCPとUDPの違い

| | TCP | UDP |
| --- | --- | --- |
| ソケットの種類 | `SOCK_STREAM` | **`SOCK_DGRAM`** |
| 接続 | **必要**（`connect`・`accept`） | **不要** |
| 届く保証 | あり（再送） | **なし**（消えることがある） |
| 順序 | 保証される | **入れ替わることがある** |
| データの単位 | **バイトの流れ**（区切りなし） | **1通ずつ**（**区切りがある**） |
| 主な用途 | Web、メール、ファイル転送 | **DNS、動画・音声の配信、オンラインゲーム** |

## UDPのエコーサーバーとクライアント

**サーバー**：`socket(AF_INET, SOCK_DGRAM, 0)` → `bind` → **`recvfrom`**（誰から来たかも分かる）→ **`sendto`**（その相手へ返す）。

```c
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

#define PORT 18081

int main(void)
{
    int fd = socket(AF_INET, SOCK_DGRAM, 0);          /* SOCK_DGRAM = UDP */
    if (fd < 0) { perror("socket"); return 1; }

    struct sockaddr_in addr;
    memset(&addr, 0, sizeof(addr));
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    addr.sin_port = htons(PORT);
    if (bind(fd, (struct sockaddr *)&addr, sizeof(addr)) < 0) { perror("bind"); return 1; }
    printf("UDPで待ち受け開始: 127.0.0.1:%d\n", PORT);
    fflush(stdout);

    for (int i = 0; i < 2; i++) {                     /* 2通だけ受けて終わる */
        char buf[64];
        struct sockaddr_in from;
        socklen_t flen = sizeof(from);
        ssize_t n = recvfrom(fd, buf, sizeof(buf) - 1, 0, (struct sockaddr *)&from, &flen);
        if (n < 0) { perror("recvfrom"); return 1; }
        buf[n] = '\0';
        printf("データグラム受信: %zd バイト「%s」\n", n, buf);

        char reply[80];
        int m = snprintf(reply, sizeof(reply), "ACK:%s", buf);
        sendto(fd, reply, (size_t)m, 0, (struct sockaddr *)&from, flen);   /* 送信元へ返す */
    }
    close(fd);
    return 0;
}
```

**クライアント**：`socket` → **`sendto`**（`connect`なしで宛先を指定して送る）→ `recvfrom`。

```c
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/time.h>
#include <unistd.h>

#define PORT 18081

int main(void)
{
    int fd = socket(AF_INET, SOCK_DGRAM, 0);
    if (fd < 0) { perror("socket"); return 1; }

    struct timeval tv = { .tv_sec = 1, .tv_usec = 0 };            /* 返事を待つのは1秒まで */
    setsockopt(fd, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof(tv));

    struct sockaddr_in to;
    memset(&to, 0, sizeof(to));
    to.sin_family = AF_INET;
    to.sin_port = htons(PORT);
    inet_pton(AF_INET, "127.0.0.1", &to.sin_addr);

    const char *msgs[] = { "abc", "defgh" };
    for (int i = 0; i < 2; i++) {
        sendto(fd, msgs[i], strlen(msgs[i]), 0, (struct sockaddr *)&to, sizeof(to));
        char buf[80];
        ssize_t n = recvfrom(fd, buf, sizeof(buf) - 1, 0, NULL, NULL);
        if (n < 0) { printf("返事なし（タイムアウト）\n"); continue; }
        buf[n] = '\0';
        printf("返事: %s\n", buf);
    }
    close(fd);
    return 0;
}
```

```bash
gcc -std=gnu11 -Wall -Wextra -Werror -o udp_server udp_server.c
gcc -std=gnu11 -Wall -Wextra -Werror -o udp_client udp_client.c
./udp_server        # ターミナル1
./udp_client        # ターミナル2
```

**サーバー側の出力**

```
UDPで待ち受け開始: 127.0.0.1:18081
データグラム受信: 3 バイト「abc」
データグラム受信: 5 バイト「defgh」
```

**クライアント側の出力**

```
返事: ACK:abc
返事: ACK:defgh
```

- **`abc`（3バイト）と`defgh`（5バイト）が別々のデータグラムとして、受信**された。**TCPのようにくっつかない**（区切りが保たれる）。

## サーバーがいないとき

**サーバーを起動せずに**、クライアントを実行した結果：

```
返事なし（タイムアウト）
返事なし（タイムアウト）
```

- **UDPは相手がいなくても、`sendto`は成功する**。**返事が来ないので、`SO_RCVTIMEO`で、待つ時間を決めておく**必要がある（クライアントに設定した、1秒のタイムアウト）。
- TCPなら、`connect`の時点で、`Connection refused`になる。

## UDPを使うときの注意

- **データグラムは、消える・重複する・入れ替わる**ことがある。**必要なら、アプリケーション側で、番号付け・再送・確認応答を実装**する。
- **1通のサイズに上限がある**（**IPv4では、理論上、約64KB**。実用では、**ネットワークの途中で分割されないよう、1,400バイト程度以下**にするのが、一般的）。
- **受信バッファより大きなデータグラムを`recvfrom`すると、超えた分は捨てられる**。
- **送信元アドレスは偽装しやすい**ため、**UDPのサーバーは、認証・応答の大きさに注意**する（**増幅攻撃に悪用される**ことがある）。

## 次に読む

[4. 複数のクライアントを扱う（poll）](./multi.html)

{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
