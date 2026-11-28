---
layout: default
title: 性能の考え方と最適化
parent: C言語：中上級テクニック
grand_parent: C言語
nav_order: 8
date: 2026-11-28
---

{% raw %}
# 性能の考え方と最適化

## 原則

1. **まず、正しく動くものを書く**。
2. **計測してから**、遅い部分を最適化する（**推測しない**）。
3. **アルゴリズムとデータ構造**の改善が、最も効果が大きい（O(n²) → O(n log n)）。
4. その次に、**メモリアクセス**（キャッシュ）を考える。
5. 最後に、**コンパイラオプション**や、細かい調整。

**以下の計測値は、すべて「この環境での一例」**（gcc 13、x86-64、Linux）です。CPU、コンパイラ、最適化で、結果は大きく変わります。

## 1. キャッシュと局所性

現代のCPUでは、**メモリアクセスの遅さが、性能のボトルネック**になりがちです。メモリは**キャッシュライン（通常64バイト）単位**で読まれるため、**連続した領域を、順に読む**と速くなります。

2次元配列を、**行優先（メモリの並び順）**と、**列優先（飛び飛び）**で走査して、比べてみます。

```c
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define N 4096

static double now_ms(void)
{
    struct timespec ts;
    timespec_get(&ts, TIME_UTC);
    return ts.tv_sec * 1000.0 + ts.tv_nsec / 1e6;
}

int main(void)
{
    int *m = malloc((size_t)N * N * sizeof(int));
    if (!m) return 1;
    for (size_t i = 0; i < (size_t)N * N; i++) m[i] = (int)(i & 7);

    long s1 = 0, s2 = 0;
    double t0 = now_ms();
    for (int i = 0; i < N; i++)            // 行優先：メモリの並び順に走査
        for (int j = 0; j < N; j++) s1 += m[(size_t)i * N + j];
    double t1 = now_ms();
    for (int j = 0; j < N; j++)            // 列優先：N 要素ずつ飛び飛びにアクセス
        for (int i = 0; i < N; i++) s2 += m[(size_t)i * N + j];
    double t2 = now_ms();

    printf("sum一致: %s\n", s1 == s2 ? "yes" : "no");
    printf("行優先: %.0f ms / 列優先: %.0f ms / 比: %.1f倍\n", t1 - t0, t2 - t1, (t2 - t1) / (t1 - t0));
    free(m);
    return 0;
}
```

**この環境での一例（`-O2`）**

```
sum一致: yes
行優先: 11 ms / 列優先: 157 ms / 比: 13.9倍
```

**同じ計算でも、アクセスの順序だけで、10倍以上**の差になりました。

### データ配置：AoSとSoA

| 方式 | 内容 | 向く場面 |
| --- | --- | --- |
| **AoS**（Array of Structures） | `struct P { float x, y, z; } p[N];` | 1つの要素の、全メンバを使うとき |
| **SoA**（Structure of Arrays） | `struct { float x[N], y[N], z[N]; }` | **特定のメンバだけを、大量に処理する**とき（キャッシュを無駄にしない。SIMDに向く） |

ゲームのエンジンや、数値計算で、使われる設計です。

## 2. 分岐予測

CPUは、`if`の結果を**先読み（予測）**して、命令を進めます。**予測が外れる**と、数十サイクルの遅延が出ます。

**ランダムなデータ**に対する条件分岐は、予測しにくく、**整列済みのデータ**は、予測が当たりやすい、という差が出ます。

```c
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

static double now_ms(void)
{
    struct timespec ts;
    timespec_get(&ts, TIME_UTC);
    return ts.tv_sec * 1000.0 + ts.tv_nsec / 1e6;
}

static int cmp(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }

static long sum_big(const int *a, int n)
{
    long s = 0;
    for (int r = 0; r < 100; r++)
        for (int i = 0; i < n; i++)
            if (a[i] >= 128) s += a[i];       // 条件分岐
    return s;
}

int main(void)
{
    enum { N = 100000 };
    static int a[N];
    srand(1);
    for (int i = 0; i < N; i++) a[i] = rand() % 256;

    double t0 = now_ms();
    long s1 = sum_big(a, N);
    double t1 = now_ms();
    qsort(a, N, sizeof(int), cmp);
    double t2 = now_ms();
    long s2 = sum_big(a, N);
    double t3 = now_ms();

    printf("結果一致: %s\n", s1 == s2 ? "yes" : "no");
    printf("未整列: %.1f ms / 整列済み: %.1f ms\n", t1 - t0, t3 - t2);
    (void)t2;
    return 0;
}
```

**この環境での一例**

| ビルド | 未整列 | 整列済み |
| --- | --- | --- |
| `-O0`（最適化なし） | 58.9 ms | 15.6 ms（約4倍速い） |
| `-O2` | 4.6 ms | 4.6 ms（**差がない**） |

`-O2`では、コンパイラが**分岐を、条件付き移動命令やベクトル命令に置き換え**、差が消えました。**最適化の結果は、コンパイラ次第**で、**手元の環境で、実測する**ことが重要です。

## 3. コンパイラの最適化

| オプション | 内容 |
| --- | --- |
| `-O0` | 最適化なし（デバッグ向け） |
| `-O1` / `-O2` | 一般的な最適化。**リリースの標準は`-O2`** |
| `-O3` | 積極的な最適化（ベクトル化など）。コードが大きくなる場合がある |
| `-Os` | サイズ優先 |
| `-march=native` | **実行するCPU向けの命令**（AVXなど）を使う。**他のCPUでは動かない場合がある** |
| `-flto` | リンク時最適化：ファイルをまたいだインライン化 |
| `-DNDEBUG` | `assert`を無効にする |

**最適化と、未定義動作**：`-O2`では、**未定義動作がないことを前提に、コードが変形**されます。`-O0`では動いたプログラムが、`-O2`で壊れる場合、**未定義動作を疑います**（`-fsanitize=undefined`で検出）。

## 4. 計測の方法

### 時間の計測

- `clock()`：CPU時間。`clock_gettime(CLOCK_MONOTONIC)`（POSIX）や、`timespec_get`（C11）：**経過時間**。
- **1回の測定では不安定**。**複数回繰り返して、最小値や中央値**を見る。**ウォームアップ**（最初の実行は遅い）も考慮する。
- コンパイラが、**結果を使わない計算を、消してしまう**ことがある。結果を出力するか、`volatile`を使う。

### プロファイラ

| ツール | 用途 |
| --- | --- |
| `perf`（Linux） | CPUの**どの関数が時間を使っているか**。`perf record ./app && perf report` |
| `gprof` | コンパイル時に`-pg`を付ける、古典的なプロファイラ |
| `valgrind --tool=callgrind` | 命令数ベースの詳細なプロファイル（遅いが、再現性が高い） |
| `valgrind --tool=cachegrind` | キャッシュミスの分析 |

## 5. 小さな最適化のテクニック

| テクニック | 内容 |
| --- | --- |
| **ループ内の不変計算の移動** | ループの外に出す（コンパイラが自動で行うことも多い） |
| **`strlen`をループ条件に書かない** | 毎回、計算される場合がある |
| **`static inline`** | 小さな関数のインライン展開（[マクロ](./macros.html)を参照） |
| **`restrict`** | 別名がないことを約束して、最適化を助ける（[ポインタの応用](./pointer-techniques.html)を参照） |
| **`__builtin_expect`**（GNU拡張） | 分岐の起こりやすさを伝える：`if (__builtin_expect(err, 0))` |
| **メモリ確保の削減** | ループの中の`malloc`を、事前確保や[アリーナ](./memory-techniques.html)にする |
| **I/Oのバッファリング** | 1文字ずつの`fputc`ではなく、まとめて`fwrite` |
| **`qsort`の比較関数** | 関数呼び出しのコストがある。大量なら、型に特化した自前のソートも検討 |

## 6. マルチスレッドの落とし穴：偽共有（false sharing）

**別々の変数でも、同じキャッシュラインにあると**、複数のコアが、**互いのキャッシュを無効化し合って遅くなります**。スレッドごとのカウンタを、**キャッシュライン（64バイト）にアライメント**して、離して配置します（[メモリ管理](./memory-techniques.html)の`alignas`）。

## 7. 心得

- **推測せずに、計測する**。
- **遅いのは、全体の数%のコード**（そこだけ最適化する）。
- **最適化の前に、テストを書く**（結果が変わっていないことを確認する）。
- **可読性を犠牲にする最適化は、効果と理由をコメントに残す**。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
