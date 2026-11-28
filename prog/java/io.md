---
layout: default
title: ファイル入出力
parent: Java：基礎
grand_parent: Java
nav_order: 10
date: 2026-11-28
---

{% raw %}
# ファイル入出力

最近のJavaでは、**`java.nio.file`**（`Path`と`Files`）を使うのが基本です。

## ファイルの読み書き（簡単な方法）

```java
import java.io.IOException;
import java.nio.file.*;
import java.util.List;

public class FilesDemo {
    public static void main(String[] args) throws IOException {
        Path path = Files.createTempFile("demo", ".txt");   // 一時ファイル

        // 書き込み（UTF-8）
        Files.writeString(path, "1行目\n2行目\n3行目\n");

        // まとめて読み込み
        String all = Files.readString(path);
        System.out.print(all);

        // 行ごとにリストで読み込み
        List<String> lines = Files.readAllLines(path);
        System.out.println(lines.size() + "行");

        // 追記
        Files.writeString(path, "4行目\n", StandardOpenOption.APPEND);
        System.out.println(Files.readAllLines(path).size() + "行");

        Files.delete(path);
        System.out.println("存在する？ " + Files.exists(path));
    }
}
```

**実行結果**

```
1行目
2行目
3行目
3行
4行
存在する？ false
```

## 大きなファイルを1行ずつ読む

ファイル全体をメモリに載せたくないときは、**`BufferedReader`**か、`Files.lines`を使います。**try-with-resourcesで、必ず閉じます**。

```java
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.stream.Stream;

public class ReadLines {
    public static void main(String[] args) throws IOException {
        Path path = Files.createTempFile("lines", ".txt");
        Files.writeString(path, "apple,100\nbanana,200\ncherry,300\n");

        // BufferedReader
        try (BufferedReader br = Files.newBufferedReader(path, StandardCharsets.UTF_8)) {
            String line;
            int total = 0;
            while ((line = br.readLine()) != null) {
                String[] parts = line.split(",");
                total += Integer.parseInt(parts[1]);
            }
            System.out.println("合計: " + total);
        }

        // Files.lines（Streamは、閉じる必要がある）
        try (Stream<String> s = Files.lines(path)) {
            System.out.println(s.filter(l -> l.startsWith("b")).count());
        }

        Files.delete(path);
    }
}
```

**実行結果**

```
合計: 600
1
```

## 書き込み（`BufferedWriter`）

```java
import java.io.*;
import java.nio.file.*;

public class WriteDemo {
    public static void main(String[] args) throws IOException {
        Path path = Files.createTempFile("out", ".csv");

        try (BufferedWriter w = Files.newBufferedWriter(path)) {
            w.write("name,score");
            w.newLine();
            for (int i = 1; i <= 3; i++) {
                w.write("user" + i + "," + (i * 10));
                w.newLine();
            }
        }   // ここで自動的に閉じられる（フラッシュも行われる）

        System.out.print(Files.readString(path));
        Files.delete(path);
    }
}
```

**実行結果**

```
name,score
user1,10
user2,20
user3,30
```

## ディレクトリとパス

```java
import java.io.IOException;
import java.nio.file.*;
import java.util.stream.Stream;

public class PathDemo {
    public static void main(String[] args) throws IOException {
        Path dir = Files.createTempDirectory("demo");
        Files.writeString(dir.resolve("a.txt"), "A");
        Files.writeString(dir.resolve("b.txt"), "B");
        Files.createDirectory(dir.resolve("sub"));

        Path p = dir.resolve("a.txt");
        System.out.println(p.getFileName() + " " + Files.size(p) + "byte");

        try (Stream<Path> list = Files.list(dir)) {
            list.map(x -> x.getFileName().toString()).sorted().forEach(System.out::println);
        }

        // 後片付け
        try (Stream<Path> walk = Files.walk(dir)) {
            walk.sorted(java.util.Comparator.reverseOrder()).forEach(x -> x.toFile().delete());
        }
    }
}
```

**実行結果**

```
a.txt 1byte
a.txt
b.txt
sub
```

| メソッド | 内容 |
| --- | --- |
| `Path.of("a", "b.txt")` | パスを作る |
| `path.resolve("x")` | パスを連結する |
| `path.getFileName()` / `getParent()` | ファイル名／親ディレクトリ |
| `Files.exists` / `isDirectory` | 存在／種類の確認 |
| `Files.copy` / `move` / `delete` | コピー／移動／削除 |
| `Files.list` / `walk` | ディレクトリの一覧／再帰的な走査 |

## 標準入力（`Scanner`）

```java
import java.util.Scanner;

public class Input {
    public static void main(String[] args) {
        try (Scanner sc = new Scanner(System.in)) {
            int n = sc.nextInt();
            String s = sc.next();
            System.out.println(n + " " + s);
        }
    }
}
```

競技プログラミングなど、大量の入力を読むときは、`BufferedReader(new InputStreamReader(System.in))`のほうが速いです。

## 文字コード

- Java 18以降は、**標準の文字コードがUTF-8**です。
- それより前のバージョンや、Windowsの古いファイルは、**文字コードを明示**する（`StandardCharsets.UTF_8`、`Charset.forName("Shift_JIS")`）のが安全です。

## 古いAPI（`java.io.File`）

`File`クラスや`FileReader`は、古いAPIです。新しく書くときは、`Path`と`Files`を使います。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
