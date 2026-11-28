---
layout: default
title: 標準ライブラリ早見表
parent: Java：基礎
grand_parent: Java
nav_order: 14
date: 2026-11-28
---

{% raw %}
# 標準ライブラリ早見表

## 主なパッケージ

| パッケージ | 内容 |
| --- | --- |
| `java.lang` | `String`、`Math`、`Integer`、`Thread`、例外など（**importなしで使える**） |
| `java.util` | コレクション、`Optional`、`Random`、`Scanner`、`Objects` |
| `java.util.stream` | Stream API |
| `java.util.function` | 関数型インターフェース |
| `java.util.concurrent` | 並行処理（`ExecutorService`など） |
| `java.time` | **日付と時刻**（`LocalDate`など） |
| `java.io` / `java.nio.file` | ファイル入出力 |
| `java.net.http` | HTTPクライアント |
| `java.math` | `BigDecimal`、`BigInteger` |
| `java.text` | 数値や日付の書式 |

## `Math`と`Objects`

```java
import java.util.*;

public class MathDemo {
    public static void main(String[] args) {
        System.out.println(Math.max(3, 8) + " " + Math.min(3, 8) + " " + Math.abs(-5));
        System.out.println(Math.pow(2, 10) + " " + Math.sqrt(2));
        System.out.println(Math.floor(2.7) + " " + Math.ceil(2.1) + " " + Math.round(2.5));
        System.out.println(Math.floorMod(-7, 3));            // 常に非負になる剰余：2
        System.out.println(Objects.equals(null, null) + " " + Objects.requireNonNullElse(null, "既定値"));

        Random r = new Random(42);                            // シードを固定すると、再現できる
        System.out.println(r.nextInt(100) + " " + r.nextInt(100));
    }
}
```

**実行結果**

```
8 3 5
1024.0 1.4142135623730951
2.0 3.0 3
2
true 既定値
30 63
```

## 日付と時刻（`java.time`）

古い`Date`や`Calendar`は使わず、**`java.time`**を使います。**イミュータブル**で、スレッドセーフです。

```java
import java.time.*;
import java.time.format.DateTimeFormatter;
import java.time.temporal.ChronoUnit;

public class TimeDemo {
    public static void main(String[] args) {
        LocalDate d = LocalDate.of(2026, 11, 28);
        System.out.println(d + " " + d.getDayOfWeek() + " " + d.isLeapYear());
        System.out.println(d.plusDays(10) + " " + d.minusMonths(1) + " " + d.withDayOfMonth(1));

        LocalDate newYear = LocalDate.of(2027, 1, 1);
        System.out.println(ChronoUnit.DAYS.between(d, newYear) + "日後");
        System.out.println(Period.between(d, newYear));

        LocalDateTime dt = LocalDateTime.of(2026, 11, 28, 9, 30);
        DateTimeFormatter f = DateTimeFormatter.ofPattern("yyyy/MM/dd HH:mm");
        System.out.println(dt.format(f));
        System.out.println(LocalDateTime.parse("2026/12/01 18:00", f));

        ZonedDateTime tokyo = ZonedDateTime.of(dt, ZoneId.of("Asia/Tokyo"));
        System.out.println(tokyo.withZoneSameInstant(ZoneId.of("UTC")));

        Duration dur = Duration.ofMinutes(135);
        System.out.println(dur + " " + dur.toHours() + "時間" + dur.toMinutesPart() + "分");
    }
}
```

**実行結果**

```
2026-11-28 SATURDAY false
2026-12-08 2026-10-28 2026-11-01
34日後
P1M4D
2026/11/28 09:30
2026-12-01T18:00
2026-11-28T00:30Z[UTC]
PT2H15M 2時間15分
```

| クラス | 内容 |
| --- | --- |
| `LocalDate` | 日付（タイムゾーンなし） |
| `LocalTime` | 時刻 |
| `LocalDateTime` | 日付と時刻 |
| `ZonedDateTime` | タイムゾーン付きの日時 |
| `Instant` | 時刻の一点（UTC基準） |
| `Duration` / `Period` | 時間の長さ／日付の差 |
| `DateTimeFormatter` | 書式の変換 |

## HTTPクライアント（Java 11以降）

```java
import java.net.URI;
import java.net.http.*;

public class Http {
    public static void main(String[] args) throws Exception {
        HttpClient client = HttpClient.newHttpClient();
        HttpRequest req = HttpRequest.newBuilder(URI.create("https://example.com/")).build();
        HttpResponse<String> res = client.send(req, HttpResponse.BodyHandlers.ofString());
        System.out.println(res.statusCode());
        System.out.println(res.body().length());
    }
}
```

## `BigInteger`

`long`に収まらない大きな整数を扱えます。

```java
import java.math.BigInteger;

public class BigDemo {
    public static void main(String[] args) {
        BigInteger f = BigInteger.ONE;
        for (int i = 2; i <= 30; i++) f = f.multiply(BigInteger.valueOf(i));
        System.out.println("30! = " + f);
        System.out.println(f.bitLength() + "bit");
    }
}
```

**実行結果**

```
30! = 265252859812191058636308480000000
108bit
```

## よく使うユーティリティ

| メソッド | 内容 |
| --- | --- |
| `List.of(...)` / `Set.of(...)` / `Map.of(...)` | 変更できないコレクションを作る |
| `Arrays.asList` / `Arrays.stream` | 配列をリスト／Streamに |
| `Collections.unmodifiableList` | 変更できないビュー |
| `Objects.requireNonNull(x)` | `null`なら例外 |
| `String.valueOf` / `Integer.parseInt` | 型の変換 |
| `System.currentTimeMillis()` / `System.nanoTime()` | 時間の計測 |
| `System.getenv("PATH")` | 環境変数 |
| `Runtime.getRuntime().availableProcessors()` | CPUの数 |

## 公式ドキュメント

- Java SE API Documentation（Oracle）：<https://docs.oracle.com/en/java/javase/21/docs/api/>
- The Java Tutorials：<https://docs.oracle.com/javase/tutorial/>

（リンクは記憶に基づくもので、接続確認はしていません。）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
