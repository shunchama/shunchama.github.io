---
layout: default
title: 3. 定番アルゴリズムのJava実装
parent: Java：競技プログラミング
grand_parent: Java
nav_order: 3
date: 2026-12-23
---

{% raw %}
# 3. 定番アルゴリズムのJava実装

よく出る道具を**そのまま使える形**で並べます。下のコードは1つのファイルにまとめて、実行して確認しています。

## まとめて実装

```java
import java.util.*;

public class Algo {
    static final long INF = Long.MAX_VALUE / 4;

    static long[] dijkstra(List<List<long[]>> g, int s) {
        long[] d = new long[g.size()];
        Arrays.fill(d, INF);
        d[s] = 0;
        PriorityQueue<long[]> pq = new PriorityQueue<>((x, y) -> Long.compare(x[0], y[0]));
        pq.add(new long[]{0, s});
        while (!pq.isEmpty()) {
            long[] cur = pq.poll();
            int v = (int) cur[1];
            if (cur[0] > d[v]) continue;
            for (long[] e : g.get(v)) {
                int to = (int) e[0];
                long nd = cur[0] + e[1];
                if (nd < d[to]) {
                    d[to] = nd;
                    pq.add(new long[]{nd, to});
                }
            }
        }
        return d;
    }

    static int[] bfs(List<List<Integer>> g, int s) {
        int[] dist = new int[g.size()];
        Arrays.fill(dist, -1);
        dist[s] = 0;
        ArrayDeque<Integer> q = new ArrayDeque<>();
        q.add(s);
        while (!q.isEmpty()) {
            int v = q.poll();
            for (int to : g.get(v)) {
                if (dist[to] < 0) {
                    dist[to] = dist[v] + 1;
                    q.add(to);
                }
            }
        }
        return dist;
    }

    static int lowerBound(int[] a, int x) {
        int lo = 0, hi = a.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (a[mid] >= x) hi = mid; else lo = mid + 1;
        }
        return lo;
    }

    static long power(long b, long e, long m) {
        long r = 1;
        b %= m;
        while (e > 0) {
            if ((e & 1) == 1) r = r * b % m;
            b = b * b % m;
            e >>= 1;
        }
        return r;
    }

    static int[] parent;
    static int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }
    static void union(int a, int b) { parent[find(a)] = find(b); }

    public static void main(String[] args) {
        int n = 5;
        List<List<long[]>> g = new ArrayList<>();
        for (int i = 0; i < n; i++) g.add(new ArrayList<>());
        int[][] es = {{0, 1, 4}, {0, 2, 1}, {2, 1, 2}, {1, 3, 1}, {2, 3, 5}};
        for (int[] e : es) {
            g.get(e[0]).add(new long[]{e[1], e[2]});
            g.get(e[1]).add(new long[]{e[0], e[2]});
        }
        long[] d = dijkstra(g, 0);
        System.out.println(Arrays.toString(d).replace(String.valueOf(INF), "INF"));

        List<List<Integer>> h = new ArrayList<>();
        for (int i = 0; i < 5; i++) h.add(new ArrayList<>());
        int[][] ps = {{0, 1}, {0, 2}, {1, 3}, {2, 3}, {3, 4}};
        for (int[] p : ps) { h.get(p[0]).add(p[1]); h.get(p[1]).add(p[0]); }
        System.out.println(Arrays.toString(bfs(h, 0)));

        int[] a = {1, 3, 3, 5, 8};
        System.out.println(lowerBound(a, 3) + " " + lowerBound(a, 4) + " " + lowerBound(a, 9));

        System.out.println(power(2, 100, 1_000_000_007L));

        parent = new int[6];
        for (int i = 0; i < 6; i++) parent[i] = i;
        union(0, 1); union(2, 3); union(1, 3);
        System.out.println((find(0) == find(2)) + " " + (find(0) == find(4)));

        int W = 8;
        int[] w = {3, 4, 5}, v = {4, 5, 6};
        int[] dp = new int[W + 1];
        for (int i = 0; i < w.length; i++)
            for (int j = W; j >= w[i]; j--)
                dp[j] = Math.max(dp[j], dp[j - w[i]] + v[i]);
        System.out.println(dp[W]);
    }
}
```

実行結果：

```
[0, 3, 1, 4, INF]
[0, 1, 1, 2, 3]
1 3 5
976371285
true false
10
```

## それぞれの解説

| 処理 | 内容 | 計算量 |
| --- | --- | --- |
| `dijkstra` | 重み付きグラフの最短距離。ノード0から、ノード4へは辺がないので`INF` | O((V+E) log V) |
| `bfs` | 重みなしグラフの最短距離（辺の本数） | O(V+E) |
| `lowerBound` | ソート済み配列で、**x以上の最初の位置**を二分探索 | O(log N) |
| `power` | 繰り返し二乗法。`2^100 mod 1e9+7` | O(log e) |
| `find` / `union` | Union-Find。同じグループか判定 | ほぼ定数 |
| ナップサックDP | 重さ3,4,5・価値4,5,6で重さ8以内の最大価値は、3と5を選んだ**10** | O(NW) |

## 実装のポイント

- **`INF`は`Long.MAX_VALUE / 4`**のように、**少し余裕を持たせる**。`MAX_VALUE`そのものだと足したときにあふれる。
- ダイクストラでは、`if (cur[0] > d[v]) continue;`で、**古い情報を捨てる**。これを忘れると遅くなる。
- `power`の途中で`r * b`が**`long`の範囲に収まる**のは、mod（約10^9）の2乗が約10^18で、`long`の上限（約9.2×10^18）より小さいため。
- ナップサックDPは、**重さを大きい方から小さい方へ**ループする。逆にすると、同じ品物を何度も使ってしまう。
- 二分探索は、`(lo + hi) >>> 1`で中央値を求める。`(lo + hi) / 2`は、値が大きいとあふれる。

## 全探索：bit全探索

要素数が20以下なら、**部分集合を全部試す**方法が使えます。

```java
int n = 3;
for (int mask = 0; mask < (1 << n); mask++) {
    for (int i = 0; i < n; i++) {
        if ((mask >> i & 1) == 1) { /* i番目を選ぶ */ }
    }
}
```

`1 << n`通りを調べるので、計算量は、**O(2^n × n)**です。

## 関連：基礎的なアルゴリズム

アルゴリズムの基本は、[アルゴリズムとデータ構造](../../algo/)（C言語）にもあります。

[← 前へ](./02-classes.html)　[次：落とし穴 →](./04-pitfalls.html)

---

© 2026 shunchama. Built with GitHub Pages.
{% endraw %}
