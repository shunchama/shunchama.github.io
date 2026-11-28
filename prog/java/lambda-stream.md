---
layout: default
title: ジェネリクス・ラムダ・Stream
parent: Java：基礎
grand_parent: Java
nav_order: 9
date: 2026-11-28
---

{% raw %}
# ジェネリクス・ラムダ・Stream

## ジェネリクス

型を**パラメータ**にして、**型安全で、再利用できるクラスやメソッド**を作ります。`List<String>`の`<String>`が、型引数です。

```java
import java.util.*;

public class GenericsDemo {

    // ジェネリッククラス
    static class Box<T> {
        private T value;
        Box(T value) { this.value = value; }
        T get() { return value; }
    }

    // ジェネリックメソッド（T は Comparable を実装した型に限る）
    static <T extends Comparable<T>> T max(List<T> list) {
        T best = list.get(0);
        for (T x : list) {
            if (x.compareTo(best) > 0) best = x;
        }
        return best;
    }

    public static void main(String[] args) {
        Box<String> b = new Box<>("text");
        String s = b.get();                         // キャスト不要
        System.out.println(s);

        System.out.println(max(List.of(3, 9, 4)));
        System.out.println(max(List.of("pear", "apple", "zebra")));
    }
}
```

**実行結果**

```
text
9
zebra
```

## ラムダ式

**関数を、値のように扱う**書き方です。**関数型インターフェース**（抽象メソッドが1つだけのインターフェース）に代入できます。

```java
import java.util.*;
import java.util.function.*;

public class LambdaDemo {
    public static void main(String[] args) {
        // (引数) -> 式
        Function<Integer, Integer> square = x -> x * x;
        BiFunction<Integer, Integer, Integer> add = (a, b) -> a + b;
        Predicate<String> isEmpty = String::isEmpty;       // メソッド参照
        Supplier<String> hello = () -> "hello";
        Consumer<String> printer = System.out::println;

        System.out.println(square.apply(5) + " " + add.apply(2, 3));
        System.out.println(isEmpty.test("") + " " + hello.get());
        printer.accept("出力");

        // 関数を合成する
        Function<Integer, Integer> plus1 = x -> x + 1;
        System.out.println(square.andThen(plus1).apply(4));    // 4*4 + 1

        // 並べ替えの基準を、ラムダで渡す
        List<String> words = new ArrayList<>(List.of("pear", "fig", "banana"));
        words.sort((a, b) -> a.length() - b.length());
        System.out.println(words);
    }
}
```

**実行結果**

```
25 5
true hello
出力
17
[fig, pear, banana]
```

| インターフェース | 内容 | メソッド |
| --- | --- | --- |
| `Function<T, R>` | `T`を受け取り`R`を返す | `apply` |
| `Predicate<T>` | `T`を受け取り`boolean`を返す | `test` |
| `Consumer<T>` | `T`を受け取り、何も返さない | `accept` |
| `Supplier<T>` | 引数なしで`T`を返す | `get` |
| `BiFunction<T, U, R>` | 2つの引数 | `apply` |
| `UnaryOperator<T>` | `T`を受け取り`T`を返す | `apply` |

## Stream API

コレクションの要素を、**宣言的に（何をしたいかを書く形で）処理**します。元のコレクションは変更されません。

```java
import java.util.*;
import java.util.stream.*;

public class StreamDemo {
    record Person(String name, int age, String city) {}

    public static void main(String[] args) {
        List<Integer> nums = List.of(1, 2, 3, 4, 5, 6, 7, 8, 9, 10);

        // filter（絞り込み） → map（変換） → collect（集める）
        List<Integer> r = nums.stream()
            .filter(n -> n % 2 == 0)
            .map(n -> n * n)
            .collect(Collectors.toList());
        System.out.println(r);

        System.out.println(nums.stream().mapToInt(Integer::intValue).sum());
        System.out.println(nums.stream().mapToInt(Integer::intValue).average().orElse(0));
        System.out.println(nums.stream().reduce(0, Integer::sum));
        System.out.println(nums.stream().anyMatch(n -> n > 9) + " " + nums.stream().allMatch(n -> n > 0));

        List<Person> people = List.of(
            new Person("Taro", 30, "Tokyo"), new Person("Hanako", 25, "Osaka"),
            new Person("Jiro", 35, "Tokyo"), new Person("Mika", 28, "Osaka"));

        // 並べ替えて、名前だけ取り出す
        System.out.println(people.stream()
            .sorted(Comparator.comparingInt(Person::age))
            .map(Person::name)
            .collect(Collectors.joining(", ")));

        // グループ化
        Map<String, List<String>> byCity = people.stream()
            .collect(Collectors.groupingBy(Person::city, TreeMap::new,
                     Collectors.mapping(Person::name, Collectors.toList())));
        System.out.println(byCity);

        // 平均年齢
        Map<String, Double> avg = people.stream()
            .collect(Collectors.groupingBy(Person::city, TreeMap::new, Collectors.averagingInt(Person::age)));
        System.out.println(avg);

        // 範囲、重複の除去、件数の制限
        System.out.println(IntStream.rangeClosed(1, 5).boxed().collect(Collectors.toList()));
        System.out.println(Stream.of(3, 1, 3, 2, 1).distinct().sorted().toList());
        System.out.println(Stream.iterate(1, x -> x * 2).limit(8).toList());
    }
}
```

**実行結果**

```
[4, 16, 36, 64, 100]
55
5.5
55
true true
Hanako, Mika, Taro, Jiro
{Osaka=[Hanako, Mika], Tokyo=[Taro, Jiro]}
{Osaka=26.5, Tokyo=32.5}
[1, 2, 3, 4, 5]
[1, 2, 3]
[1, 2, 4, 8, 16, 32, 64, 128]
```

### Streamの注意

- **Streamは、1回しか使えません**。
- 途中の操作（`filter`、`map`）は**遅延評価**され、`collect`や`sum`などの**終端操作**で実行される。
- ループの代わりに何でも使うのではなく、**読みやすくなる場面で使う**。

## Optional

「値がない」かもしれない結果を、**`null`の代わり**に表します。

```java
import java.util.*;

public class OptionalDemo {
    static Optional<Integer> find(List<Integer> list, int target) {
        return list.stream().filter(n -> n == target).findFirst();
    }

    public static void main(String[] args) {
        List<Integer> list = List.of(1, 2, 3);

        System.out.println(find(list, 2).isPresent());
        System.out.println(find(list, 9).orElse(-1));
        find(list, 3).ifPresent(v -> System.out.println("見つかった: " + v));
        System.out.println(find(list, 9).map(v -> v * 10).orElse(0));
    }
}
```

**実行結果**

```
true
-1
見つかった: 3
0
```

`Optional`は、**戻り値**に使うもので、フィールドや引数には、通常、使いません。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
