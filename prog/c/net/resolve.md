---
layout: default
title: 2. 名前解決とIPv6（getaddrinfo）
parent: C言語：ネットワークプログラミング
grand_parent: C言語
nav_order: 2
date: 2026-12-17
---

{% raw %}
# 2. 名前解決とIPv6（getaddrinfo）

前のページでは、`127.0.0.1`という**数字のアドレスを直接書きました**。実際には、`example.com`のような**ホスト名**をIPアドレスに変換する必要があります。これが**名前解決**です。

## `getaddrinfo`を使う

- 古い`gethostbyname`は、**IPv6に対応しておらず**、スレッドセーフでもないため、**新しいコードでは、使いません**。
- **`getaddrinfo`**は、**ホスト名とサービス名（またはポート番号）から、接続に使えるアドレスの一覧**を返します。**IPv4とIPv6の両方に対応**します。

```c
int getaddrinfo(const char *node, const char *service,
                const struct addrinfo *hints, struct addrinfo **res);
```

| 引数・フィールド | 意味 |
| --- | --- |
| `node` | ホスト名またはIPアドレス（文字列） |
| `service` | サービス名（`"http"`）またはポート番号（`"80"`） |
| `hints.ai_family` | `AF_INET`（IPv4）、`AF_INET6`（IPv6）、**`AF_UNSPEC`（どちらでもよい）** |
| `hints.ai_socktype` | `SOCK_STREAM`（TCP）、`SOCK_DGRAM`（UDP） |
| `res` | 結果の**連結リスト**。**使い終わったら`freeaddrinfo`で解放** |

## 結果を表示する

```c
#include <netdb.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/types.h>

static const char *family_name(int f)
{
    return f == AF_INET ? "AF_INET" : f == AF_INET6 ? "AF_INET6" : "その他";
}

int main(int argc, char *argv[])
{
    if (argc < 3) { fprintf(stderr, "使い方: %s ホスト名 サービス名\n", argv[0]); return 2; }

    struct addrinfo hints;
    memset(&hints, 0, sizeof(hints));
    hints.ai_family = AF_UNSPEC;         /* IPv4でもIPv6でもよい */
    hints.ai_socktype = SOCK_STREAM;     /* TCP */

    struct addrinfo *res;
    int rc = getaddrinfo(argv[1], argv[2], &hints, &res);
    if (rc != 0) {
        fprintf(stderr, "getaddrinfo失敗: %s\n", gai_strerror(rc));
        return 1;
    }

    for (struct addrinfo *p = res; p != NULL; p = p->ai_next) {
        char host[64], serv[16];
        getnameinfo(p->ai_addr, p->ai_addrlen, host, sizeof(host), serv, sizeof(serv),
                    NI_NUMERICHOST | NI_NUMERICSERV);
        printf("%-8s %s ポート%s\n", family_name(p->ai_family), host, serv);
    }
    freeaddrinfo(res);
    return 0;
}
```

```bash
gcc -std=gnu11 -Wall -Wextra -Werror -o resolve resolve.c
```

**実行結果**

```
$ ./resolve 127.0.0.1 80
AF_INET  127.0.0.1 ポート80
$ ./resolve localhost http
AF_INET  127.0.0.1 ポート80
$ ./resolve ::1 8080
AF_INET6 ::1 ポート8080
$ ./resolve no-such-host.invalid 80
getaddrinfo失敗: Name or service not known
```

- **サービス名`http`は、ポート80に変換された**。
- **数字のアドレスはそのまま解釈される**（IPv6の`::1`も）。
- **解決できなかった場合は、`getaddrinfo`がエラーコードを返す**ので、**`gai_strerror`でメッセージにする**（メッセージの文面は環境・ライブラリで異なる）。
- **`localhost`が、IPv6（`::1`）も含むかどうかは、環境の設定（`/etc/hosts`など）による**。この検証環境では、IPv4（127.0.0.1）だけが返った。

## 結果を順に試して、接続する

`getaddrinfo`は、**複数の候補（IPv6とIPv4など）を返す**ことがあります。**成功するまで順に`connect`を試す**のが、定番の書き方です。

```c
#include <errno.h>
#include <netdb.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/types.h>
#include <unistd.h>

/* 名前解決の結果を、成功するまで順に試す（IPv4・IPv6の両対応） */
static int connect_to(const char *host, const char *port)
{
    struct addrinfo hints, *res;
    memset(&hints, 0, sizeof(hints));
    hints.ai_family = AF_UNSPEC;
    hints.ai_socktype = SOCK_STREAM;

    int rc = getaddrinfo(host, port, &hints, &res);
    if (rc != 0) { fprintf(stderr, "getaddrinfo: %s\n", gai_strerror(rc)); return -1; }

    int fd = -1;
    for (struct addrinfo *p = res; p != NULL; p = p->ai_next) {
        char ip[64];
        getnameinfo(p->ai_addr, p->ai_addrlen, ip, sizeof(ip), NULL, 0, NI_NUMERICHOST);

        fd = socket(p->ai_family, p->ai_socktype, p->ai_protocol);
        if (fd < 0) { printf("試行 %s: socket失敗 (%s)\n", ip, strerror(errno)); continue; }
        if (connect(fd, p->ai_addr, p->ai_addrlen) == 0) { printf("接続成功: %s\n", ip); break; }
        printf("試行 %s: connect失敗\n", ip);
        close(fd);
        fd = -1;
    }
    freeaddrinfo(res);
    return fd;
}

int main(int argc, char *argv[])
{
    setvbuf(stdout, NULL, _IOLBF, 0);
    if (argc < 3) { fprintf(stderr, "使い方: %s ホスト名 ポート\n", argv[0]); return 2; }
    int fd = connect_to(argv[1], argv[2]);
    if (fd < 0) { fprintf(stderr, "どこにも接続できなかった\n"); return 1; }
    const char *msg = "ping";
    if (write(fd, msg, strlen(msg)) < 0) { perror("write"); return 1; }
    char buf[16];
    ssize_t n = read(fd, buf, sizeof(buf) - 1);
    if (n < 0) { perror("read"); return 1; }
    buf[n] = '\0';
    printf("返事: %s\n", buf);
    close(fd);
    return 0;
}
```

**実行結果**（前ページの`tcp_server`を別のターミナルで起動しておく）

```
$ ./connect_any localhost 18080
接続成功: 127.0.0.1
返事: ping
$ ./connect_any 127.0.0.1 1
試行 127.0.0.1: connect失敗
どこにも接続できなかった
```

- **どのアドレスで成功したかを表示**している。
- **待ち受けていないポートには、`connect`が失敗する**（`Connection refused`）。**全候補が失敗したら、エラーとして終了**する。

## IPv6について

- **`AF_UNSPEC`で書いておけば、IPv4・IPv6のどちらの環境でも、同じコードで動く**。
- サーバー側で、**IPv6にも対応する**には、`getaddrinfo`に**`AI_PASSIVE`フラグ**を指定して、**待ち受けアドレスを自動で作らせる**。
- **この検証環境では、IPv6が無効**だったため、**IPv6での実際の接続・待ち受けは、動作確認していません**（アドレスの解析・表示は確認済み）。

## 注意：名前解決は時間がかかることがある

- `getaddrinfo`は、**DNSへの問い合わせで、数秒ブロックする**ことがある。**サーバーのメインのループで呼ぶと全体が止まる**。
- **名前解決の結果はキャッシュする**、**別スレッドで行う**、などの工夫が実用では必要になる。

## 次に読む

[3. UDP（データグラム通信）](./udp.html)

{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
