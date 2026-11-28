---
layout: default
title: Stream・Collectorの上級テクニック
parent: Java：中上級テクニック
grand_parent: Java
nav_order: 1
date: 2026-11-28
---

{% raw %}
# Stream・Collectorの上級テクニック

基本は[ジェネリクス・ラムダ・Stream](../lambda-stream.html)で扱っています。ここでは、**実務で効く、集計・変換のテクニック**を紹介します。

## 1. `groupingBy`と下流のCollector

**グループ化した後の、各グループに対する処理**を、**下流（downstream）のCollector**で指定します。

```java
import java.util.*;
import java.util.stream.*;

public class Grouping {
    record Order(String customer, String category, int amount) {}

    // println は、オーバーロードが多く、型推論が難しくなる場合がある。Object を受ける補助メソッドで回避する
    static void show(Object o) { System.out.println(o); }

    public static void main(String[] args) {
        List<Order> orders = List.of(
            new Order("A", "book", 1200), new Order("A", "food", 800),
            new Order("B", "book", 3000), new Order("B", "book", 500),
            new Order("C", "food", 400),  new Order("A", "book", 700));

        // 顧客ごとの合計（TreeMap で順序を固定）
        show(orders.stream().collect(
            Collectors.groupingBy(Order::customer, TreeMap::new, Collectors.summingInt(Order::amount))));

        // カテゴリごとの件数
        show(orders.stream().collect(
            Collectors.groupingBy(Order::category, TreeMap::new, Collectors.counting())));

        // 2段階のグループ化：顧客 → カテゴリ → 合計
        show(orders.stream().collect(
            Collectors.groupingBy(Order::customer, TreeMap::new,
                Collectors.groupingBy(Order::category, TreeMap::new, Collectors.summingInt(Order::amount)))));

        // グループごとの最大値（Optional になる）
        Map<String, Optional<Order>> maxByCat = orders.stream().collect(
            Collectors.groupingBy(Order::category, TreeMap::new,
                Collectors.maxBy(Comparator.comparingInt(Order::amount))));
        maxByCat.forEach((k, v) -> System.out.println(k + " の最高額: " + v.get().amount()));

        // グループごとに、値を加工して集める
        show(orders.stream().collect(
            Collectors.groupingBy(Order::customer, TreeMap::new,
                Collectors.mapping(Order::category, Collectors.toCollection(TreeSet::new)))));

        // 統計情報をまとめて取得
        IntSummaryStatistics st = orders.stream().collect(Collectors.summarizingInt(Order::amount));
        System.out.println(st.getMin() + " " + st.getMax() + " " + st.getAverage() + " " + st.getSum());
    }
}
```

**実行結果**

```
{A=2700, B=3500, C=400}
{book=4, food=2}
{A={book=1900, food=800}, B={book=3500}, C={food=400}}
book の最高額: 3000
food の最高額: 800
{A=[book, food], B=[book], C=[food]}
400 3000 1100.0 6600
```

## 2. `partitioningBy`：二分割

条件で、**真と偽の2つのグループ**に分けます（キーが、必ず両方ある）。

```java
import java.util.*;
import java.util.stream.*;

public class Partition {
    public static void main(String[] args) {
        List<Integer> nums = IntStream.rangeClosed(1, 10).boxed().toList();

        Map<Boolean, List<Integer>> parts = nums.stream().collect(Collectors.partitioningBy(n -> n % 2 == 0));
        System.out.println("偶数: " + parts.get(true) + " 奇数: " + parts.get(false));

        Map<Boolean, Long> counts = nums.stream().collect(Collectors.partitioningBy(n -> n > 7, Collectors.counting()));
        System.out.println(counts);
    }
}
```

**実行結果**

```
偶数: [2, 4, 6, 8, 10] 奇数: [1, 3, 5, 7, 9]
{false=7, true=3}
```

## 3. `teeing`：1回の走査で、2つの集計（Java 12以降）

**同じStreamを、2通りに集計して、結果を合成**します（Streamは、1回しか使えないため便利）。

```java
import java.util.*;
import java.util.stream.*;

public class Teeing {
    record Stat(long count, double average) {}

    public static void main(String[] args) {
        Stat s = Stream.of(10, 20, 30, 40).collect(Collectors.teeing(
            Collectors.counting(),
            Collectors.averagingInt(Integer::intValue),
            Stat::new));
        System.out.println(s);

        // 最小と最大を、同時に求める
        var minMax = Stream.of(5, 3, 9, 1).collect(Collectors.teeing(
            Collectors.minBy(Integer::compare), Collectors.maxBy(Integer::compare),
            (min, max) -> min.get() + "〜" + max.get()));
        System.out.println(minMax);
    }
}
```

**実行結果**

```
Stat[count=4, average=25.0]
1〜9
```

## 4. `toMap`：キーの重複と、順序

`toMap`は、**キーが重複すると、例外**になります。**マージ関数**を指定します。

```java
import java.util.*;
import java.util.function.Function;
import java.util.stream.*;

public class ToMap {
    public static void main(String[] args) {
        List<String> words = List.of("apple", "avocado", "banana", "blueberry", "cherry");

        // 頭文字 → 単語を連結（キーの重複は、マージ関数で解決）
        Map<Character, String> byInitial = words.stream().collect(
            Collectors.toMap(w -> w.charAt(0), Function.identity(), (a, b) -> a + "," + b, TreeMap::new));
        System.out.println(byInitial);

        // 重複のキーでマージ関数がないと、IllegalStateException
        try {
            words.stream().collect(Collectors.toMap(w -> w.charAt(0), w -> w));
        } catch (IllegalStateException e) {
            System.out.println("例外: " + e.getMessage());
        }
    }
}
```

**実行結果**

```
{a=apple,avocado, b=banana,blueberry, c=cherry}
例外: Duplicate key a (attempted merging values apple and avocado)
```

## 5. `flatMap`と`mapMulti`

| 操作 | 内容 |
| --- | --- |
| `flatMap` | 1つの要素を、**Stream**に展開して、平らにつなぐ |
| `mapMulti`（Java 16以降） | 1つの要素から、**0個以上の要素を、コールバックで出力**する。**小さなStreamの生成を避けられる** |

```java
import java.util.*;
import java.util.stream.*;

public class FlatMap {
    public static void main(String[] args) {
        List<List<Integer>> nested = List.of(List.of(1, 2), List.of(3), List.of(), List.of(4, 5, 6));
        System.out.println(nested.stream().flatMap(List::stream).toList());

        // 文の単語を展開
        List<String> lines = List.of("a b c", "d e");
        System.out.println(lines.stream().flatMap(l -> Arrays.stream(l.split(" "))).collect(Collectors.joining("|")));

        // mapMulti：偶数のときだけ、2倍して出力する
        System.out.println(Stream.of(1, 2, 3, 4).<Integer>mapMulti((n, sink) -> {
            if (n % 2 == 0) sink.accept(n * 2);
        }).toList());
    }
}
```

**実行結果**

```
[1, 2, 3, 4, 5, 6]
a|b|c|d|e
[4, 8]
```

## 6. `takeWhile`、`dropWhile`、`iterate`

```java
import java.util.stream.*;

public class WhileOps {
    public static void main(String[] args) {
        System.out.println(Stream.of(1, 2, 3, 10, 4, 5).takeWhile(n -> n < 5).toList());   // 条件を満たす間だけ
        System.out.println(Stream.of(1, 2, 3, 10, 4, 5).dropWhile(n -> n < 5).toList());   // 満たす間は捨てる

        // 無限の列を、終了条件つきで生成（フィボナッチ数列の、最初の10項）
        System.out.println(Stream.iterate(new long[]{0, 1}, f -> new long[]{f[1], f[0] + f[1]})
            .limit(10).map(f -> f[0]).toList());

        // 終了条件つきの iterate
        System.out.println(Stream.iterate(1, n -> n < 200, n -> n * 3).toList());
    }
}
```

**実行結果**

```
[1, 2, 3]
[10, 4, 5]
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
[1, 3, 9, 27, 81]
```

## 7. 独自のCollector

`Collector.of`で、**集約のロジックを、再利用できる部品**にできます。

```java
import java.util.*;
import java.util.stream.*;

public class CustomCollector {

    // 文字列を、カンマ区切りにして、[ ] で囲む Collector
    static Collector<String, StringJoiner, String> bracketJoin() {
        return Collector.of(
            () -> new StringJoiner(", ", "[", "]"),     // supplier：蓄積用のコンテナ
            StringJoiner::add,                           // accumulator：要素の追加
            StringJoiner::merge,                         // combiner：並列時の統合
            StringJoiner::toString);                     // finisher：最終結果
    }

    public static void main(String[] args) {
        System.out.println(Stream.of("a", "b", "c").collect(bracketJoin()));
    }
}
```

**実行結果**

```
[a, b, c]
```

## 8. Streamの遅延評価と、短絡評価

中間操作は、**終端操作が呼ばれるまで、実行されません**。`findFirst`、`anyMatch`、`limit`などの**短絡操作**は、必要な分だけ処理します。

```java
import java.util.stream.*;

public class Lazy {
    public static void main(String[] args) {
        var result = Stream.of(1, 2, 3, 4, 5, 6)
            .peek(n -> System.out.println("filter前: " + n))
            .filter(n -> n % 2 == 0)
            .peek(n -> System.out.println("  filter後: " + n))
            .findFirst();                     // 最初の偶数が見つかった時点で、終了する
        System.out.println("結果: " + result.get());
    }
}
```

**実行結果**

```
filter前: 1
filter前: 2
  filter後: 2
結果: 2
```

要素1と2しか処理されません（3以降は、評価されない）。**`peek`は、デバッグ用**で、本番の処理には使いません。

## 9. 並列Stream（`parallel()`）の注意

`parallelStream()`で、**ForkJoinPoolを使った並列処理**ができますが、**常に速くなるわけではありません**。

| 向く | 向かない |
| --- | --- |
| **要素数が多く**、1要素の処理が**重い**（CPUバウンド） | 要素が少ない、処理が軽い |
| 分割しやすい（`ArrayList`、配列、`IntStream.range`） | 分割しにくい（`LinkedList`、`iterate`） |
| **副作用がない**（純粋な関数） | 共有変数の更新、順序への依存 |
| — | **I/O待ち**（共通のプールを占有して、他の処理を遅らせる） |

```java
import java.util.stream.*;

public class ParallelDemo {
    public static void main(String[] args) {
        // 結果が、結合法則を満たす（順序に依存しない）処理なら、並列でも同じ結果になる
        long sum = LongStream.rangeClosed(1, 1_000_000).parallel().sum();
        System.out.println(sum);

        // 順序を保つ forEachOrdered
        IntStream.range(0, 5).parallel().forEachOrdered(i -> System.out.print(i + " "));
        System.out.println();
    }
}
```

**実行結果**

```
500000500000
0 1 2 3 4 
```

**計測せずに、`parallel()`を付けない**のが、鉄則です。

## 10. 例外の扱い

ラムダの中の**チェック例外**は、そのままでは投げられません。**変換する関数**を用意するか、`try-catch`でラップします。

```java
import java.io.IOException;
import java.util.*;
import java.util.function.Function;
import java.util.stream.*;

public class CheckedInLambda {
    @FunctionalInterface
    interface ThrowingFunction<T, R> { R apply(T t) throws Exception; }

    // チェック例外を、非チェック例外に包む
    static <T, R> Function<T, R> unchecked(ThrowingFunction<T, R> f) {
        return t -> {
            try { return f.apply(t); }
            catch (Exception e) { throw new RuntimeException(e); }
        };
    }

    static int parse(String s) throws IOException {
        if (s.isBlank()) throw new IOException("空文字");
        return Integer.parseInt(s);
    }

    public static void main(String[] args) {
        System.out.println(Stream.of("1", "2", "3").map(unchecked(CheckedInLambda::parse)).toList());
        try {
            Stream.of("1", "").map(unchecked(CheckedInLambda::parse)).toList();
        } catch (RuntimeException e) {
            System.out.println("失敗: " + e.getCause().getMessage());
        }
    }
}
```

**実行結果**

```
[1, 2, 3]
失敗: 空文字
```

## 使い分けの目安

- 単純なループが読みやすいときは、**`for`のままでよい**。
- **変換・絞り込み・集約が、パイプラインで表現できる**ときに、Streamを使う。
- **ラムダが長くなる**ときは、**メソッドに切り出して、メソッド参照**にする。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
