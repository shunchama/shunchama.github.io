---
layout: default
title: Guava（Google製の汎用ライブラリ）
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 2
date: 2026-11-28
---

{% raw %}
# Guava（Google製の汎用ライブラリ）

Googleが開発する、**コレクション、キャッシュ、文字列処理、ハッシュ、並行処理**などの、汎用ライブラリです。標準ライブラリにない、**実用的なデータ構造**が揃っています。

| 項目 | 内容 |
| --- | --- |
| 座標 | `com.google.guava:guava`（Javaの場合は`-jre`版） |
| 動作確認 | Guava 33.8.0-jre、JDK 21 |
| 用途 | コレクション、キャッシュ、前提条件の検査、文字列の分割・結合、ハッシュ、レート制限 |

## 導入

**Maven**

```xml
<dependency>
  <groupId>com.google.guava</groupId>
  <artifactId>guava</artifactId>
  <version>33.8.0-jre</version>
</dependency>
```

**Gradle**

```groovy
implementation 'com.google.guava:guava:33.8.0-jre'
```

（動作確認したバージョンです。最新のものを確認してください。）

## 1. イミュータブルなコレクション

`List.of`などが登場する前から使われている、**変更できないコレクション**です。**`Immutable*`**は、**型として不変**を表します。

```java
import com.google.common.collect.*;
import java.util.*;

public class ImmutableDemo {
    public static void main(String[] args) {
        ImmutableList<String> list = ImmutableList.of("a", "b", "c");
        ImmutableMap<String, Integer> map = ImmutableMap.of("one", 1, "two", 2);
        ImmutableSet<Integer> set = ImmutableSet.copyOf(Arrays.asList(3, 1, 3, 2));
        System.out.println(list + " " + map + " " + set);

        // Builder：要素が多いとき
        ImmutableMap<String, Integer> big = ImmutableMap.<String, Integer>builder()
            .put("a", 1).put("b", 2).putAll(map).build();
        System.out.println(big);

        // ソート済み
        System.out.println(ImmutableSortedSet.of(5, 1, 3));

        try { list.add("d"); } catch (UnsupportedOperationException e) { System.out.println("変更不可"); }
    }
}
```

**実行結果**

```
[a, b, c] {one=1, two=2} [3, 1, 2]
{a=1, b=2, one=1, two=2}
[1, 3, 5]
変更不可
```

## 2. Multimap：1つのキーに、複数の値

`Map<K, List<V>>`を、手で管理する面倒を、解消します。

```java
import com.google.common.collect.*;

public class MultimapDemo {
    public static void main(String[] args) {
        ListMultimap<String, String> tags = ArrayListMultimap.create();
        tags.put("java", "book");
        tags.put("java", "guide");
        tags.put("c", "book");

        System.out.println(tags.get("java"));          // 空でも null にならない（空のリスト）
        System.out.println(tags.get("rust"));
        System.out.println(tags.size() + " " + tags.keySet());
        System.out.println(tags.asMap());

        // 逆引き
        System.out.println(Multimaps.invertFrom(tags, ArrayListMultimap.<String, String>create()).get("book"));
    }
}
```

**実行結果**

```
[book, guide]
[]
3 [java, c]
{java=[book, guide], c=[book]}
[java, c]
```

## 3. Multiset、BiMap、Table

| クラス | 内容 |
| --- | --- |
| **Multiset** | **要素の出現回数**を数える集合（単語のカウントなど） |
| **BiMap** | **キーと値の、双方向の対応**（値も一意）。`inverse()`で逆引き |
| **Table** | **2つのキー（行・列）**で値を引く。`Map<R, Map<C, V>>`の代わり |

```java
import com.google.common.collect.*;

public class CollectionsDemo {
    public static void main(String[] args) {
        // Multiset：出現回数
        Multiset<String> words = HashMultiset.create();
        for (String w : "a b a c b a".split(" ")) words.add(w);
        System.out.println(words.count("a") + " " + Multisets.copyHighestCountFirst(words));

        // BiMap：双方向
        BiMap<String, Integer> codes = HashBiMap.create();
        codes.put("JP", 81);
        codes.put("US", 1);
        System.out.println(codes.get("JP") + " " + codes.inverse().get(1));

        // Table：行と列
        Table<String, String, Integer> sales = HashBasedTable.create();
        sales.put("2026Q1", "tokyo", 100);
        sales.put("2026Q1", "osaka", 80);
        sales.put("2026Q2", "tokyo", 120);
        System.out.println(sales.get("2026Q1", "osaka"));
        System.out.println(sales.row("2026Q1"));
        System.out.println(sales.column("tokyo"));
    }
}
```

**実行結果**

```
3 [a x 3, b x 2, c]
81 US
80
{tokyo=100, osaka=80}
{2026Q1=100, 2026Q2=120}
```

## 4. Range：範囲を表す

```java
import com.google.common.collect.*;

public class RangeDemo {
    public static void main(String[] args) {
        Range<Integer> r = Range.closedOpen(1, 10);           // [1, 10)
        System.out.println(r + " " + r.contains(10) + " " + r.contains(1));
        System.out.println(Range.atLeast(18) + " " + Range.greaterThan(0));

        // 範囲の演算
        System.out.println(r.intersection(Range.closed(5, 20)));
        System.out.println(r.isConnected(Range.closed(10, 12)));

        // RangeMap：範囲ごとに、値を割り当てる（成績の判定など）
        RangeMap<Integer, String> grade = TreeRangeMap.create();
        grade.put(Range.closedOpen(0, 60), "不可");
        grade.put(Range.closedOpen(60, 80), "良");
        grade.put(Range.closed(80, 100), "優");
        System.out.println(grade.get(55) + " " + grade.get(75) + " " + grade.get(80));
    }
}
```

**実行結果**

```
[1..10) false true
[18..+∞) (0..+∞)
[5..10)
true
不可 良 優
```

## 5. 文字列：Joiner、Splitter、CharMatcher

```java
import com.google.common.base.*;
import java.util.*;

public class StringsDemo {
    public static void main(String[] args) {
        // Joiner：null の扱いを指定できる
        System.out.println(Joiner.on(", ").skipNulls().join("a", null, "b"));
        System.out.println(Joiner.on("&").withKeyValueSeparator("=").join(Map.of("k", "v")));

        // Splitter：空要素の除去や、トリムが簡単
        List<String> parts = Splitter.on(',').trimResults().omitEmptyStrings().splitToList(" a, b ,, c ");
        System.out.println(parts);
        System.out.println(Splitter.on(';').withKeyValueSeparator('=').split("a=1;b=2"));

        // CharMatcher：文字の判定と加工
        System.out.println(CharMatcher.digit().retainFrom("tel: 090-1234-5678"));
        System.out.println(CharMatcher.whitespace().collapseFrom("a   b \t c", ' '));

        // 文字列ユーティリティ
        System.out.println(Strings.padStart("7", 3, '0') + " " + Strings.isNullOrEmpty("") + " " + Strings.repeat("ab", 2));
        System.out.println(CaseFormat.LOWER_CAMEL.to(CaseFormat.UPPER_UNDERSCORE, "userName"));
    }
}
```

**実行結果**

```
a, b
k=v
[a, b, c]
{a=1, b=2}
09012345678
a b c
007 true abab
USER_NAME
```

## 6. 前提条件の検査（Preconditions）

```java
import com.google.common.base.Preconditions;

public class PreconditionsDemo {
    static void register(String name, int age) {
        Preconditions.checkNotNull(name, "name は必須");
        Preconditions.checkArgument(age >= 0, "age は0以上: %s", age);
        Preconditions.checkState(!name.isBlank(), "名前が空");
    }

    public static void main(String[] args) {
        try { register("taro", -1); } catch (IllegalArgumentException e) { System.out.println(e.getMessage()); }
        try { register(null, 1); } catch (NullPointerException e) { System.out.println(e.getMessage()); }
    }
}
```

**実行結果**

```
age は0以上: -1
name は必須
```

（標準の`Objects.requireNonNull`でも、同様のことができます。）

## 7. キャッシュ（Cache）

**Guava Cache**は、**サイズ上限、有効期限、自動読み込み**ができます。**新しいコードには、[Caffeine](./caffeine.html)**（後継として設計された、高性能なキャッシュ）が推奨されます。

```java
import com.google.common.cache.*;
import java.util.concurrent.TimeUnit;

public class CacheDemo {
    static int loads = 0;

    public static void main(String[] args) throws Exception {
        LoadingCache<String, String> cache = CacheBuilder.newBuilder()
            .maximumSize(100)
            .expireAfterWrite(10, TimeUnit.MINUTES)
            .recordStats()
            .build(new CacheLoader<>() {
                @Override public String load(String key) { loads++; return key.toUpperCase(); }   // なければ、読み込む
            });

        System.out.println(cache.get("a") + cache.get("a") + cache.get("b"));
        System.out.println("読み込み回数: " + loads + " / " + cache.stats().hitCount() + "ヒット");
    }
}
```

**実行結果**

```
AAB
読み込み回数: 2 / 1ヒット
```

## 8. ハッシュ（Hashing）

```java
import com.google.common.hash.*;
import java.nio.charset.StandardCharsets;

public class HashingDemo {
    public static void main(String[] args) {
        System.out.println(Hashing.sha256().hashString("hello", StandardCharsets.UTF_8));
        System.out.println(Hashing.murmur3_32_fixed().hashString("hello", StandardCharsets.UTF_8));

        // ブルームフィルタ：「たぶん含まれる／確実に含まれない」を、少ないメモリで判定する
        BloomFilter<String> bf = BloomFilter.create(Funnels.stringFunnel(StandardCharsets.UTF_8), 1000, 0.01);
        bf.put("apple");
        System.out.println(bf.mightContain("apple") + " " + bf.mightContain("zzz"));
    }
}
```

**実行結果**

```
2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824
47fa8b24
true false
```

## 9. その他の便利なクラス

| クラス | 内容 |
| --- | --- |
| `Stopwatch` | 時間の計測 |
| `RateLimiter` | **処理の頻度を制限**する（トークンバケット） |
| `Lists.partition(list, n)` | リストを、`n`個ずつに**分割** |
| `Sets.intersection` / `union` / `difference` | **集合演算**のビュー |
| `Maps.uniqueIndex` | リストから、キーでの`Map`を作る |
| `Iterables` / `FluentIterable` | イテレータの操作 |
| `Ordering` | 複雑な比較（現在は、`Comparator`で足りる場合が多い） |
| `MoreExecutors` / `Futures` | 並行処理の補助（`ListenableFuture`） |
| `EventBus` | 簡易なイベントバス（現在は、非推奨寄り） |
| `Optional`、`Function` | **Java 8以降は、標準のものを使う** |

```java
import com.google.common.collect.*;
import java.util.*;

public class MoreDemo {
    public static void main(String[] args) {
        System.out.println(Lists.partition(List.of(1, 2, 3, 4, 5), 2));
        System.out.println(Sets.intersection(Set.of(1, 2, 3), Set.of(2, 3, 4)));
        System.out.println(Sets.difference(ImmutableSet.of(1, 2, 3), ImmutableSet.of(2)));
        System.out.println(Maps.uniqueIndex(List.of("apple", "kiwi"), s -> s.charAt(0)));
        System.out.println(Lists.reverse(List.of(1, 2, 3)));
        System.out.println(Lists.cartesianProduct(List.of(1, 2), List.of(10, 20)));
    }
}
```

**実行結果**

```
[[1, 2], [3, 4], [5]]
[2, 3]
[1, 3]
{a=apple, k=kiwi}
[3, 2, 1]
[[1, 10], [1, 20], [2, 10], [2, 20]]
```

## 使いどころの指針

- **Java標準で足りるものは、標準を使う**（`List.of`、`Optional`、Stream）。
- **標準にないデータ構造**（`Multimap`、`BiMap`、`Table`、`Range`、`Multiset`）が、Guavaの強み。
- **キャッシュは、Caffeine**を検討する。
- Guavaの`@Beta`付きのAPIは、**変更される可能性**がある。
- 依存関係が増える点は、考慮する（Androidでは、サイズも気にする）。

公式：<https://github.com/google/guava>（リンクは記憶に基づく）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
