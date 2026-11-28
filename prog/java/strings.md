---
layout: default
title: 文字列
parent: Java：基礎
grand_parent: Java
nav_order: 4
date: 2026-11-28
---

{% raw %}
# 文字列

`String`は、**変更できない（イミュータブル）**オブジェクトです。メソッドは、新しい文字列を返します。

## 主なメソッド

| メソッド | 内容 |
| --- | --- |
| `length()` | 文字数 |
| `charAt(i)` | `i`番目の文字 |
| `substring(a, b)` | `a`以上`b`未満の部分文字列 |
| `indexOf(s)` / `lastIndexOf(s)` | 位置（なければ`-1`） |
| `contains(s)` / `startsWith(s)` / `endsWith(s)` | 判定 |
| `equals(s)` / `equalsIgnoreCase(s)` | **内容の比較** |
| `compareTo(s)` | 辞書順の比較 |
| `toUpperCase()` / `toLowerCase()` | 大文字／小文字 |
| `trim()` / `strip()` | 前後の空白を除く（`strip`はUnicode対応） |
| `replace(a, b)` | 置換 |
| `split(regex)` | 分割 |
| `isEmpty()` / `isBlank()` | 空か／空白のみか |
| `repeat(n)` | `n`回繰り返す |
| `String.join(sep, ...)` | 連結 |

```java
import java.util.Arrays;

public class StringDemo {
    public static void main(String[] args) {
        String s = "Hello, Java";
        System.out.println(s.length() + " " + s.charAt(0));
        System.out.println(s.substring(7) + " " + s.substring(0, 5));
        System.out.println(s.indexOf("Java") + " " + s.contains("Hello"));
        System.out.println(s.toUpperCase() + " " + s.replace("Java", "World"));
        System.out.println(Arrays.toString("a,b,c".split(",")));
        System.out.println(String.join("-", "2026", "11", "28"));
        System.out.println("ab".repeat(3));
        System.out.println("  text  ".strip() + "|");
    }
}
```

**実行結果**

```
11 H
Java Hello
7 true
HELLO, JAVA Hello, World
[a, b, c]
2026-11-28
ababab
text|
```

## `==`と`equals`

`==`は**参照が同じか**、`equals`は**内容が同じか**を比べます。**文字列の比較には`equals`**を使います。

```java
public class StringEq {
    public static void main(String[] args) {
        String a = "abc";
        String b = new String("abc");
        System.out.println(a == b);          // false（別のオブジェクト）
        System.out.println(a.equals(b));     // true
        System.out.println("abc".equals(a)); // 定数を左に書くと、a が null でも安全
    }
}
```

**実行結果**

```
false
true
true
```

## `StringBuilder`

文字列を、ループで何度も連結するときは、`+`ではなく`StringBuilder`が効率的です（`+`は、毎回新しい文字列を作る）。

```java
public class Builder {
    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= 5; i++) {
            sb.append(i);
            if (i < 5) sb.append(",");
        }
        System.out.println(sb);                       // 1,2,3,4,5
        System.out.println(sb.reverse());             // 5,4,3,2,1
        sb.insert(0, "[").append("]");
        System.out.println(sb);
    }
}
```

**実行結果**

```
1,2,3,4,5
5,4,3,2,1
[5,4,3,2,1]
```

## 書式付き文字列

```java
public class Format {
    public static void main(String[] args) {
        System.out.printf("%d %5d %-5d| %05d%n", 42, 42, 42, 42);
        System.out.printf("%.2f %8.3f%n", 3.14159, 3.14159);
        System.out.printf("%s さんは %d 歳%n", "太郎", 20);
        System.out.printf("%,d円%n", 1234567);        // 3桁区切り
        System.out.println(String.format("%x %o %b", 255, 8, true));
    }
}
```

**実行結果**

```
42    42 42   | 00042
3.14    3.142
太郎 さんは 20 歳
1,234,567円
ff 10 true
```

## テキストブロック（Java 15以降）

複数行の文字列を、`"""`で書けます。

```java
public class TextBlock {
    public static void main(String[] args) {
        String json = """
            {
              "name": "Taro",
              "age": 20
            }
            """;
        System.out.print(json);
    }
}
```

**実行結果**

```
{
  "name": "Taro",
  "age": 20
}
```

## 文字列と数値

```java
public class Convert {
    public static void main(String[] args) {
        int n = Integer.parseInt("123");
        double d = Double.parseDouble("3.14");
        String s = String.valueOf(n) + "/" + d;
        System.out.println(s);
        try {
            Integer.parseInt("abc");
        } catch (NumberFormatException e) {
            System.out.println("変換できない: " + e.getMessage());
        }
    }
}
```

**実行結果**

```
123/3.14
変換できない: For input string: "abc"
```

## 正規表現

```java
import java.util.regex.*;

public class Regex {
    public static void main(String[] args) {
        System.out.println("abc123".matches("[a-z]+\\d+"));        // true

        Matcher m = Pattern.compile("(\\d{4})-(\\d{2})-(\\d{2})").matcher("日付は2026-11-28です");
        if (m.find()) {
            System.out.println(m.group(1) + "年" + m.group(2) + "月" + m.group(3) + "日");
        }
        System.out.println("a1b22c333".replaceAll("\\d+", "#"));
    }
}
```

**実行結果**

```
true
2026年11月28日
a#b#c#
```

## 日本語と文字数

`String`はUTF-16で、**ほとんどの日本語は1文字で`length()`が1**です。ただし、絵文字などの**サロゲートペア**は、2になります。`codePointCount`で、実際の文字数を数えられます。

```java
public class Unicode {
    public static void main(String[] args) {
        String s = "日本語😀";
        System.out.println(s.length());                         // 5（絵文字は2つ分）
        System.out.println(s.codePointCount(0, s.length()));    // 4
    }
}
```

**実行結果**

```
5
4
```
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
