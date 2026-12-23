---
layout: default
title: 4. テンプレートとデバッグ
parent: C++：競技プログラミング
grand_parent: プログラミング
nav_order: 4
date: 2026-12-23
---

{% raw %}
# 4. テンプレートとデバッグ

## 提出用のテンプレート

よく使う略記をまとめた、**最小限のテンプレート**です。入力された数の中で、隣り合う差の最小値を求める例です。

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
#define rep(i, n) for (int i = 0; i < (int)(n); i++)
#define all(x) (x).begin(), (x).end()
template <class T> bool chmin(T &a, T b) { return b < a ? (a = b, true) : false; }
template <class T> bool chmax(T &a, T b) { return a < b ? (a = b, true) : false; }
const ll MOD = 1000000007LL;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> a(n);
    rep(i, n) cin >> a[i];
    sort(all(a));
    ll best = LLONG_MAX;
    rep(i, n - 1) chmin(best, a[i + 1] - a[i]);
    cout << best << "\n";
    return 0;
}
```

実行例（入力 `5` と `10 3 7 20 8`）：

```
1
```

| 記述 | 意味 |
| --- | --- |
| `#include <bits/stdc++.h>` | 標準ライブラリをまとめて読み込む（GCC向け） |
| `using ll = long long;` | 長い型名の短縮 |
| `rep(i, n)` | `for (int i = 0; i < n; i++)` の略 |
| `all(x)` | `x.begin(), x.end()` の略 |
| `chmin` / `chmax` | 小さければ更新、大きければ更新 |

> `bits/stdc++.h`は、**GCC独自のヘッダ**で、環境によっては使えません。AtCoderなどのGCCを使う大会では問題ありません。マクロの多用は、**読みにくさ**にもつながるので、自分が読める範囲にとどめるのが無難です。

## コンパイルオプション

| オプション | 用途 |
| --- | --- |
| `-std=c++17` | C++17を使う |
| `-O2` | 最適化（提出環境と近づける） |
| `-Wall -Wextra` | 警告を出す。**型の不一致や未使用変数に気づける** |
| `-fsanitize=address,undefined` | 範囲外アクセスや未定義動作を実行時に検出 |
| `-D_GLIBCXX_DEBUG` | `vector`などの範囲外アクセスを検出 |

## 範囲外アクセスを検出する

次のコードは要素3個の`vector`に、4番目を書き込んでいます。

```cpp
#include <bits/stdc++.h>
using namespace std;
int main() {
    vector<int> v(3);
    for (int i = 0; i <= 3; i++) v[i] = i;
    cout << v[0] << "\n";
}
```

普通に実行すると、**何も起きないように見える**ことがあります。しかし、**`-fsanitize=address`**を付けると、次のように検出されます。

```
ERROR: AddressSanitizer: heap-buffer-overflow
WRITE of size 4 ...
```

`-D_GLIBCXX_DEBUG`でも、`attempt to subscript container with out-of-bounds index 3`と表示されました。**提出前の手元の確認では、これらを付けて、小さい入力を流す**と、バグを早く見つけられます。

## デバッグの進め方

1. **小さな入力**を自分で作り、手計算した答えと比べる。
2. **愚直な解法**（遅くても確実なもの）を書き、**ランダムな入力で、両方の答えを比べる**。
3. 食い違った最小の入力を見て、原因を探す。
4. 提出前に、`-fsanitize`付きでも一度動かす。

[← 前へ](./03-algorithms.html)　[次：落とし穴 →](./05-pitfalls.html)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
