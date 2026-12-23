---
layout: default
title: 2. STL早見表
parent: C++：競技プログラミング
grand_parent: プログラミング
nav_order: 2
date: 2026-12-23
---

{% raw %}
# 2. STL早見表（コンテナとアルゴリズム）

## コンテナ

| コンテナ | 用途 | 主な操作 |
| --- | --- | --- |
| `vector<T>` | 可変長配列 | `push_back` `size` `back` `pop_back` |
| `deque<T>` | 両端キュー | `push_front` `push_back` `front` `back` |
| `queue<T>` / `stack<T>` | キュー・スタック | `push` `pop` `front`/`top` |
| `priority_queue<T>` | 優先度付きキュー（**最大値が先頭**） | `push` `top` `pop` |
| `set<T>` / `map<K,V>` | 整列済みの集合・連想配列 | `lower_bound` `insert` `erase` `count` |
| `unordered_map` / `unordered_set` | ハッシュ版（順序なし） | `count` `[]` |
| `pair` / `tuple` | まとまった値 | `first` `second` `get<i>` |
| `bitset<N>` | ビット列 | `count` `set` `test` |

## アルゴリズム（`<algorithm>`）

| 関数 | 内容 |
| --- | --- |
| `sort(a.begin(), a.end())` | 整列（`O(N log N)`） |
| `reverse` | 反転 |
| `lower_bound` / `upper_bound` | 二分探索（x以上の最初／xより大きい最初） |
| `binary_search` | 存在するか |
| `max_element` / `min_element` | 最大・最小の位置 |
| `accumulate` | 合計（`<numeric>`） |
| `unique` | 隣り合う重複を除く（`erase`と組み合わせる） |
| `next_permutation` | 次の順列に並べ替える |
| `gcd` / `lcm` | 最大公約数・最小公倍数（C++17） |
| `__builtin_popcount` | 1のbitの数（GCC・Clang） |

## 動かして確認

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    vector<int> v = {5, 3, 8, 1, 9, 2};
    sort(v.begin(), v.end());
    for (int x : v) cout << x << " ";
    cout << "\n";
    cout << binary_search(v.begin(), v.end(), 8) << " "
         << (lower_bound(v.begin(), v.end(), 4) - v.begin()) << " "
         << (upper_bound(v.begin(), v.end(), 8) - v.begin()) << "\n";
    reverse(v.begin(), v.end());
    cout << v.front() << " " << *max_element(v.begin(), v.end()) << "\n";

    vector<int> f(5, -1);
    cout << f[0] << f[4] << "\n";

    deque<int> dq;
    dq.push_back(1); dq.push_back(2); dq.push_front(0);
    cout << dq.front() << " " << dq.back() << " " << dq.size() << "\n";

    priority_queue<int> mx;
    mx.push(3); mx.push(10); mx.push(7);
    cout << mx.top() << "\n";
    priority_queue<int, vector<int>, greater<int>> mn;
    mn.push(3); mn.push(10); mn.push(7);
    cout << mn.top() << "\n";

    map<string, int> cnt;
    for (string s : {"a", "b", "a", "c", "b", "a"}) cnt[s]++;
    for (auto &[k, c] : cnt) cout << k << "=" << c << " ";
    cout << "\n";

    set<int> s = {4, 8, 15, 16};
    auto it = s.lower_bound(9);
    cout << *it << " " << *prev(it) << " " << *s.begin() << "\n";

    unordered_map<int, int> um;
    um[1] = 10;
    cout << um.count(1) << um.count(2) << "\n";

    pair<int, string> p = {2, "x"};
    tuple<int, int, int> t = {1, 2, 3};
    cout << p.first << p.second << get<2>(t) << "\n";

    cout << __builtin_popcount(255) << " " << __builtin_ctzll(8) << "\n";
    cout << INT_MAX << " " << LLONG_MAX << "\n";
    cout << ((-7) % 3) << " " << (((-7) % 3) + 3) % 3 << "\n";

    string str = "abc";
    reverse(str.begin(), str.end());
    cout << str << "\n";

    vector<int> w = {1, 2, 3};
    do {
        cout << w[0] << w[1] << w[2] << " ";
    } while (next_permutation(w.begin(), w.end()));
    cout << "\n";
    return 0;
}
```

実行結果：

```
1 2 3 5 8 9 
1 3 5
9 9
-1-1
0 2 3
10
3
a=3 b=2 c=1 
15 8 4
10
2x3
8 3
2147483647 9223372036854775807
-1 2
cba
123 132 213 231 312 321 
```

## 使い分けのコツ

- **最小値を先に取りたい**ときは、`priority_queue<int, vector<int>, greater<int>>`。既定は最大値が先頭。
- **「x以上で最小」**は、`set`の`lower_bound`か、整列済み`vector`への`lower_bound`。
- `map`の`[]`は、**存在しないキーを見ただけで要素が作られる**。存在確認は`count`か`find`で行う。
- **負の数の剰余**は、`%`だと負になる。`((a % m) + m) % m`で0以上にそろえる。出力の`-1 2`のとおり。
- `unordered_map`は、**入力によっては、遅くなる（衝突を狙われる）**ことがあるとよく言われる。心配なら、`map`を使う。（一般的な注意で、この環境では確認していません。）

## 構造化束縛（C++17）

`for (auto &[k, c] : cnt)`のように、**pairやmapの要素を名前を付けて取り出せます**。上のコードでも使っています。

[← 前へ](./01-io.html)　[次：アルゴリズム →](./03-algorithms.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
