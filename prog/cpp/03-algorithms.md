---
layout: default
title: 3. 定番アルゴリズムの実装
parent: C++：競技プログラミング
grand_parent: プログラミング
nav_order: 3
date: 2026-12-23
---

{% raw %}
# 3. 定番アルゴリズムの実装

そのまま使える形で並べます。**すべて、手元でコンパイルして、出力を確認**しています。

## グラフと基本の道具

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll INF = LLONG_MAX / 4;

vector<ll> dijkstra(const vector<vector<pair<int, ll>>> &g, int s) {
    vector<ll> d(g.size(), INF);
    d[s] = 0;
    priority_queue<pair<ll, int>, vector<pair<ll, int>>, greater<>> pq;
    pq.push({0, s});
    while (!pq.empty()) {
        auto [dist, v] = pq.top();
        pq.pop();
        if (dist > d[v]) continue;
        for (auto [to, w] : g[v]) {
            if (dist + w < d[to]) {
                d[to] = dist + w;
                pq.push({d[to], to});
            }
        }
    }
    return d;
}

vector<int> bfs(const vector<vector<int>> &g, int s) {
    vector<int> dist(g.size(), -1);
    queue<int> q;
    dist[s] = 0;
    q.push(s);
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        for (int to : g[v])
            if (dist[to] < 0) {
                dist[to] = dist[v] + 1;
                q.push(to);
            }
    }
    return dist;
}

ll power(ll b, ll e, ll m) {
    ll r = 1;
    b %= m;
    while (e > 0) {
        if (e & 1) r = r * b % m;
        b = b * b % m;
        e >>= 1;
    }
    return r;
}

struct DSU {
    vector<int> p;
    DSU(int n) : p(n) { iota(p.begin(), p.end(), 0); }
    int find(int x) { return p[x] == x ? x : p[x] = find(p[x]); }
    void unite(int a, int b) { p[find(a)] = find(b); }
};

int main() {
    int n = 5;
    vector<vector<pair<int, ll>>> g(n);
    int es[5][3] = {{0, 1, 4}, {0, 2, 1}, {2, 1, 2}, {1, 3, 1}, {2, 3, 5}};
    for (auto &e : es) {
        g[e[0]].push_back({e[1], e[2]});
        g[e[1]].push_back({e[0], e[2]});
    }
    for (ll x : dijkstra(g, 0)) cout << (x == INF ? string("INF") : to_string(x)) << " ";
    cout << "\n";

    vector<vector<int>> h(5);
    int ps[5][2] = {{0, 1}, {0, 2}, {1, 3}, {2, 3}, {3, 4}};
    for (auto &p : ps) {
        h[p[0]].push_back(p[1]);
        h[p[1]].push_back(p[0]);
    }
    for (int x : bfs(h, 0)) cout << x << " ";
    cout << "\n";

    cout << power(2, 100, 1000000007LL) << "\n";

    DSU d(6);
    d.unite(0, 1); d.unite(2, 3); d.unite(1, 3);
    cout << (d.find(0) == d.find(2)) << (d.find(0) == d.find(4)) << "\n";

    int W = 8;
    vector<int> w = {3, 4, 5}, v = {4, 5, 6}, dp(W + 1, 0);
    for (int i = 0; i < 3; i++)
        for (int j = W; j >= w[i]; j--) dp[j] = max(dp[j], dp[j - w[i]] + v[i]);
    cout << dp[W] << "\n";

    ll big = 1;
    for (int i = 1; i <= 25; i++) big = big * i % 1000000007LL;
    cout << big << "\n";
    return 0;
}
```

実行結果：

```
0 3 1 4 INF 
0 1 1 2 3 
976371285
10
10
440732388
```

| 処理 | 内容 | 計算量 |
| --- | --- | --- |
| `dijkstra` | 重み付きグラフの最短距離。到達不可は`INF` | O((V+E) log V) |
| `bfs` | 重みなしグラフの最短距離 | O(V+E) |
| `power` | 繰り返し二乗法。`2^100 mod 1e9+7`＝976371285 | O(log e) |
| `DSU` | Union-Find。経路圧縮つき | ほぼ定数 |
| ナップサックDP | 重さ8以内の最大価値は10 | O(NW) |
| 25!のmod | 440732388 | O(N) |

## 累積和・BIT・素数・座標圧縮・トポロジカルソート

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

struct BIT {
    int n;
    vector<ll> t;
    BIT(int n) : n(n), t(n + 1, 0) {}
    void add(int i, ll x) {
        for (i++; i <= n; i += i & -i) t[i] += x;
    }
    ll sum(int i) {
        ll s = 0;
        for (; i > 0; i -= i & -i) s += t[i];
        return s;
    }
    ll range(int l, int r) { return sum(r) - sum(l); }
};

vector<int> sieve(int n) {
    vector<bool> is(n + 1, true);
    is[0] = false;
    if (n >= 1) is[1] = false;
    for (int i = 2; (ll)i * i <= n; i++)
        if (is[i])
            for (int j = i * i; j <= n; j += i) is[j] = false;
    vector<int> p;
    for (int i = 0; i <= n; i++)
        if (is[i]) p.push_back(i);
    return p;
}

vector<int> topo(int n, const vector<pair<int, int>> &edges) {
    vector<vector<int>> g(n);
    vector<int> deg(n, 0);
    for (auto [a, b] : edges) {
        g[a].push_back(b);
        deg[b]++;
    }
    queue<int> q;
    for (int i = 0; i < n; i++)
        if (deg[i] == 0) q.push(i);
    vector<int> order;
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        order.push_back(v);
        for (int to : g[v])
            if (--deg[to] == 0) q.push(to);
    }
    return order;
}

int main() {
    vector<int> a = {3, 1, 4, 1, 5, 9, 2, 6};
    vector<ll> pre(a.size() + 1, 0);
    for (size_t i = 0; i < a.size(); i++) pre[i + 1] = pre[i] + a[i];
    cout << pre[5] - pre[2] << "\n";

    BIT b(8);
    for (int i = 0; i < 8; i++) b.add(i, a[i]);
    cout << b.range(2, 5) << "\n";
    b.add(3, 10);
    cout << b.range(2, 5) << "\n";

    auto p = sieve(30);
    for (int x : p) cout << x << " ";
    cout << "\n";

    cout << gcd(12, 18) << " " << lcm(4, 6) << "\n";

    ll lo = 0, hi = 1000000;
    while (hi - lo > 1) {
        ll mid = (lo + hi) / 2;
        if (mid * mid <= 1000) lo = mid;
        else hi = mid;
    }
    cout << lo << "\n";

    vector<int> xs = {100, 5, 100, 42, 5};
    vector<int> c = xs;
    sort(c.begin(), c.end());
    c.erase(unique(c.begin(), c.end()), c.end());
    for (int x : xs) cout << (lower_bound(c.begin(), c.end(), x) - c.begin()) << " ";
    cout << "\n";

    for (int v : topo(4, {{0, 1}, {0, 2}, {1, 3}, {2, 3}})) cout << v << " ";
    cout << "\n";

    int n = 4;
    int cnt = 0;
    for (int mask = 0; mask < (1 << n); mask++)
        if (__builtin_popcount(mask) == 2) cnt++;
    cout << cnt << "\n";
    return 0;
}
```

実行結果：

```
10
10
20
2 3 5 7 11 13 17 19 23 29 
6 12
31
2 0 2 1 0 
0 1 2 3 
6
```

| 処理 | 内容 |
| --- | --- |
| 累積和 | 区間の和をO(1)で求める。`pre[r] - pre[l]`（半開区間） |
| BIT（Fenwick木） | 1点の更新と区間の和をどちらもO(log N)で行う |
| エラトステネスの篩 | N以下の素数をO(N log log N)で列挙 |
| 答えの二分探索 | 条件を満たす最大値を探す。ここでは`mid*mid <= 1000`となる最大の整数（31） |
| 座標圧縮 | 大きな値を順位（0,1,2,…）に置き換える |
| トポロジカルソート | 辺の向きを守る並び順を作る |
| bit全探索 | 4個から2個選ぶ組合せは6通り |

## 実装のポイント

- **`INF`は`LLONG_MAX / 4`**のように余裕を持たせる。足し算であふれるのを防ぐ。
- ダイクストラの`if (dist > d[v]) continue;`で、**古い情報を捨てる**。
- ナップサックDPは、**重さの大きい方から小さい方へ**ループする。逆だと同じ品物を何度も使う。
- 篩のループは、`(ll)i * i <= n`と**`long long`に変換して**比べる。`int`だと、`i*i`があふれることがある。
- 二分探索は、`lo`（条件を満たす）と`hi`（満たさない）を決めて、**`hi - lo > 1`の間**繰り返す。

## 次に学ぶもの

| 分野 | 例 |
| --- | --- |
| データ構造 | セグメント木、遅延評価付きセグメント木 |
| グラフ | 最小全域木、強連結成分分解、最大流 |
| 数学 | 逆元、組合せ（nCr mod p）、中国剰余定理 |
| 文字列 | Z-algorithm、ローリングハッシュ、トライ木 |

[← 前へ](./02-stl.html)　[次：テンプレートとデバッグ →](./04-template-debug.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
