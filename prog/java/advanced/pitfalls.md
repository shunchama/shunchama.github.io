---
layout: default
title: 文字列・数値・日時の落とし穴
parent: Java：中上級テクニック
grand_parent: Java
nav_order: 9
date: 2026-11-28
---

{% raw %}
# 文字列・数値・日時の落とし穴

**実務で繰り返し起きる、バグの原因**を、まとめます。

## 1. 文字コードとロケール

`String.format`、`toUpperCase`、`new String(bytes)`などは、**既定のロケールや文字コードに依存する**場合があります。**常に明示する**のが安全です。

```java
import java.nio.charset.StandardCharsets;
import java.util.*;

public class Locales {
    public static void main(String[] args) {
        // ロケールに依存する変換：トルコ語では "I" の小文字は "ı"（点なしのi）
        System.out.println("TITLE".toLowerCase(Locale.ROOT));
        System.out.println("TITLE".toLowerCase(Locale.forLanguageTag("tr")));

        // 数値の書式も、ロケールで変わる
        System.out.println(String.format(Locale.US, "%,.2f", 1234567.891));
        System.out.println(String.format(Locale.GERMANY, "%,.2f", 1234567.891));
        System.out.println(String.format(Locale.JAPAN, "%,.2f", 1234567.891));

        // 文字コードを、明示する
        byte[] bytes = "日本語".getBytes(StandardCharsets.UTF_8);
        System.out.println(bytes.length + "バイト");
        System.out.println(new String(bytes, StandardCharsets.UTF_8));
        System.out.println(new String(bytes, StandardCharsets.ISO_8859_1).length() + " 文字（文字化け）");
    }
}
```

**実行結果**

```
title
tıtle
1,234,567.89
1.234.567,89
1,234,567.89
9バイト
日本語
9 文字（文字化け）
```

## 2. Unicodeの正規化

**見た目が同じでも、内部のコードが違う文字列**があります（「が」は、1文字、または「か」+濁点の2文字）。**`equals`で比較すると、一致しません**。

```java
import java.text.Normalizer;

public class NormalizeDemo {
    public static void main(String[] args) {
        String a = "が";            // が（1文字：合成済み）
        String b = "が";      // か + 濁点（結合文字）
        System.out.println(a + " " + b + " 見た目は同じ");
        System.out.println("equals: " + a.equals(b) + " / 長さ: " + a.length() + "," + b.length());

        String na = Normalizer.normalize(a, Normalizer.Form.NFC);
        String nb = Normalizer.normalize(b, Normalizer.Form.NFC);
        System.out.println("NFC正規化後: " + na.equals(nb));
    }
}
```

**実行結果**

```
が が 見た目は同じ
equals: false / 長さ: 1,2
NFC正規化後: true
```

**ユーザーの入力や、ファイル名（macOSはNFD）を比較する**ときは、**正規化（NFC）**してから比べます。

## 3. 浮動小数点数と`BigDecimal`

```java
import java.math.*;

public class Numbers {
    public static void main(String[] args) {
        System.out.println(0.1 + 0.2 == 0.3);                          // false
        System.out.println(Math.abs(0.1 + 0.2 - 0.3) < 1e-9);          // 誤差を許す比較

        // BigDecimal は、文字列から作る（double から作ると、誤差を引き継ぐ）
        System.out.println(new BigDecimal(0.1));
        System.out.println(new BigDecimal("0.1"));
        System.out.println(BigDecimal.valueOf(0.1));                   // valueOf は、Double.toString 経由で、きれいになる

        // 丸めモードを指定する（除算は、割り切れないと例外になるため、必須）
        BigDecimal x = new BigDecimal("10"), y = new BigDecimal("3");
        System.out.println(x.divide(y, 4, RoundingMode.HALF_UP));
        try { x.divide(y); } catch (ArithmeticException e) { System.out.println("例外: " + e.getMessage()); }

        // equals は、スケール（桁数）も比較する。値の比較は compareTo
        System.out.println(new BigDecimal("2.0").equals(new BigDecimal("2.00")));
        System.out.println(new BigDecimal("2.0").compareTo(new BigDecimal("2.00")) == 0);

        // 四捨五入のモード
        System.out.println(Math.round(2.5) + " " + Math.round(-2.5) + " " + Math.rint(2.5));       // 3 -2 2.0（銀行丸め）
        System.out.println(new BigDecimal("2.5").setScale(0, RoundingMode.HALF_EVEN));
    }
}
```

**実行結果**

```
false
true
0.1000000000000000055511151231257827021181583404541015625
0.1
0.1
3.3333
例外: Non-terminating decimal expansion; no exact representable decimal result.
false
true
3 -2 2.0
2
```

**お金の金額**は、**`BigDecimal`**、または、**最小単位の整数（円、セント）の`long`**で持ちます。

## 4. 整数の落とし穴

```java
public class IntPitfalls {
    public static void main(String[] args) {
        // 1) オーバーフロー：中間の計算で溢れる
        int a = 100_000, b = 100_000;
        System.out.println(a * b);                      // 1410065408（溢れた）
        System.out.println((long) a * b);               // 10000000000（キャストしてから、掛ける）

        // 2) Math.abs(Integer.MIN_VALUE) は、負のまま
        System.out.println(Math.abs(Integer.MIN_VALUE));

        // 3) 平均の計算：(a + b) / 2 は溢れる
        int x = Integer.MAX_VALUE, y = Integer.MAX_VALUE - 2;
        System.out.println((x + y) / 2);                // 負になる
        System.out.println((x + y) >>> 1);              // 符号なしシフトで、正しく計算できる
        System.out.println(Math.floorDiv(-7, 2) + " " + (-7 / 2));    // 切り捨ての向きの違い

        // 4) 溢れを例外にする
        try { Math.multiplyExact(a, b); } catch (ArithmeticException e) { System.out.println("例外: " + e.getMessage()); }

        // 5) char の計算は、int になる
        char c = 'a';
        System.out.println(c + 1);                      // 98
        System.out.println((char) (c + 1));             // b
    }
}
```

**実行結果**

```
1410065408
10000000000
-2147483648
-2
2147483646
-4 -3
例外: integer overflow
98
b
```

## 5. 日時：タイムゾーンと夏時間

**日時のバグは、タイムゾーンとの混同が、原因**であることが、大半です。

| 型 | 内容 | 使いどころ |
| --- | --- | --- |
| `Instant` | **時刻の一点**（UTC）。タイムゾーンなし | **保存、比較、ログ** |
| `LocalDate` / `LocalDateTime` | **タイムゾーンなし**の日付・日時 | 誕生日、営業日など、**現地の暦** |
| `ZonedDateTime` | **タイムゾーン付き** | 予定、ユーザーに見せる日時 |
| `OffsetDateTime` | UTCからの差（+09:00）付き | API、DB |

```java
import java.time.*;
import java.time.format.DateTimeFormatter;

public class TimeZones {
    public static void main(String[] args) {
        // 同じ「時刻の一点」が、場所によって違う表示になる
        Instant now = Instant.parse("2026-11-28T00:00:00Z");
        System.out.println(now.atZone(ZoneId.of("Asia/Tokyo")));
        System.out.println(now.atZone(ZoneId.of("America/New_York")));

        // 夏時間：米国の夏時間の開始日（2026-03-08）は、1日が23時間になる
        ZoneId ny = ZoneId.of("America/New_York");
        ZonedDateTime start = ZonedDateTime.of(2026, 3, 8, 0, 0, 0, 0, ny);
        System.out.println("24時間後: " + start.plusHours(24));       // 時間の加算（01:00 になる）
        System.out.println("1日後:   " + start.plusDays(1));         // 暦の加算（00:00 のまま）
        System.out.println(Duration.between(start, start.plusDays(1)).toHours() + "時間");

        // 月末の加算
        System.out.println(LocalDate.of(2026, 1, 31).plusMonths(1));  // 2026-02-28

        // 曜日と、週の始まり
        System.out.println(LocalDate.of(2026, 11, 28).getDayOfWeek());
        System.out.println(DateTimeFormatter.ofPattern("yyyy年M月d日(E)", java.util.Locale.JAPAN).format(LocalDate.of(2026, 11, 28)));
    }
}
```

**実行結果**

```
2026-11-28T09:00+09:00[Asia/Tokyo]
2026-11-27T19:00-05:00[America/New_York]
24時間後: 2026-03-09T01:00-04:00[America/New_York]
1日後:   2026-03-09T00:00-04:00[America/New_York]
23時間
2026-02-28
SATURDAY
2026年11月28日(土)
```

**指針**

- **保存・通信・比較は、UTC（`Instant`）**。**表示のときだけ、タイムゾーンを変換**する。
- **`LocalDateTime`を、タイムゾーンなしで、時刻の一点として保存しない**（いつなのか、分からなくなる）。
- **テストの再現性のために、`Clock`を注入**する（`Clock.fixed(...)`）。`LocalDate.now()`を、あちこちで呼ばない。

```java
import java.time.*;

public class ClockDemo {
    static boolean isExpired(LocalDate expiry, Clock clock) {
        return LocalDate.now(clock).isAfter(expiry);              // 現在時刻を、外から渡す
    }

    public static void main(String[] args) {
        Clock fixed = Clock.fixed(Instant.parse("2026-12-01T00:00:00Z"), ZoneId.of("UTC"));
        System.out.println(isExpired(LocalDate.of(2026, 11, 30), fixed));
        System.out.println(isExpired(LocalDate.of(2026, 12, 31), fixed));
    }
}
```

**実行結果**

```
true
false
```

## 6. コレクションの落とし穴

```java
import java.util.*;

public class CollectionPitfalls {
    public static void main(String[] args) {
        // 1) ループ中の削除：ConcurrentModificationException
        List<Integer> list = new ArrayList<>(List.of(1, 2, 3, 4));
        try {
            for (Integer n : list) if (n % 2 == 0) list.remove(n);
        } catch (ConcurrentModificationException e) {
            System.out.println("例外: ConcurrentModificationException");
        }
        list.removeIf(n -> n % 2 == 0);            // 正しい方法
        System.out.println(list);

        // 2) List<Integer>.remove(int) と remove(Object) の違い
        List<Integer> l2 = new ArrayList<>(List.of(10, 20, 30));
        l2.remove(1);                               // 添字 1 の要素を削除
        l2.remove(Integer.valueOf(10));             // 値 10 を削除
        System.out.println(l2);

        // 3) Arrays.asList は、固定長
        List<String> fixed = Arrays.asList("a", "b");
        fixed.set(0, "x");                          // 置き換えは、できる
        try { fixed.add("c"); } catch (UnsupportedOperationException e) { System.out.println("追加は、できない"); }

        // 4) subList は、元のリストのビュー
        List<Integer> base = new ArrayList<>(List.of(1, 2, 3, 4, 5));
        List<Integer> sub = base.subList(1, 3);
        sub.set(0, 99);
        System.out.println(base);                   // 元のリストも、変わる

        // 5) HashMap のキーを、後から変更すると、見つからなくなる
        Map<List<Integer>, String> m = new HashMap<>();
        List<Integer> key = new ArrayList<>(List.of(1));
        m.put(key, "v");
        key.add(2);
        System.out.println(m.get(key) + " " + m.containsKey(List.of(1)));
    }
}
```

**実行結果**

```
例外: ConcurrentModificationException
[1, 3]
[30]
追加は、できない
[1, 99, 3, 4, 5]
null false
```

**可変オブジェクトを、`HashMap`のキーや、`HashSet`の要素にしない**（`hashCode`が変わると、探せなくなる）。

## 7. 文字列の落とし穴

```java
public class StringPitfalls {
    public static void main(String[] args) {
        // 1) split の末尾の空文字は、捨てられる
        System.out.println("a,b,,".split(",").length + " " + "a,b,,".split(",", -1).length);

        // 2) split の引数は、正規表現
        System.out.println("a.b.c".split(".").length + " " + "a.b.c".split("\\.").length);

        // 3) replace と replaceAll：replaceAll は、正規表現
        System.out.println("a.b".replace(".", "-") + " " + "a.b".replaceAll(".", "-"));

        // 4) 文字列の switch は、equals（大文字小文字を区別する）
        // 5) substring の範囲外：StringIndexOutOfBoundsException
        // 6) null との連結は "null" になる
        String s = null;
        System.out.println("値: " + s);

        // 7) String.valueOf(char[]) と、Object の違い
        char[] cs = {'a', 'b'};
        System.out.println(String.valueOf(cs));
    }
}
```

**実行結果**

```
2 4
0 3
a-b ---
値: null
ab
```

## 8. その他の、よくある落とし穴

| 落とし穴 | 対策 |
| --- | --- |
| `==`で文字列、`Integer`を比較 | **`equals`**を使う |
| `equals`だけ上書きして、`hashCode`は上書きしない | **必ずセットで**（`record`を使う） |
| **`null`チェックの漏れ** | `Objects.requireNonNull`、`Optional`、アノテーション（`@Nullable`）と、静的解析 |
| **`finally`の中での`return`** | 例外を握りつぶす。**書かない** |
| **`catch (Exception e) {}`**（空） | **握りつぶさない**。最低限ログに出す |
| **リソースを閉じ忘れる** | `try-with-resources` |
| **`Thread.sleep`で、同期の代わりにする** | `CountDownLatch`、`Future`などを使う |
| **`SimpleDateFormat`を、複数スレッドで共有** | スレッドセーフでない。**`DateTimeFormatter`**（スレッドセーフ）を使う |
| **`Random`を共有して、性能が落ちる** | `ThreadLocalRandom.current()` |
| **`static`な、可変の状態** | テストしにくく、スレッドセーフでない。DIで渡す |
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
