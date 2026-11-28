---
layout: default
title: 配列とコレクション
parent: Java：基礎
grand_parent: Java
nav_order: 5
date: 2026-11-28
---

{% raw %}
# 配列とコレクション

## 配列

配列は、**同じ型の要素を並べた、長さが固定のオブジェクト**です。

```java
import java.util.Arrays;

public class ArrayDemo {
    public static void main(String[] args) {
        int[] a = {5, 2, 9, 1, 7};
        int[] b = new int[3];                  // 0で初期化される
        int[][] m = {{1, 2, 3}, {4, 5, 6}};    // 2次元配列

        System.out.println(a.length + " " + b.length);
        Arrays.sort(a);
        System.out.println(Arrays.toString(a));
        System.out.println(Arrays.binarySearch(a, 7));          // 整列済みでの二分探索
        System.out.println(Arrays.toString(Arrays.copyOf(a, 3)));
        System.out.println(Arrays.deepToString(m));
        Arrays.fill(b, 9);
        System.out.println(Arrays.toString(b));
        System.out.println(Arrays.equals(new int[]{1, 2}, new int[]{1, 2}));   // 内容の比較
    }
}
```

**実行結果**

```
5 3
[1, 2, 5, 7, 9]
3
[1, 2, 5]
[[1, 2, 3], [4, 5, 6]]
[9, 9, 9]
true
```

範囲外の添字は、**`ArrayIndexOutOfBoundsException`**になります（C言語と違い、必ず検出される）。

## コレクションフレームワーク

要素の数が変わるときは、**コレクション**（`java.util`）を使います。

| インターフェース | 主な実装 | 特徴 |
| --- | --- | --- |
| `List` | `ArrayList`、`LinkedList` | **順序あり**、重複可 |
| `Set` | `HashSet`、`TreeSet`、`LinkedHashSet` | **重複なし** |
| `Map` | `HashMap`、`TreeMap`、`LinkedHashMap` | **キーと値**の対応 |
| `Queue` / `Deque` | `ArrayDeque`、`PriorityQueue` | 先入れ先出し／両端／優先度付き |

## List

```java
import java.util.*;

public class ListDemo {
    public static void main(String[] args) {
        List<String> list = new ArrayList<>();
        list.add("banana");
        list.add("apple");
        list.add("cherry");
        list.add(1, "date");                // 位置を指定して挿入
        System.out.println(list);
        System.out.println(list.get(0) + " " + list.size() + " " + list.contains("apple"));

        list.remove("date");
        Collections.sort(list);             // 並べ替え
        System.out.println(list);

        list.sort(Comparator.comparing(String::length).thenComparing(Comparator.naturalOrder()));
        System.out.println(list);           // 長さ順、同じなら辞書順

        for (String s : list) System.out.print(s + " ");
        System.out.println();

        List<Integer> fixed = List.of(1, 2, 3);       // 変更できないリスト
        try {
            fixed.add(4);
        } catch (UnsupportedOperationException e) {
            System.out.println("List.of は変更できない");
        }
    }
}
```

**実行結果**

```
[banana, date, apple, cherry]
banana 4 true
[apple, banana, cherry]
[apple, banana, cherry]
apple banana cherry 
List.of は変更できない
```

## Map

```java
import java.util.*;

public class MapDemo {
    public static void main(String[] args) {
        Map<String, Integer> count = new TreeMap<>();    // キーの順に並ぶ
        String[] words = {"a", "b", "a", "c", "b", "a"};
        for (String w : words) {
            count.merge(w, 1, Integer::sum);             // 単語の出現回数
        }
        System.out.println(count);

        System.out.println(count.get("a") + " " + count.getOrDefault("z", 0));
        count.putIfAbsent("d", 10);
        for (Map.Entry<String, Integer> e : count.entrySet()) {
            System.out.print(e.getKey() + "=" + e.getValue() + " ");
        }
        System.out.println();
        System.out.println(count.containsKey("b") + " " + count.keySet() + " " + count.values());
    }
}
```

**実行結果**

```
{a=3, b=2, c=1}
3 0
a=3 b=2 c=1 d=10 
true [a, b, c, d] [3, 2, 1, 10]
```

- `HashMap`：最も高速。**順序は保証されない**。
- `LinkedHashMap`：**挿入順**を保つ。
- `TreeMap`：**キーの順**に並ぶ。

## Set

```java
import java.util.*;

public class SetDemo {
    public static void main(String[] args) {
        Set<Integer> s = new TreeSet<>(List.of(5, 3, 5, 1, 3));
        System.out.println(s);                     // [1, 3, 5]（重複は除かれる）
        System.out.println(s.contains(3));

        Set<Integer> a = new TreeSet<>(List.of(1, 2, 3, 4));
        Set<Integer> b = new TreeSet<>(List.of(3, 4, 5));
        Set<Integer> inter = new TreeSet<>(a);
        inter.retainAll(b);                        // 積集合
        Set<Integer> union = new TreeSet<>(a);
        union.addAll(b);                           // 和集合
        System.out.println(inter + " " + union);
    }
}
```

**実行結果**

```
[1, 3, 5]
true
[3, 4] [1, 2, 3, 4, 5]
```

## Deque（スタックとキュー）

スタックには`Stack`ではなく、**`ArrayDeque`**を使います（`Stack`は古い実装）。

```java
import java.util.*;

public class DequeDemo {
    public static void main(String[] args) {
        // スタック（後入れ先出し）
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(1); stack.push(2); stack.push(3);
        System.out.println(stack.pop() + " " + stack.peek());

        // キュー（先入れ先出し）
        Queue<String> queue = new ArrayDeque<>();
        queue.offer("A"); queue.offer("B"); queue.offer("C");
        System.out.println(queue.poll() + " " + queue.peek() + " " + queue.size());

        // 優先度付きキュー（最小値が先に出る）
        PriorityQueue<Integer> pq = new PriorityQueue<>(List.of(5, 1, 4, 2));
        StringBuilder sb = new StringBuilder();
        while (!pq.isEmpty()) sb.append(pq.poll()).append(' ');
        System.out.println(sb.toString().trim());
    }
}
```

**実行結果**

```
3 2
A B 2
1 2 4 5
```

## 並べ替えの基準：`Comparable`と`Comparator`

```java
import java.util.*;

public class SortDemo {
    record Person(String name, int age) {}

    public static void main(String[] args) {
        List<Person> people = new ArrayList<>(List.of(
            new Person("Taro", 30), new Person("Hanako", 25), new Person("Jiro", 30)));

        people.sort(Comparator.comparingInt(Person::age).thenComparing(Person::name));
        System.out.println(people);

        people.sort(Comparator.comparingInt(Person::age).reversed());   // 年齢の降順
        System.out.println(people.get(0).age());
    }
}
```

**実行結果**

```
[Person[name=Hanako, age=25], Person[name=Jiro, age=30], Person[name=Taro, age=30]]
30
```

## 使い分けの目安

- 迷ったら、**`ArrayList`、`HashMap`、`HashSet`、`ArrayDeque`**。
- 順序が必要なら`LinkedHashMap`／`TreeMap`。
- 宣言の型は、`ArrayList<String>`ではなく、**`List<String>`**（インターフェース）にする。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
