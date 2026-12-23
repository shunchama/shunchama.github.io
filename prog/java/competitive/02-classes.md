---
layout: default
title: 2. 使えるクラス早見表
parent: Java：競技プログラミング
grand_parent: Java
nav_order: 2
date: 2026-12-23
---

{% raw %}
# 2. 使えるクラス早見表

競技プログラミングで、よく使う標準ライブラリを用途別にまとめます。

## 一覧

| クラス | 用途 | 主なメソッド |
| --- | --- | --- |
| `ArrayList<T>` | 可変長の配列 | `add` `get` `set` `size` |
| `ArrayDeque<T>` | スタック・キュー・両端キュー | `addFirst` `addLast` `pollFirst` `pollLast` |
| `PriorityQueue<T>` | 優先度付きキュー（既定は最小値が先頭） | `add` `poll` `peek` |
| `HashMap<K,V>` | 連想配列（順序なし） | `put` `get` `getOrDefault` `merge` |
| `TreeMap<K,V>` | キー順に整列した連想配列 | `floorKey` `ceilingKey` `firstKey` `lastKey` |
| `TreeSet<T>` | 整列した集合 | `lower` `higher` `floor` `ceiling` `first` |
| `Arrays` | 配列の操作 | `sort` `fill` `binarySearch` `toString` |
| `Collections` | リストの操作 | `sort` `reverse` `max` `min` |
| `BigInteger` | 多倍長整数 | `multiply` `mod` `pow` |
| `StringBuilder` | 文字列の組み立て | `append` `reverse` `insert` |
| `Math` | 数学関数 | `floorMod` `max` `min` `abs` |

## 動かして確認

```java
import java.math.BigInteger;
import java.util.*;

public class Classes {
    public static void main(String[] args) {
        ArrayList<Integer> list = new ArrayList<>(List.of(5, 3, 8, 1));
        Collections.sort(list);
        System.out.println("sort " + list);
        Collections.reverse(list);
        System.out.println("reverse " + list);

        int[] a = {5, 3, 8, 1, 9, 2};
        Arrays.sort(a);
        System.out.println(Arrays.toString(a));
        System.out.println("bs " + Arrays.binarySearch(a, 8));
        int[] f = new int[5];
        Arrays.fill(f, -1);
        System.out.println(Arrays.toString(f));

        ArrayDeque<Integer> dq = new ArrayDeque<>();
        dq.addLast(1); dq.addLast(2); dq.addFirst(0);
        System.out.println(dq.pollFirst() + " " + dq.pollLast() + " " + dq.size());

        PriorityQueue<Integer> pq = new PriorityQueue<>(Comparator.reverseOrder());
        pq.add(3); pq.add(10); pq.add(7);
        System.out.println("max-heap " + pq.poll() + " " + pq.poll());

        HashMap<String, Integer> cnt = new HashMap<>();
        for (String s : "a b a c b a".split(" ")) cnt.merge(s, 1, Integer::sum);
        System.out.println(new TreeMap<>(cnt));

        TreeMap<Integer, String> tm = new TreeMap<>();
        tm.put(10, "x"); tm.put(20, "y"); tm.put(30, "z");
        System.out.println(tm.floorKey(25) + " " + tm.ceilingKey(25) + " " + tm.firstKey() + " " + tm.lastKey());

        TreeSet<Integer> ts = new TreeSet<>(List.of(4, 8, 15, 16));
        System.out.println(ts.lower(8) + " " + ts.higher(8) + " " + ts.first());

        BigInteger b = BigInteger.ONE;
        for (int i = 1; i <= 25; i++) b = b.multiply(BigInteger.valueOf(i));
        System.out.println("25! = " + b);
        System.out.println(b.mod(BigInteger.valueOf(1_000_000_007)));

        System.out.println(Math.floorMod(-7, 3) + " " + (-7 % 3));
        System.out.println(Long.MAX_VALUE + " " + Integer.MAX_VALUE);
        System.out.println(Integer.MAX_VALUE + 1);
        System.out.println(Integer.bitCount(255) + " " + Long.numberOfTrailingZeros(8));

        StringBuilder sb = new StringBuilder("abc");
        System.out.println(sb.reverse());
    }
}
```

実行結果：

```
sort [1, 3, 5, 8]
reverse [8, 5, 3, 1]
[1, 2, 3, 5, 8, 9]
bs 4
[-1, -1, -1, -1, -1]
0 2 1
max-heap 10 7
{a=3, b=2, c=1}
20 30 10 30
4 15 4
25! = 15511210043330985984000000
440732388
2 -1
9223372036854775807 2147483647
-2147483648
8 3
cba
```

## 使い分けのコツ

- **スタックは`ArrayDeque`**。古い`Stack`クラスは遅いので、使わない。
- **最大値を先に取り出したい**ときは、`PriorityQueue`に`Comparator.reverseOrder()`を渡す。
- **「x以下で最大」「x以上で最小」**を求めるときは、`TreeSet`の`floor`・`ceiling`、`TreeMap`の`floorKey`・`ceilingKey`。計算量は`O(log N)`。
- **個数を数える**ときは、`HashMap`の`merge(key, 1, Integer::sum)`が短くて速い。
- **負の数の剰余**は、`%`だと負の値になる。**`Math.floorMod(-7, 3)`は2**、`-7 % 3`は-1。

## プリミティブ型の配列に注意

`int[]`を`Arrays.sort`で整列するとき、**特定の並びの入力でとても遅くなる**ことがあるとされます（クイックソートの派生を使うため）。心配なときは、シャッフルしてから整列するか、`Integer[]`にして使います。（一般的な注意です。この環境では再現を確認していません。）

`Arrays.sort(a, comparator)`は、`int[]`には使えません。`Integer[]`など、オブジェクトの配列で使います。

## 型の扱い

| 型 | 範囲 |
| --- | --- |
| `int` | 約±21億（2,147,483,647） |
| `long` | 約±922京（9,223,372,036,854,775,807） |

**`int`は、足し算でも簡単にあふれます。** 上の出力のとおり、`Integer.MAX_VALUE + 1`は、**負の値（-2147483648）になります。** 合計や積は、`long`で持つのが基本です。

[← 前へ](./01-io.html)　[次：アルゴリズム →](./03-algorithms.html)

---

© 2026 shunchama. Built with GitHub Pages.
{% endraw %}
