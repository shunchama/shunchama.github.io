---
layout: default
title: 6. HTTPサーバーを手書きする
parent: C言語：ネットワークプログラミング
grand_parent: C言語
nav_order: 6
date: 2026-12-17
---

{% raw %}
# 6. HTTPサーバーを手書きする

**HTTPは、テキストのプロトコル**です。**ソケットで、文字列を読み書きするだけ**で、Webサーバーが作れます。**仕組みを理解するための学習用**です（実用には、nginxなどを使います）。

## HTTPの形式

**リクエスト**（クライアント → サーバー）：

```
GET /hello HTTP/1.0\r\n
Host: localhost\r\n
\r\n
```

**レスポンス**（サーバー → クライアント）：

```
HTTP/1.0 200 OK\r\n
Content-Type: text/plain; charset=utf-8\r\n
Content-Length: 16\r\n
Connection: close\r\n
\r\n
（本文）
```

- **改行は、`\r\n`（CRLF）**。**ヘッダの終わりは、空行（`\r\n\r\n`）**。
- **1行目（リクエスト行）**：**メソッド、パス、バージョン**。
- **`Content-Length`は、本文の「バイト数」**（文字数ではない）。日本語はUTF-8で、1文字3バイトが一般的。

## 実装

**`GET /`と`GET /hello`だけ**に応答し、**それ以外は404**、**GET以外は405**を返します。**ヘッダの終わり（空行）まで読み込んでから、処理**します。

```c
#include <arpa/inet.h>
#include <netinet/in.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>

#define PORT 18083

static void respond(int fd, int status, const char *reason, const char *ctype, const char *body,
                    const char *extra)
{
    char head[512];
    int m = snprintf(head, sizeof(head),
                     "HTTP/1.0 %d %s\r\n"
                     "Content-Type: %s\r\n"
                     "Content-Length: %zu\r\n"
                     "%s"
                     "Connection: close\r\n"
                     "\r\n",
                     status, reason, ctype, strlen(body), extra);
    if (m < 0 || (size_t)m >= sizeof(head)) return;
    if (write(fd, head, (size_t)m) < 0) return;
    if (write(fd, body, strlen(body)) < 0) return;
}

int main(int argc, char *argv[])
{
    int serve_total = argc > 1 ? atoi(argv[1]) : 3;      /* 何件処理したら終わるか */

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
    printf("HTTPサーバー開始: http://127.0.0.1:%d/\n", PORT);
    fflush(stdout);

    for (int served = 0; served < serve_total; served++) {
        int c = accept(srv, NULL, NULL);
        if (c < 0) { perror("accept"); continue; }

        char req[2048];
        size_t used = 0;
        while (used < sizeof(req) - 1) {                 /* ヘッダの終わり（空行）まで読む */
            ssize_t n = read(c, req + used, sizeof(req) - 1 - used);
            if (n <= 0) break;
            used += (size_t)n;
            req[used] = '\0';
            if (strstr(req, "\r\n\r\n") != NULL) break;
        }
        req[used] = '\0';

        char method[16], path[256], version[16];
        if (sscanf(req, "%15s %255s %15s", method, path, version) != 3) {
            respond(c, 400, "Bad Request", "text/plain; charset=utf-8", "不正なリクエスト\n", "");
            printf("(不正なリクエスト) → 400\n");
        } else if (strcmp(method, "GET") != 0) {
            respond(c, 405, "Method Not Allowed", "text/plain; charset=utf-8", "GETだけ対応しています\n",
                    "Allow: GET\r\n");
            printf("%s %s → 405\n", method, path);
        } else if (strcmp(path, "/") == 0) {
            respond(c, 200, "OK", "text/html; charset=utf-8", "<h1>Hello from C</h1>\n", "");
            printf("%s %s → 200\n", method, path);
        } else if (strcmp(path, "/hello") == 0) {
            respond(c, 200, "OK", "text/plain; charset=utf-8", "こんにちは\n", "");
            printf("%s %s → 200\n", method, path);
        } else {
            respond(c, 404, "Not Found", "text/plain; charset=utf-8", "見つかりません\n", "");
            printf("%s %s → 404\n", method, path);
        }
        close(c);
    }
    close(srv);
    return 0;
}
```

```bash
gcc -std=gnu11 -Wall -Wextra -Werror -o http_server http_server.c
./http_server 4          # 4件処理して終了
```

## `curl`で試す

```bash
curl -i http://127.0.0.1:18083/
```

```
HTTP/1.0 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: 22
Connection: close

<h1>Hello from C</h1>
```

```bash
curl -i http://127.0.0.1:18083/nothing
```

```
HTTP/1.0 404 Not Found
Content-Type: text/plain; charset=utf-8
Content-Length: 22
Connection: close

見つかりません
```

```bash
curl -i -X POST http://127.0.0.1:18083/
```

```
HTTP/1.0 405 Method Not Allowed
Content-Type: text/plain; charset=utf-8
Content-Length: 31
Allow: GET
Connection: close

GETだけ対応しています
```

**ステータスコードだけを見る**：

```bash
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:18083/hello
```

```
200
```

**サーバー側のログ**

```
HTTPサーバー開始: http://127.0.0.1:18083/
GET / → 200
GET /nothing → 404
POST / → 405
GET /hello → 200
```

## `nc`（netcat）で生のリクエストを送る

**ブラウザや`curl`を使わず、手でリクエストを書いて送る**と**HTTPが、ただのテキストであること**が分かります。

```bash
printf 'GET /hello HTTP/1.0\r\nHost: localhost\r\n\r\n' | nc 127.0.0.1 18083
```

```
HTTP/1.0 200 OK
Content-Type: text/plain; charset=utf-8
Content-Length: 16
Connection: close

こんにちは
```

## このサーバーの限界（学習用）

| 項目 | 現状 | 実用では |
| --- | --- | --- |
| 同時接続 | **1件ずつ処理** | [`poll`など](./multi.html)で並行処理 |
| 接続の再利用 | **なし**（`Connection: close`） | HTTP/1.1の**keep-alive** |
| 暗号化 | **なし**（平文） | **HTTPS（TLS）**。**OpenSSLなどのライブラリ**を使う |
| ファイル配信 | **しない** | **パスの検証が必須**（下記） |
| リクエストの大きさ | **2KBまで** | 上限を決め、超えたら`413`などを返す |

### ファイルを配信するなら：パストラバーサルに注意

- `GET /../../etc/passwd`のような**パスで、公開したくないファイルを読まれる**攻撃が、**パストラバーサル**です。
- **対策**：**`..`を含むパスは拒否**する。**公開ディレクトリの外に出ていないことを、`realpath`で確認**する。**そもそも、自作サーバーで、任意のファイルを配信しない**（このコードは固定の文字列だけ返す）。

## 次に読む

[7. 堅牢にするために（エラー・タイムアウト・シグナル）](./robust.html)

{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
