---
layout: default
title: 1. ソケットの基本（TCPのサーバーとクライアント）
parent: C言語：ネットワークプログラミング
grand_parent: C言語
nav_order: 1
date: 2026-12-17
---

{% raw %}
# 1. ソケットの基本（TCPのサーバーとクライアント）

> このセクションのコードはすべて、`gcc -std=gnu11 -Wall -Wextra -Werror`で、警告なしにコンパイルし、**同じPCの中（ループバック `127.0.0.1`）で、実際に実行して結果を確認**したものです（Linux、gcc 13）。**自分のPCの中だけで試してください**。他人のコンピュータへの接続・スキャンは許可がない限り行いません（[法律とルール](../../../security/legal.html)）。

## ソケットとは

**ソケット**は、**ネットワーク通信の出入り口**です。OSが提供する**ソケットAPI**を使うと、**TCPやIPの細かい仕組みを意識せず**、ファイルのように`read`・`write`で通信できます。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 720 276" style="width:100%;max-width:720px;height:auto" role="img" aria-label="TCP/IPの層とソケットAPIの位置">
<rect x="150" y="20" width="430" height="52" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.0"/><text x="365" y="42" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリケーション層</text><text x="365" y="61" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">HTTP・SSH・自作プロトコル（あなたのCのプログラム）</text><rect x="150" y="82" width="430" height="52" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.08"/><text x="365" y="104" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">トランスポート層</text><text x="365" y="123" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">TCP（信頼性あり・ストリーム）／UDP（軽い・データグラム）</text><rect x="150" y="144" width="430" height="52" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.12"/><text x="365" y="166" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">インターネット層</text><text x="365" y="185" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">IP（アドレス指定・経路選択）</text><rect x="150" y="206" width="430" height="52" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.16"/><text x="365" y="228" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">リンク層</text><text x="365" y="247" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">Ethernet・Wi-Fi（隣の機器へ届ける）</text><line x1="140" y1="82" x2="590" y2="82" stroke="#e5484d" stroke-width="2" stroke-dasharray="6 4"/><text x="20" y="70" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ソケットAPI</text><text x="20" y="88" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">socket()・connect()・</text><text x="20" y="102" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">read()・write() など</text><text x="612" y="52" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ここから上を</text><text x="612" y="68" text-anchor="start" font-size="11" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">自分で書く</text><text x="612" y="118" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">ここから下は</text><text x="612" y="134" text-anchor="start" font-size="11" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">OSが担当</text>
</svg>
</figure>

## TCPの特徴

| 特徴 | 内容 |
| --- | --- |
| **接続型** | **通信の前に接続を確立**する（3ウェイハンドシェイク） |
| **信頼性** | 届かなかったデータは、**自動で再送**される |
| **順序保証** | **送った順に**届く |
| **ストリーム** | **バイトの流れ**として扱う。**メッセージの区切りは、存在しない**（[メッセージの区切り](./framing.html)） |

## 呼び出しの流れ

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 540 380" style="width:100%;max-width:540px;height:auto" role="img" aria-label="TCPのサーバーとクライアントの処理の流れ">
<text x="110" y="18" text-anchor="middle" font-size="15" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">サーバー</text><rect x="30" y="34" width="160" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="110" y="54" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">socket()</text><text x="110" y="68" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">ソケットを作る</text><rect x="30" y="90" width="160" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="110" y="110" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">bind()</text><text x="110" y="124" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">アドレスとポートを割り当てる</text><polyline points="110,74 110,90" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="110,90 107.0,83.7 113.0,83.7" fill="currentColor" stroke="none"/><rect x="30" y="146" width="160" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="110" y="166" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">listen()</text><text x="110" y="180" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">接続の待ち受けを始める</text><polyline points="110,130 110,146" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="110,146 107.0,139.7 113.0,139.7" fill="currentColor" stroke="none"/><rect x="30" y="202" width="160" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="110" y="222" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">accept()</text><text x="110" y="236" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">接続が来るまで待つ</text><polyline points="110,186 110,202" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="110,202 107.0,195.7 113.0,195.7" fill="currentColor" stroke="none"/><rect x="30" y="258" width="160" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="110" y="278" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">read() / write()</text><text x="110" y="292" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">データをやり取りする</text><polyline points="110,242 110,258" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="110,258 107.0,251.7 113.0,251.7" fill="currentColor" stroke="none"/><rect x="30" y="314" width="160" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="110" y="334" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">close()</text><text x="110" y="348" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">閉じる</text><polyline points="110,298 110,314" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="110,314 107.0,307.7 113.0,307.7" fill="currentColor" stroke="none"/><text x="410" y="18" text-anchor="middle" font-size="15" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">クライアント</text><rect x="330" y="34" width="160" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="410" y="54" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">socket()</text><text x="410" y="68" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">ソケットを作る</text><rect x="330" y="90" width="160" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="410" y="110" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">connect()</text><text x="410" y="124" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">サーバーへ接続する</text><polyline points="410,74 410,90" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="410,90 407.0,83.7 413.0,83.7" fill="currentColor" stroke="none"/><rect x="330" y="146" width="160" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="410" y="166" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">write() / read()</text><text x="410" y="180" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">データをやり取りする</text><polyline points="410,130 410,146" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="410,146 407.0,139.7 413.0,139.7" fill="currentColor" stroke="none"/><rect x="330" y="202" width="160" height="40" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="410" y="222" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">close()</text><text x="410" y="236" text-anchor="middle" font-size="10" font-family="sans-serif" fill="currentColor" stroke="none">閉じる</text><polyline points="410,186 410,202" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="410,202 407.0,195.7 413.0,195.7" fill="currentColor" stroke="none"/><polyline points="330,110 190,222" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="190,222 193.5,214.8 197.8,220.2" fill="currentColor" stroke="none"/><text x="262" y="188" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">接続要求</text><text x="262" y="216" text-anchor="middle" font-size="1" font-family="sans-serif" fill="currentColor" stroke="none"></text><polyline points="330,160 190,272" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="190,272 193.5,264.8 197.8,270.2" fill="currentColor" stroke="none"/><polyline points="190,286 330,174" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="330,174 326.5,181.2 322.2,175.8" fill="currentColor" stroke="none"/><text x="262" y="278" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">データ</text>
</svg>
</figure>

- **サーバー**：`socket` → `bind`（アドレスとポートを割り当てる）→ `listen`（待ち受け開始）→ `accept`（接続を受け付ける）。
- **クライアント**：`socket` → `connect`（サーバーへ接続）。
- どちらも、**接続後は`read`と`write`**でデータをやり取りし、最後に`close`する。

## バイトオーダー（バイト順）

**数値をメモリにどう並べるか**は、CPUによって違います（**リトルエンディアン**：下位バイトが先、**ビッグエンディアン**：上位バイトが先）。**ネットワークでは、ビッグエンディアン（ネットワークバイトオーダー）**に決められています。

| 関数 | 意味 |
| --- | --- |
| `htons`／`htonl` | **ホスト順 → ネットワーク順**（16ビット／32ビット） |
| `ntohs`／`ntohl` | **ネットワーク順 → ホスト順** |

```c
#include <arpa/inet.h>
#include <stdint.h>
#include <stdio.h>

int main(void)
{
    uint16_t port = 18080;                 /* 0x46A0 */
    uint16_t net = htons(port);
    unsigned char *p = (unsigned char *)&net;

    printf("ホスト順   : 0x%04X\n", port);
    printf("ネットワーク順（メモリ上のバイト列）: %02X %02X\n", p[0], p[1]);
    printf("戻すと     : %u\n", ntohs(net));

    uint32_t ip = htonl(0x7F000001);       /* 127.0.0.1 */
    unsigned char *q = (unsigned char *)&ip;
    printf("127.0.0.1 のバイト列: %u.%u.%u.%u\n", q[0], q[1], q[2], q[3]);
    return 0;
}
```

**実行結果**（x86のPC＝リトルエンディアンの場合）

```
ホスト順   : 0x46A0
ネットワーク順（メモリ上のバイト列）: 46 A0
戻すと     : 18080
127.0.0.1 のバイト列: 127.0.0.1
```

- ポート18080は、`0x46A0`。**ネットワーク順では、`46 A0`の順（上位バイトが先）**でメモリに並ぶ。
- **ポート番号やIPアドレスを構造体に入れるときは、必ず`htons`・`htonl`を通す**。忘れると、**別のポート番号になる**（リトルエンディアンの環境で動かない原因の定番）。

## TCPサーバー（受け取った文字をそのまま返す）

```c
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

#define PORT 18080

int main(void)
{
    int srv = socket(AF_INET, SOCK_STREAM, 0);
    if (srv < 0) { perror("socket"); return 1; }

    int on = 1;
    setsockopt(srv, SOL_SOCKET, SO_REUSEADDR, &on, sizeof(on));

    struct sockaddr_in addr;
    memset(&addr, 0, sizeof(addr));
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);   /* 127.0.0.1 だけで待ち受ける */
    addr.sin_port = htons(PORT);                     /* ホスト順 → ネットワーク順 */

    if (bind(srv, (struct sockaddr *)&addr, sizeof(addr)) < 0) { perror("bind"); return 1; }
    if (listen(srv, 5) < 0) { perror("listen"); return 1; }
    printf("待ち受け開始: 127.0.0.1:%d\n", PORT);
    fflush(stdout);

    struct sockaddr_in peer;
    socklen_t plen = sizeof(peer);
    int conn = accept(srv, (struct sockaddr *)&peer, &plen);
    if (conn < 0) { perror("accept"); return 1; }

    char ip[INET_ADDRSTRLEN];
    inet_ntop(AF_INET, &peer.sin_addr, ip, sizeof(ip));
    printf("接続を受け付けた: %s\n", ip);

    char buf[256];
    ssize_t n;
    while ((n = read(conn, buf, sizeof(buf))) > 0) {
        printf("受信: %zd バイト\n", n);
        if (write(conn, buf, (size_t)n) != n) { perror("write"); break; }   /* そのまま返す */
    }
    printf("接続が閉じられた\n");

    close(conn);
    close(srv);
    return 0;
}
```

- `socket(AF_INET, SOCK_STREAM, 0)`：**IPv4のTCPソケット**を作る。
- `SO_REUSEADDR`：**サーバーを再起動したとき、同じポートをすぐに使えるようにする**（[堅牢にするために](./robust.html)）。
- `INADDR_LOOPBACK`（127.0.0.1）：**自分のPCの中だけから、接続できる**。**学習用のサーバーはまずこれで待ち受ける**。
- `INADDR_ANY`（0.0.0.0）で待ち受けると、**ネットワーク上の他の機器からも、接続できてしまう**（公開したくないテスト用サーバーでは、使わない）。
- `accept`は、**接続ごとに新しいソケット（`conn`）**を返す。**待ち受け用（`srv`）とは別**。
- `read`が**0を返したら、相手が接続を閉じた**合図。
- **戻り値は必ず確認する**（`socket`・`bind`・`listen`・`accept`・`write`）。

## TCPクライアント

```c
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

#define PORT 18080

int main(int argc, char *argv[])
{
    const char *msg = argc > 1 ? argv[1] : "hello";

    int fd = socket(AF_INET, SOCK_STREAM, 0);
    if (fd < 0) { perror("socket"); return 1; }

    struct sockaddr_in addr;
    memset(&addr, 0, sizeof(addr));
    addr.sin_family = AF_INET;
    addr.sin_port = htons(PORT);
    if (inet_pton(AF_INET, "127.0.0.1", &addr.sin_addr) != 1) {
        fprintf(stderr, "不正なアドレス\n");
        return 1;
    }

    if (connect(fd, (struct sockaddr *)&addr, sizeof(addr)) < 0) { perror("connect"); return 1; }

    size_t len = strlen(msg);
    if (write(fd, msg, len) != (ssize_t)len) { perror("write"); return 1; }

    char buf[256];
    ssize_t n = read(fd, buf, sizeof(buf) - 1);
    if (n < 0) { perror("read"); return 1; }
    buf[n] = '\0';
    printf("サーバーからの返事: %s\n", buf);

    close(fd);
    return 0;
}
```

- `inet_pton`：**文字列のIPアドレスをバイナリに変換**する（`inet_ntop`はその逆）。
- `connect`が成功すると**サーバー側の`accept`が返る**。

## 実行する

2つのターミナルで順に実行します。

```bash
gcc -std=gnu11 -Wall -Wextra -Werror -o tcp_server tcp_server.c
gcc -std=gnu11 -Wall -Wextra -Werror -o tcp_client tcp_client.c

# ターミナル1
./tcp_server

# ターミナル2
./tcp_client "hello server"
```

**サーバー側の出力**

```
待ち受け開始: 127.0.0.1:18080
接続を受け付けた: 127.0.0.1
受信: 12 バイト
接続が閉じられた
```

**クライアント側の出力**

```
サーバーからの返事: hello server
```

- **12バイト（`hello server`）を受け取り、そのまま返した**ことが分かる。

## つまずきやすい点

- **`bind`が`Address already in use`で失敗する**：直前に動かしたサーバーがまだ`TIME_WAIT`の状態。**`SO_REUSEADDR`を設定**する（[堅牢にするために](./robust.html)）。
- **`connect`が`Connection refused`で失敗する**：**そのポートで、待ち受けているサーバーがない**（サーバーを先に起動する）。
- **`read`が、1回で、送った全部を返すとは限らない**。また、**2回の`write`が、1回の`read`にまとまる**こともある（[メッセージの区切り](./framing.html)）。

## 次に読む

[2. 名前解決とIPv6（getaddrinfo）](./resolve.html)

{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
