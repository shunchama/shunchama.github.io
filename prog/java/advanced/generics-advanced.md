---
layout: default
title: ジェネリクスの応用
parent: Java：中上級テクニック
grand_parent: Java
nav_order: 4
date: 2026-11-28
---

{% raw %}
# ジェネリクスの応用

基本は[ジェネリクス・ラムダ・Stream](../lambda-stream.html)にあります。ここでは、**ライブラリのAPIを読み書きするために必要な、応用**を扱います。

## 1. ワイルドカードとPECS

ジェネリクスは、**不変（invariant）**です。`List<Integer>`は、`List<Number>`の子では**ありません**。**ワイルドカード**で、その柔軟性を補います。

| 書き方 | 意味 | できること |
| --- | --- | --- |
| `List<? extends Number>` | **Numberまたは、その子の**リスト | **読む**ことだけできる（Producer） |
| `List<? super Integer>` | **Integerまたは、その親の**リスト | **書く**ことができる（Consumer） |
| `List<?>` | 何でもよいリスト | 型を問わない処理（`size`など） |

**PECS**：**P**roducer **E**xtends, **C**onsumer **S**uper。

```java
import java.util.*;

public class Pecs {

    // Producer：リストから「読む」→ extends
    static double sum(List<? extends Number> list) {
        double s = 0;
        for (Number n : list) s += n.doubleValue();
        return s;
    }

    // Consumer：リストに「書く」→ super
    static void fill(List<? super Integer> list, int n) {
        for (int i = 0; i < n; i++) list.add(i);
    }

    // コピー：src は読む（extends）、dst は書く（super）
    static <T> void copy(List<? super T> dst, List<? extends T> src) {
        for (T t : src) dst.add(t);
    }

    public static void main(String[] args) {
        System.out.println(sum(List.of(1, 2, 3)) + " " + sum(List.of(1.5, 2.5)));

        List<Number> nums = new ArrayList<>();
        fill(nums, 3);                         // List<Number> は、List<? super Integer> として使える
        List<Object> objs = new ArrayList<>();
        fill(objs, 2);
        System.out.println(nums + " " + objs);

        copy(nums, List.of(10, 20));
        System.out.println(nums);
    }
}
```

**実行結果**

```
6.0 4.0
[0, 1, 2] [0, 1]
[0, 1, 2, 10, 20]
```

`Collections.copy`、`Comparator<? super T>`、`Stream<T>.map(Function<? super T, ? extends R>)`のように、**標準ライブラリのシグネチャは、PECSに従っています**。

## 2. 型消去（Type Erasure）

ジェネリクスの型情報は、**コンパイル後には消えます**（実行時には、`List`としか分からない）。そのため、次のような制約があります。

| できないこと | 理由・代替 |
| --- | --- |
| `new T()` | 実行時に`T`が分からない。**`Supplier<T>`**や`Class<T>`を渡す |
| `new T[n]` | 同様。`(T[]) new Object[n]`（警告つき）か、`List<T>` |
| `instanceof List<String>` | 実行時には`List`のみ。`List<?>`でなら可 |
| `catch (T e)` | 例外にジェネリクスは使えない |
| オーバーロード`f(List<String>)`と`f(List<Integer>)` | 消去後に同じシグネチャになる |

```java
import java.util.*;
import java.util.function.Supplier;

public class Erasure {
    static <T> List<T> create(int n, Supplier<T> factory) {     // T のインスタンスを作るには、Supplier を渡す
        List<T> list = new ArrayList<>();
        for (int i = 0; i < n; i++) list.add(factory.get());
        return list;
    }

    @SuppressWarnings("unchecked")
    static <T> T[] newArray(Class<T> type, int n) {              // Class を渡せば、配列も作れる
        return (T[]) java.lang.reflect.Array.newInstance(type, n);
    }

    public static void main(String[] args) {
        System.out.println(create(3, StringBuilder::new).size());
        String[] arr = newArray(String.class, 3);
        System.out.println(arr.length + " " + arr.getClass().getSimpleName());

        // 実行時には、型引数は同じ
        System.out.println(new ArrayList<String>().getClass() == new ArrayList<Integer>().getClass());
    }
}
```

**実行結果**

```
3
3 String[]
true
```

## 3. 境界つき型パラメータと、再帰的な境界

`<T extends Comparable<T>>`は、**「T自身と比較できる型」**を意味します。**Builderの継承**などで、`<T extends Builder<T>>`のような、**自分自身を型引数に取る**書き方（CRTP）も使われます。

```java
import java.util.*;

public class Bounds {

    // 自分自身と比較できる型 T の、最大値
    static <T extends Comparable<? super T>> T max(Collection<? extends T> c) {
        Iterator<? extends T> it = c.iterator();
        T best = it.next();
        while (it.hasNext()) { T x = it.next(); if (x.compareTo(best) > 0) best = x; }
        return best;
    }

    // 継承しても、メソッドチェーンの型が保たれる Builder
    static abstract class Base<T extends Base<T>> {
        String name; int age;
        abstract T self();
        T name(String n) { this.name = n; return self(); }
        T age(int a) { this.age = a; return self(); }
    }
    static class Employee extends Base<Employee> {
        String dept;
        Employee self() { return this; }
        Employee dept(String d) { this.dept = d; return this; }
        public String toString() { return name + "," + age + "," + dept; }
    }

    public static void main(String[] args) {
        System.out.println(max(List.of(3, 9, 4)) + " " + max(Set.of("pear", "apple")));

        // name() が Employee を返すので、続けて dept() を呼べる
        System.out.println(new Employee().name("Taro").age(30).dept("dev"));
    }
}
```

**実行結果**

```
9 pear
Taro,30,dev
```

## 4. 型トークン：実行時に、型を保持する

型消去のため、`List<String>`を、JSONから復元するときなど、**型情報が必要**な場面があります。**無名サブクラスを作ると、型引数が、クラスのメタデータに残る**ことを利用します（Jackson、Guavaの`TypeToken`が使用）。

```java
import java.lang.reflect.*;
import java.util.*;

public class TypeToken {
    static abstract class Token<T> {
        final Type type;
        protected Token() {
            // 無名サブクラスの、スーパークラスの型引数を取り出す
            this.type = ((ParameterizedType) getClass().getGenericSuperclass()).getActualTypeArguments()[0];
        }
    }

    public static void main(String[] args) {
        Token<List<Map<String, Integer>>> t = new Token<>() {};
        System.out.println(t.type);
    }
}
```

**実行結果**

```
java.util.List<java.util.Map<java.lang.String, java.lang.Integer>>
```

## 5. ジェネリックメソッドの型推論

```java
import java.util.*;

public class Inference {
    static <T> List<T> listOf(T a, T b) { return new ArrayList<>(List.of(a, b)); }

    public static void main(String[] args) {
        var a = listOf(1, 2);                 // List<Integer>
        var b = listOf(1, 2.5);               // List<Number & Comparable<...>>
        System.out.println(a + " " + b);

        // 明示的な型引数（推論できない場合）
        List<String> empty = Collections.<String>emptyList();
        System.out.println(empty.size());

        // ダイヤモンド演算子：右辺の型引数を省略
        Map<String, List<Integer>> m = new HashMap<>();
        m.computeIfAbsent("k", k -> new ArrayList<>()).add(1);
        System.out.println(m);
    }
}
```

**実行結果**

```
[1, 2] [1, 2.5]
0
{k=[1]}
```

## 6. ジェネリクスと配列、可変長引数

**配列は、実行時に要素の型を保持**します（共変）が、**ジェネリクスは消去**されるため、組み合わせると、型の安全性が崩れます。

- **ジェネリックな配列**（`List<String>[]`）は、作れない。
- **ジェネリックな可変長引数**（`T...`）は、ヒープ汚染の警告が出る。**安全だと確信できるときだけ**、`@SafeVarargs`を付ける（`final`／`static`／`private`メソッドのみ）。

```java
import java.util.*;

public class SafeVarargsDemo {
    @SafeVarargs
    static <T> List<T> listOf(T... items) {      // 配列を、外に漏らさず、読むだけ → 安全
        return new ArrayList<>(Arrays.asList(items));
    }

    public static void main(String[] args) {
        System.out.println(listOf("a", "b", "c"));
    }
}
```

**実行結果**

```
[a, b, c]
```

## 7. 使いどころの指針

- **APIの引数**には、**ワイルドカード**（PECS）で、柔軟にする。**戻り値**には、ワイルドカードを使わない（呼び出し側が、困る）。
- **`raw type`**（`List`、型引数なし）は使わない。
- **`@SuppressWarnings("unchecked")`は、範囲を狭く**して、**理由をコメント**する。
- ジェネリクスが複雑になりすぎたら、**具体的な型（`record`など）に置き換える**ことを検討する。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
