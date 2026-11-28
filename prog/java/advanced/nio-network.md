---
layout: default
title: NIOとネットワークプログラミング
parent: Java：中上級テクニック
grand_parent: Java
nav_order: 6
date: 2026-11-28
---

{% raw %}
# NIOとネットワークプログラミング

## 1. `ByteBuffer`：バイナリデータの扱い

**NIO**の基本は、**バッファ**です。`position`（現在位置）、`limit`（読み書きの上限）、`capacity`（容量）を持ち、**書き込み→`flip()`→読み込み**の順に使います。

```java
import java.nio.*;
import java.nio.charset.StandardCharsets;

public class BufferDemo {
    public static void main(String[] args) {
        ByteBuffer buf = ByteBuffer.allocate(32);

        // 書き込み
        buf.putInt(0x12345678);
        buf.putShort((short) 1000);
        buf.put("OK".getBytes(StandardCharsets.UTF_8));
        System.out.println("書き込み後: position=" + buf.position() + " limit=" + buf.limit());

        buf.flip();                                       // 書き込みモード → 読み込みモード
        System.out.println("flip後: position=" + buf.position() + " limit=" + buf.limit());

        System.out.printf("%08X %d%n", buf.getInt(), buf.getShort());
        byte[] rest = new byte[buf.remaining()];
        buf.get(rest);
        System.out.println(new String(rest, StandardCharsets.UTF_8));

        // バイト順（エンディアン）の指定
        ByteBuffer le = ByteBuffer.allocate(4).order(ByteOrder.LITTLE_ENDIAN);
        le.putInt(1);
        System.out.println(java.util.Arrays.toString(le.array()));
    }
}
```

**実行結果**

```
書き込み後: position=8 limit=32
flip後: position=0 limit=8
12345678 1000
OK
[1, 0, 0, 0]
```

## 2. `FileChannel`とメモリマップトファイル

```java
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.channels.FileChannel;
import java.nio.file.*;

public class ChannelDemo {
    public static void main(String[] args) throws IOException {
        Path path = Files.createTempFile("channel", ".bin");

        try (FileChannel ch = FileChannel.open(path, StandardOpenOption.WRITE, StandardOpenOption.READ)) {
            ch.write(ByteBuffer.wrap("hello channel".getBytes()));

            // 位置を指定して、読み書き
            ch.write(ByteBuffer.wrap("C".getBytes()), 6);
            ByteBuffer rb = ByteBuffer.allocate(13);
            ch.read(rb, 0);
            System.out.println(new String(rb.array()));

            // メモリマップ：ファイルを、メモリのように扱う
            var mapped = ch.map(FileChannel.MapMode.READ_WRITE, 0, ch.size());
            mapped.put(0, (byte) 'H');
            System.out.println((char) mapped.get(0) + " サイズ=" + ch.size());
        }
        System.out.println(Files.readString(path));
        Files.delete(path);
    }
}
```

**実行結果**

```
hello Channel
H サイズ=13
Hello Channel
```

## 3. 組み込みのHTTPサーバーと、HTTPクライアント

JDKには、**簡易なHTTPサーバー**（`com.sun.net.httpserver`）と、**HTTPクライアント**（`java.net.http`、Java 11以降）が付属しています。ローカルで、両方を動かしてみます。

```java
import com.sun.net.httpserver.HttpServer;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.*;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.Executors;

public class HttpDemo {
    public static void main(String[] args) throws Exception {
        HttpServer server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);   // ポート0：OSが空きポートを選ぶ
        server.createContext("/hello", ex -> {
            String name = ex.getRequestURI().getQuery();                  // 例：name=taro
            byte[] body = ("Hello, " + (name == null ? "guest" : name.replace("name=", "")) + "!").getBytes(StandardCharsets.UTF_8);
            ex.getResponseHeaders().add("Content-Type", "text/plain; charset=utf-8");
            ex.sendResponseHeaders(200, body.length);
            try (OutputStream os = ex.getResponseBody()) { os.write(body); }
        });
        server.createContext("/echo", ex -> {                              // POST のボディを、そのまま返す
            byte[] in = ex.getRequestBody().readAllBytes();
            ex.sendResponseHeaders(200, in.length);
            try (OutputStream os = ex.getResponseBody()) { os.write(in); }
        });
        server.setExecutor(Executors.newVirtualThreadPerTaskExecutor());   // リクエストを、仮想スレッドで処理
        server.start();
        int port = server.getAddress().getPort();

        HttpClient client = HttpClient.newHttpClient();

        // GET（同期）
        HttpResponse<String> r1 = client.send(
            HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + "/hello?name=taro")).build(),
            HttpResponse.BodyHandlers.ofString());
        System.out.println(r1.statusCode() + " " + r1.body());

        // POST（非同期）：CompletableFuture が返る
        HttpRequest post = HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + "/echo"))
            .POST(HttpRequest.BodyPublishers.ofString("ping")).build();
        String body = client.sendAsync(post, HttpResponse.BodyHandlers.ofString())
            .thenApply(HttpResponse::body).get();
        System.out.println("echo: " + body);

        // 存在しないパス
        System.out.println(client.send(HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + "/none")).build(),
            HttpResponse.BodyHandlers.ofString()).statusCode());

        server.stop(0);
    }
}
```

**実行結果**

```
200 Hello, taro!
echo: ping
404
```

**`HttpClient`の使い方の要点**

- **`HttpClient`は、使い回す**（接続プールを持つ）。リクエストごとに作らない。
- **タイムアウト**を設定する（`HttpClient.newBuilder().connectTimeout(...)`、`HttpRequest.timeout(...)`）。
- `HttpResponse.BodyHandlers`で、`String`、`byte[]`、`InputStream`（ストリーム）、ファイルへの保存を選べる。
- HTTP/2に対応（既定で、可能なら使う）。

## 4. TCPソケットと仮想スレッド

**1接続1スレッド**の、素朴なサーバーが、**仮想スレッド**で、現実的になりました（スレッドが、軽量なため）。

```java
import java.io.*;
import java.net.*;
import java.util.concurrent.*;

public class EchoServer {
    public static void main(String[] args) throws Exception {
        try (ServerSocket server = new ServerSocket(0, 50, InetAddress.getLoopbackAddress());
             ExecutorService pool = Executors.newVirtualThreadPerTaskExecutor()) {

            int port = server.getLocalPort();

            // サーバー側：接続ごとに、仮想スレッドで処理
            pool.submit(() -> {
                for (int i = 0; i < 3; i++) {
                    Socket s = server.accept();
                    pool.submit(() -> {
                        try (s; BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
                             PrintWriter out = new PrintWriter(s.getOutputStream(), true)) {
                            String line = in.readLine();
                            out.println("echo: " + line);
                        } catch (IOException ignored) {}
                        return null;
                    });
                }
                return null;
            });

            // クライアント側：3つの接続
            for (int i = 1; i <= 3; i++) {
                try (Socket c = new Socket(InetAddress.getLoopbackAddress(), port);
                     PrintWriter out = new PrintWriter(c.getOutputStream(), true);
                     BufferedReader in = new BufferedReader(new InputStreamReader(c.getInputStream()))) {
                    out.println("msg" + i);
                    System.out.println(in.readLine());
                }
            }
        }
    }
}
```

**実行結果**

```
echo: msg1
echo: msg2
echo: msg3
```

## 5. NIOのセレクタ（ノンブロッキングI/O）

**1つのスレッドで、多数の接続**を扱う方式（`Selector`、`SocketChannel`）です。**Netty**、**Vert.x**などのフレームワークの、土台です。

| 方式 | スレッド | 特徴 |
| --- | --- | --- |
| **ブロッキングI/O + 仮想スレッド** | 1接続1仮想スレッド | **コードが単純**。Java 21以降の、有力な選択肢 |
| **ブロッキングI/O + スレッドプール** | プールのサイズが、同時接続数の上限 | 古典的 |
| **NIO（ノンブロッキング）** | 少数のスレッド | 高性能だが、**コードが複雑**（状態管理が必要）。**Nettyなどのライブラリを使う** |

**自分でNIOのセレクタを書くより、Netty、Vert.xなどのライブラリ、または、仮想スレッドの利用**を検討します。

## 6. ネットワークのコードで、押さえること

- **タイムアウトを、必ず設定**する（接続、読み取り）。設定しないと、無限に待つ。
- **部分的な読み書き**を前提にする（`read`が、要求より少ないバイト数を返す）。**メッセージの境界**（長さの接頭辞、区切り文字）を、プロトコルで決める。
- **リソース（ソケット、ストリーム）は、`try-with-resources`で閉じる**。
- **文字コード**を指定する（UTF-8）。
- **入力を信用しない**（サイズの上限、形式の検証）。
- **セキュリティ**：TLS（`HTTPS`、`SSLContext`）、認証、**SSRF**（サーバーに、任意のURLを取得させない）に注意する。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
