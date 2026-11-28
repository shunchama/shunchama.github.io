---
layout: default
title: Apache Commons（Lang・IO・CSV・Codec）
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 3
date: 2026-11-28
---

{% raw %}
# Apache Commons

Apache Software Foundationの、**小さな汎用ライブラリの集まり**です。**長い歴史**があり、多くのライブラリが、**依存として取り込んでいる**ため、プロジェクトの依存関係に、すでに含まれていることも多くあります。

| ライブラリ | 内容 |
| --- | --- |
| **Commons Lang3** | 文字列、配列、数値、リフレクション、日時などの、`java.lang`の補完 |
| **Commons IO** | ファイルとストリームの、補助 |
| **Commons Collections4** | 標準にない、コレクション（`Bag`、`MultiValuedMap`、`LRUMap`など） |
| **Commons CSV** | CSVの読み書き |
| **Commons Codec** | Base64、16進数、ハッシュ、URLエンコードなど |
| **Commons Text** | 文字列の置換、類似度（Levenshtein距離など） |
| **Commons Math** | 数値計算（`commons-math3`。新しい用途では、別の選択肢も） |
| **Commons Compress** | zip、tar、gzipなどの圧縮 |

動作確認：Commons Lang3 3.22.0、IO 2.22.0、CSV 1.14.1、Collections4 4.6.0、Codec 1.23.0、JDK 21。

## 導入（Maven）

```xml
<dependency>
  <groupId>org.apache.commons</groupId>
  <artifactId>commons-lang3</artifactId>
  <version>3.22.0</version>
</dependency>
```

## 1. Commons Lang3：文字列

標準ライブラリに追加された機能も多い（`isBlank`、`repeat`など）ため、**Java 11以降では、必要なものだけ**使います。

```java
import org.apache.commons.lang3.StringUtils;

public class LangStrings {
    public static void main(String[] args) {
        // null 安全
        System.out.println(StringUtils.isBlank(null) + " " + StringUtils.isBlank("  ") + " " + StringUtils.isNotEmpty(" "));
        System.out.println(StringUtils.defaultIfBlank("  ", "既定値"));

        // 加工
        System.out.println(StringUtils.abbreviate("The quick brown fox", 12));
        System.out.println(StringUtils.leftPad("7", 3, '0') + " " + StringUtils.center("ab", 6, '*'));
        System.out.println(StringUtils.capitalize("hello") + " " + StringUtils.reverse("abc"));
        System.out.println(StringUtils.substringBetween("[tag]", "[", "]"));
        System.out.println(StringUtils.countMatches("banana", "an"));

        // 分割と結合（null 安全）
        System.out.println(String.join("|", StringUtils.split("a,b,,c", ',')));
        System.out.println(StringUtils.join(new int[]{1, 2, 3}, '-'));

        // 比較
        System.out.println(StringUtils.equalsIgnoreCase("ABC", "abc") + " " + StringUtils.getLevenshteinDistance("kitten", "sitting"));
    }
}
```

**実行結果**

```
true true true
既定値
The quick...
007 **ab**
Hello cba
tag
2
a|b|c
1-2-3
true 3
```

## 2. Commons Lang3：配列、Range、Pair

```java
import org.apache.commons.lang3.*;
import org.apache.commons.lang3.tuple.*;
import java.util.Arrays;

public class LangMisc {
    public static void main(String[] args) {
        // 配列
        int[] a = {1, 2, 3};
        System.out.println(Arrays.toString(ArrayUtils.add(a, 4)) + " " + Arrays.toString(ArrayUtils.remove(a, 0)));
        System.out.println(ArrayUtils.contains(a, 2) + " " + ArrayUtils.indexOf(a, 3));
        int[] r = a.clone();
        ArrayUtils.reverse(r);
        System.out.println(Arrays.toString(r));
        System.out.println(Arrays.toString(ArrayUtils.toObject(a)));

        // Pair / Triple：簡易な組
        Pair<String, Integer> p = Pair.of("age", 30);
        System.out.println(p.getLeft() + "=" + p.getRight() + " " + p);
        Triple<Integer, Integer, Integer> t = Triple.of(1, 2, 3);
        System.out.println(t.getMiddle());

        // 範囲（Range）
        Range<Integer> range = Range.between(1, 10);
        System.out.println(range.contains(5) + " " + range.isOverlappedBy(Range.between(8, 20)));

        // 数値
        System.out.println(org.apache.commons.lang3.math.NumberUtils.isCreatable("12.5") + " " + org.apache.commons.lang3.math.NumberUtils.toInt("abc", -1));
        System.out.println(org.apache.commons.lang3.math.NumberUtils.max(3, 9, 4));

        // Validate：前提条件の検査
        try { Validate.isTrue(a.length > 5, "配列が短い: %d", a.length); }
        catch (IllegalArgumentException e) { System.out.println(e.getMessage()); }
    }
}
```

**実行結果**

```
[1, 2, 3, 4] [2, 3]
true 2
[3, 2, 1]
[1, 2, 3]
age=30 (age,30)
2
true true
true -1
9
配列が短い: 3
```

## 3. Commons Lang3：`EqualsBuilder`、`HashCodeBuilder`、`ToStringBuilder`

`record`を使えない古いコードで、`equals`/`hashCode`/`toString`を、簡潔に書けます。

```java
import org.apache.commons.lang3.builder.*;

public class BuilderDemo {
    static class Point {
        final int x, y;
        Point(int x, int y) { this.x = x; this.y = y; }
        @Override public boolean equals(Object o) {
            return o instanceof Point p && new EqualsBuilder().append(x, p.x).append(y, p.y).isEquals();
        }
        @Override public int hashCode() { return new HashCodeBuilder(17, 37).append(x).append(y).toHashCode(); }
        @Override public String toString() { return new ToStringBuilder(this, ToStringStyle.SHORT_PREFIX_STYLE).append("x", x).append("y", y).toString(); }
    }

    public static void main(String[] args) {
        Point a = new Point(1, 2), b = new Point(1, 2);
        System.out.println(a.equals(b) + " " + (a.hashCode() == b.hashCode()) + " " + a);
    }
}
```

**実行結果**

```
true true BuilderDemo.Point[x=1,y=2]
```

（現在は、`record`または、`Objects.hash`で足ります。**既存のコードを読むために、知っておく**価値があります。）

## 4. Commons IO

```java
import org.apache.commons.io.*;
import org.apache.commons.io.filefilter.*;
import java.io.File;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

public class IoDemo {
    public static void main(String[] args) throws Exception {
        Path dir = Files.createTempDirectory("cio");
        File f = new File(dir.toFile(), "a.txt");

        FileUtils.writeStringToFile(f, "hello\ncommons io\n", StandardCharsets.UTF_8);
        System.out.println(FileUtils.readLines(f, StandardCharsets.UTF_8));
        System.out.println(FileUtils.sizeOf(f) + " byte / " + FileUtils.byteCountToDisplaySize(5L * 1024 * 1024));

        // ファイル名の操作
        System.out.println(FilenameUtils.getExtension("report.final.pdf") + " " + FilenameUtils.getBaseName("/a/b/report.pdf") + " " + FilenameUtils.removeExtension("x.tar.gz"));

        // コピーと、ディレクトリ走査
        FileUtils.copyFile(f, new File(dir.toFile(), "b.txt"));
        Collection<File> txt = FileUtils.listFiles(dir.toFile(), new SuffixFileFilter(".txt"), null);
        System.out.println(txt.stream().map(File::getName).sorted().toList());

        // ストリームの全読み込み
        try (var in = FileUtils.openInputStream(f)) {
            System.out.println(IOUtils.toString(in, StandardCharsets.UTF_8).length() + "文字");
        }

        FileUtils.deleteDirectory(dir.toFile());                  // ディレクトリごと削除
        System.out.println(Files.exists(dir));
    }
}
```

**実行結果**

```
[hello, commons io]
17 byte / 5 MB
pdf report x.tar
[a.txt, b.txt]
17文字
false
```

**標準のNIO**（`Files`、`Path`）で、**ほとんど同じことができる**ようになりました。Commons IOは、**ディレクトリごとのコピー・削除、ファイルフィルタ、ストリームのユーティリティ**で、便利です。

## 5. Commons CSV

CSVは、**引用符、改行、カンマを含むフィールド**など、**手で`split(",")`では、正しく扱えない**ことがあります。

```java
import org.apache.commons.csv.*;
import java.io.*;

public class CsvDemo {
    public static void main(String[] args) throws Exception {
        String csv = """
            name,comment,score
            Taro,"hello, world",80
            Hanako,"line1
            line2",95
            """;

        // 読み込み（ヘッダ付き）
        CSVFormat format = CSVFormat.DEFAULT.builder().setHeader().setSkipHeaderRecord(true).build();
        try (CSVParser parser = format.parse(new StringReader(csv))) {
            for (CSVRecord r : parser) {
                System.out.println(r.get("name") + " | " + r.get("comment").replace("\n", "\\n") + " | " + Integer.parseInt(r.get("score")));
            }
        }

        // 書き込み（必要に応じて、引用符が付く）
        StringWriter sw = new StringWriter();
        try (CSVPrinter p = new CSVPrinter(sw, CSVFormat.DEFAULT.builder().setHeader("id", "text").build())) {
            p.printRecord(1, "a,b");
            p.printRecord(2, "say \"hi\"");
        }
        System.out.print(sw);
    }
}
```

**実行結果**

```
Taro | hello, world | 80
Hanako | line1\nline2 | 95
id,text
1,"a,b"
2,"say ""hi"""
```

## 6. Commons Codec

```java
import org.apache.commons.codec.binary.*;
import org.apache.commons.codec.digest.DigestUtils;
import java.nio.charset.StandardCharsets;

public class CodecDemo {
    public static void main(String[] args) {
        byte[] data = "こんにちは".getBytes(StandardCharsets.UTF_8);
        System.out.println(Base64.encodeBase64String(data));
        System.out.println(Hex.encodeHexString("AB".getBytes()));
        System.out.println(DigestUtils.sha256Hex("hello"));
        System.out.println(DigestUtils.md5Hex("hello"));
    }
}
```

**実行結果**

```
44GT44KT44Gr44Gh44Gv
4142
2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
5d41402abc4b2a76b9719d911017c592
```

**標準でも可能**：`java.util.Base64`、`MessageDigest`、`HexFormat`（Java 17以降）。**パスワードのハッシュには、MD5やSHAを使わない**（bcrypt、Argon2、PBKDF2を使う）。

## 7. Commons Collections4

```java
import org.apache.commons.collections4.*;
import org.apache.commons.collections4.bag.HashBag;
import org.apache.commons.collections4.map.LRUMap;
import org.apache.commons.collections4.multimap.ArrayListValuedHashMap;
import java.util.*;

public class CollectionsDemo {
    public static void main(String[] args) {
        // LRUMap：最近使われていないものから、追い出す固定サイズのマップ
        LRUMap<String, Integer> lru = new LRUMap<>(2);
        lru.put("a", 1); lru.put("b", 2);
        lru.get("a");                      // a を、最近使った
        lru.put("c", 3);                   // b が追い出される
        System.out.println(lru.keySet());

        // MultiValuedMap（Guava の Multimap に相当）
        MultiValuedMap<String, Integer> mm = new ArrayListValuedHashMap<>();
        mm.put("x", 1); mm.put("x", 2);
        System.out.println(mm.get("x"));

        // Bag（出現回数を持つ集合）
        Bag<String> bag = new HashBag<>(List.of("a", "b", "a"));
        System.out.println(bag.getCount("a"));

        // 集合演算と、便利なユーティリティ
        System.out.println(CollectionUtils.intersection(List.of(1, 2, 3), List.of(2, 3, 4)));
        System.out.println(CollectionUtils.isEmpty(null) + " " + ListUtils.partition(List.of(1, 2, 3, 4, 5), 2));
    }
}
```

**実行結果**

```
[a, c]
[1, 2]
2
[2, 3]
true [[1, 2], [3, 4], [5]]
```

## 使いどころの指針

- **Javaの標準ライブラリが、進化した**ため、Commons Lang3の一部は、不要になった（`String.isBlank`、`Objects`、`List.of`など）。
- **Commons Lang3は、今でも便利**：`StringUtils`の`null`安全、`ArrayUtils`、`Pair`、`Validate`。
- **CSVは、自分で書かず、Commons CSV（または、OpenCSV、Jackson CSV）**を使う。
- バージョンの管理：**多くのライブラリが、Commonsの古いバージョンに依存**している。**脆弱性**（Commons Textの過去のCVEなど）の情報に、注意する。

公式：<https://commons.apache.org/>（リンクは記憶に基づく）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
