---
layout: default
title: POSIXのシステムプログラミング
parent: C言語：中上級テクニック
grand_parent: C言語
nav_order: 9
date: 2026-11-28
---

{% raw %}
# POSIXのシステムプログラミング

C標準ライブラリを超えて、**OSの機能を直接使う**ための、POSIX APIの入門です（Linux/macOS）。以下の例は、`-std=gnu11`でコンパイルしています。

## 1. ファイルディスクリプタ（`open`/`read`/`write`）

`fopen`の`FILE *`は、バッファ付きのラッパーで、**その下にあるのが、整数の「ファイルディスクリプタ」**です。標準入力は`0`、標準出力は`1`、標準エラーは`2`です。

```c
#include <stdio.h>
#include <fcntl.h>
#include <unistd.h>
#include <string.h>

int main(void)
{
    const char *path = "posix_demo.txt";
    int fd = open(path, O_WRONLY | O_CREAT | O_TRUNC, 0644);
    if (fd < 0) { perror("open"); return 1; }
    const char *msg = "hello, posix\n";
    ssize_t n = write(fd, msg, strlen(msg));       // 書けたバイト数が返る（部分書き込みもありうる）
    close(fd);
    printf("書き込み: %zd byte\n", n);

    char buf[64];
    fd = open(path, O_RDONLY);
    ssize_t r = read(fd, buf, sizeof(buf) - 1);
    close(fd);
    buf[r] = '\0';
    printf("読み込み: %s", buf);

    unlink(path);                                   // ファイルの削除
    return 0;
}
```

**実行結果**

```
書き込み: 13 byte
読み込み: hello, posix
```

**`read`や`write`は、要求したバイト数より少なく返ることがある**ので、**ループで繰り返す**のが正しい使い方です（ソケットやパイプで、特に重要）。

## 2. プロセスの生成：`fork`、`wait`

`fork`は、**自分自身のコピーのプロセス**を作ります。戻り値は、**子では`0`、親では子のPID**です。

```c
#include <stdio.h>
#include <stdlib.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void)
{
    printf("fork の前\n");
    fflush(stdout);                // 重要：バッファの中身が、子にもコピーされて、二重に出力されるのを防ぐ

    pid_t pid = fork();
    if (pid < 0) { perror("fork"); return 1; }

    if (pid == 0) {                // 子プロセス
        printf("子: 処理して終了コード 7 で終了\n");
        fflush(stdout);
        _exit(7);                  // 子では、_exit が安全（親のバッファを再度フラッシュしない）
    }

    int status;
    waitpid(pid, &status, 0);      // 子の終了を待つ（待たないと、ゾンビプロセスになる）
    if (WIFEXITED(status)) printf("親: 子の終了コード = %d\n", WEXITSTATUS(status));
    return 0;
}
```

**実行結果**

```
fork の前
子: 処理して終了コード 7 で終了
親: 子の終了コード = 7
```

## 3. パイプによるプロセス間通信

```c
#include <stdio.h>
#include <string.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void)
{
    int fd[2];                      // fd[0]：読み取り側、fd[1]：書き込み側
    if (pipe(fd) < 0) return 1;

    pid_t pid = fork();
    if (pid == 0) {                 // 子：読む
        close(fd[1]);               // 使わない側は閉じる（閉じないと、EOF が来ない）
        char buf[64];
        ssize_t n = read(fd[0], buf, sizeof(buf) - 1);
        buf[n > 0 ? n : 0] = '\0';
        printf("子が受け取った: %s\n", buf);
        fflush(stdout);
        close(fd[0]);
        _exit(0);
    }

    close(fd[0]);                   // 親：書く
    const char *msg = "pipe 経由のメッセージ";
    write(fd[1], msg, strlen(msg));
    close(fd[1]);
    waitpid(pid, NULL, 0);
    return 0;
}
```

**実行結果**

```
子が受け取った: pipe 経由のメッセージ
```

## 4. 別のプログラムを実行する：`popen`と`exec`

```c
#include <stdio.h>

int main(void)
{
    FILE *p = popen("echo hello from shell; echo second line", "r");   // コマンドの出力を、ファイルのように読む
    if (!p) return 1;
    char line[128];
    while (fgets(line, sizeof(line), p)) printf("受信: %s", line);
    int rc = pclose(p);
    printf("終了ステータス: %d\n", rc);
    return 0;
}
```

**実行結果**

```
受信: hello from shell
受信: second line
終了ステータス: 0
```

**`system()`や`popen()`に、ユーザー入力を含めると、コマンドインジェクション**になります。入力を渡すときは、**`fork` + `execvp`で、引数を配列で渡す**のが安全です（シェルを経由しない）。

## 5. シグナル

```c
#include <stdio.h>
#include <signal.h>
#include <unistd.h>

static volatile sig_atomic_t got_signal = 0;     // ハンドラとの共有は、volatile sig_atomic_t のみ安全

static void handler(int sig) { (void)sig; got_signal = 1; }

int main(void)
{
    struct sigaction sa;
    sa.sa_handler = handler;
    sigemptyset(&sa.sa_mask);
    sa.sa_flags = 0;
    sigaction(SIGUSR1, &sa, NULL);          // signal() ではなく、sigaction を使う

    raise(SIGUSR1);                         // 自分にシグナルを送る
    printf("シグナルを受信: %s\n", got_signal ? "yes" : "no");
    return 0;
}
```

**実行結果**

```
シグナルを受信: yes
```

**シグナルハンドラの中では、「非同期シグナルに安全な関数」しか呼べません**（`printf`や`malloc`は不可）。**フラグを立てるだけ**にして、メインの処理で対応するのが定石です。

## 6. メモリマップトファイル（`mmap`）

**ファイルの内容を、メモリ上の配列のように**扱えます。大きなファイルを、効率よく読む方法です。

```c
#include <stdio.h>
#include <fcntl.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>

int main(void)
{
    const char *path = "mmap_demo.txt";
    FILE *fp = fopen(path, "w");
    fputs("line1\nline2\nline3\n", fp);
    fclose(fp);

    int fd = open(path, O_RDONLY);
    struct stat st;
    fstat(fd, &st);
    char *p = mmap(NULL, st.st_size, PROT_READ, MAP_PRIVATE, fd, 0);
    if (p == MAP_FAILED) { perror("mmap"); return 1; }
    close(fd);                                   // マップ後は、閉じてよい

    int lines = 0;
    for (off_t i = 0; i < st.st_size; i++) if (p[i] == '\n') lines++;   // 配列として走査
    printf("サイズ=%lld byte 行数=%d\n", (long long)st.st_size, lines);

    munmap(p, st.st_size);
    unlink(path);
    return 0;
}
```

**実行結果**

```
サイズ=18 byte 行数=3
```

## 7. 多重化：`poll`

**複数のファイルディスクリプタ（ソケット、パイプなど）の、どれかが読める／書けるようになるまで待つ**仕組みです。サーバの基本になります（`select`、`poll`、Linuxの`epoll`）。

```c
#include <stdio.h>
#include <poll.h>
#include <string.h>
#include <unistd.h>

int main(void)
{
    int a[2], b[2];
    pipe(a); pipe(b);
    write(b[1], "data on B", 9);               // B だけにデータがある

    struct pollfd fds[2] = {
        {.fd = a[0], .events = POLLIN},
        {.fd = b[0], .events = POLLIN},
    };
    int n = poll(fds, 2, 1000);                  // 最大1000ms 待つ
    printf("準備できた数: %d\n", n);
    for (int i = 0; i < 2; i++) {
        printf("fd[%d]: %s\n", i, (fds[i].revents & POLLIN) ? "読める" : "データなし");
    }
    return 0;
}
```

**実行結果**

```
準備できた数: 1
fd[0]: データなし
fd[1]: 読める
```

## 8. TCPソケット：ローカルのエコーサーバ

`socket` → `bind` → `listen` → `accept`（サーバ側）、`socket` → `connect`（クライアント側）の流れです。ここでは、**ポートを`0`にして、OSに空きポートを選ばせ**、`fork`で、クライアントを作ります。

```c
#include <stdio.h>
#include <string.h>
#include <arpa/inet.h>
#include <netinet/in.h>
#include <sys/socket.h>
#include <sys/wait.h>
#include <unistd.h>

int main(void)
{
    // サーバ：ループバックアドレスの、空きポートで待ち受ける
    int srv = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in addr = {0};
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    addr.sin_port = 0;
    if (bind(srv, (struct sockaddr *)&addr, sizeof(addr)) < 0) { perror("bind"); return 1; }
    listen(srv, 1);

    socklen_t len = sizeof(addr);
    getsockname(srv, (struct sockaddr *)&addr, &len);      // OSが選んだポートを取得
    unsigned short port = ntohs(addr.sin_port);

    pid_t pid = fork();
    if (pid == 0) {                                         // クライアント
        close(srv);
        int c = socket(AF_INET, SOCK_STREAM, 0);
        connect(c, (struct sockaddr *)&addr, sizeof(addr));
        const char *msg = "hello server";
        write(c, msg, strlen(msg));
        char buf[64];
        ssize_t n = read(c, buf, sizeof(buf) - 1);          // エコーが返ってくる
        buf[n] = '\0';
        printf("クライアントが受信: %s\n", buf);
        fflush(stdout);
        close(c);
        _exit(0);
    }

    int conn = accept(srv, NULL, NULL);                     // サーバ：接続を受け付ける
    char buf[64];
    ssize_t n = read(conn, buf, sizeof(buf));
    write(conn, buf, n);                                    // そのまま返す（エコー）
    close(conn);
    close(srv);
    waitpid(pid, NULL, 0);
    printf("サーバ: %zd byte をエコーした（OSが選んだポートを使用: %s）\n", n, port > 0 ? "yes" : "no");
    return 0;
}
```

**実行結果**

```
クライアントが受信: hello server
サーバ: 12 byte をエコーした（OSが選んだポートを使用: yes）
```

**サーバを実用にするには**：複数の接続を扱う（`poll`／`epoll`、スレッド）、部分的な読み書き（`read`と`write`のループ）、タイムアウト、シグナル（`SIGPIPE`）、エラー処理が必要です。

## 9. 移植性

- POSIX APIは、**Windowsでは、そのままでは使えません**（WSL、MinGW、Cygwin、または、Win32 APIを別に書く）。
- **ヘッダに機能テストマクロ**（`#define _POSIX_C_SOURCE 200809L`）を書くと、厳密なC標準のモードでも、POSIX関数が宣言される。
- 実用では、**libuv**、**libevent**などの、抽象化ライブラリも、検討する。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
