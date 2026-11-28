---
layout: default
title: JVMと性能・診断
parent: Java：中上級テクニック
grand_parent: Java
nav_order: 7
date: 2026-11-28
---

{% raw %}
# JVMと性能・診断

## 1. JVMの仕組み（概要）

| 要素 | 内容 |
| --- | --- |
| **JIT（Just-In-Time）コンパイラ** | **頻繁に実行されるコード（ホットスポット）**を、**実行中に機械語へ**コンパイル。**最初は遅く、しばらく動くと速くなる**（ウォームアップ） |
| **ガベージコレクタ（GC）** | 使われなくなったオブジェクトを、自動で回収 |
| **ヒープ** | オブジェクトを置く領域。**世代別**（若い世代／古い世代）に管理される |
| **スタック** | スレッドごとの、メソッド呼び出しの領域 |
| **メタスペース** | クラスの情報 |

## 2. ガベージコレクタの選択

| GC | 特徴 | 向く場面 |
| --- | --- | --- |
| **G1**（既定） | 長い停止を避けるように設計された、バランス型 | **ほとんどのサーバーアプリ** |
| **ZGC** | **停止時間が、非常に短い**（ヒープが大きくても、数ミリ秒以下）。Java 21で、**世代別ZGC**に対応 | 低遅延が必要、大きなヒープ |
| **Shenandoah** | 低遅延（ZGCと同様の目的） | 低遅延 |
| **Parallel** | **スループット重視**（停止はあるが、全体の処理量が多い） | バッチ処理 |
| **Serial** | 単純。小さなヒープ | 小さなアプリ、コンテナ |

```bash
java -XX:+UseZGC -XX:+ZGenerational -Xmx4g -jar app.jar     # ZGC（Java 21）
java -XX:+UseG1GC -Xms2g -Xmx2g -jar app.jar                # G1（ヒープサイズを固定）
```

## 3. 主なJVMオプション

| オプション | 内容 |
| --- | --- |
| `-Xms` / `-Xmx` | ヒープの初期／最大サイズ（**サーバーでは同じ値にして**、拡張のコストを避けることが多い） |
| `-XX:MaxRAMPercentage=75` | **コンテナの、メモリ制限に対する割合**で、最大ヒープを決める |
| `-Xlog:gc*` | **GCのログ**を出力する |
| `-XX:+HeapDumpOnOutOfMemoryError` | **OOM時に、ヒープダンプを出力**（原因調査に必須） |
| `-XX:+ExitOnOutOfMemoryError` | OOM時に、プロセスを終了（再起動に任せる） |
| `-Xss` | スレッドのスタックサイズ |
| `-XX:+FlightRecorder`（`-XX:StartFlightRecording`） | **JFR**を有効にする |

**GCのチューニングは、最後の手段**です。**計測して、問題があるときだけ**、変更します。

## 4. 診断ツール（JDK付属）

| ツール | 用途 |
| --- | --- |
| `jps` | 実行中のJavaプロセスの一覧 |
| **`jcmd`** | **万能の診断コマンド**：`jcmd <pid> Thread.print`、`GC.heap_info`、`VM.flags`、`GC.heap_dump`、`JFR.start` |
| **`jstack`** | **スレッドダンプ**：デッドロック、ブロックしているスレッドの調査 |
| `jmap` | ヒープの統計、ダンプ（`jcmd`推奨） |
| `jstat` | GCの統計を、定期的に表示：`jstat -gc <pid> 1000` |
| **JFR（Java Flight Recorder）** | **本番でも使える、低オーバーヘッドのプロファイラ**。CPU、メモリ割り当て、ロック、I/O、GCを記録 |
| **JMC**（JDK Mission Control） | JFRのファイルを、GUIで解析する |
| `jfr` | JFRのファイルを、コマンドラインで集計する：`jfr summary rec.jfr` |

```bash
# 実行中のプロセスで、JFRを60秒間記録する
jcmd <pid> JFR.start duration=60s filename=rec.jfr
jfr print --events jdk.ExecutionSample rec.jfr | head
```

## 5. メモリリークの調査

Javaは、GCがあっても、**参照が残っているオブジェクトは回収されません**。よくある原因は、次のとおりです。

| 原因 | 例 |
| --- | --- |
| **静的なコレクション**に、どんどん追加する | `static Map<...> cache`（上限も、期限もない） |
| **リスナーやコールバックを、登録したまま**解除しない | イベントリスナー |
| **`ThreadLocal`を、クリアしない**（スレッドプールで、スレッドが再利用される） | `ThreadLocal.remove()`を呼ぶ |
| **クローズしない**リソース | ストリーム、接続 |
| **内部クラスが、外側のインスタンスを保持** | 非`static`の内部クラス、ラムダが`this`をキャプチャ |

```java
import java.lang.ref.WeakReference;
import java.util.*;

public class LeakDemo {
    // 悪い例：上限のないキャッシュ。登録されたオブジェクトは、永遠に回収されない
    static final Map<Integer, byte[]> CACHE = new HashMap<>();

    public static void main(String[] args) throws Exception {
        for (int i = 0; i < 5; i++) CACHE.put(i, new byte[1024]);
        System.out.println("キャッシュの要素数: " + CACHE.size() + "（削除しない限り残り続ける）");

        // 弱参照：他から参照されなくなれば、GCで回収される
        Object obj = new Object();
        WeakReference<Object> weak = new WeakReference<>(obj);
        System.out.println("参照中: " + (weak.get() != null));
        obj = null;
        System.gc();
        Thread.sleep(50);
        System.out.println("参照を外した後: " + (weak.get() != null ? "まだある（GCのタイミング次第）" : "回収された"));
    }
}
```

**実行結果**

```
キャッシュの要素数: 5（削除しない限り残り続ける）
参照中: true
参照を外した後: 回収された
```

**調査の流れ**：`-XX:+HeapDumpOnOutOfMemoryError`でダンプを取得 → **Eclipse MAT**や**VisualVM**で、**どのオブジェクトが、何に保持されているか（GCルートまでの経路）**を調べる。

**解決策**：キャッシュには、**上限と有効期限**を付ける（[Caffeine](../libs/caffeine.html)）。

## 6. マイクロベンチマークの落とし穴

**短いコードの性能を、単純なループで計測すると、結果が信用できない**ことが多くあります。

| 問題 | 内容 |
| --- | --- |
| **ウォームアップ不足** | 最初は、インタープリタ。JITが働いてから、速くなる |
| **デッドコード削除** | 結果を使わない計算を、JITが消してしまう |
| **定数の畳み込み** | 入力が定数だと、コンパイル時に計算される |
| **GC、他のプロセスの影響** | ばらつきが大きい |

**対策：JMH（Java Microbenchmark Harness）**を使います（OpenJDKが開発）。

```java
// JMH のベンチマークの例（pom.xml に、jmh-core と jmh-generator-annprocess を追加して、ビルドする）
@State(Scope.Thread)
@BenchmarkMode(Mode.AverageTime)
@OutputTimeUnit(TimeUnit.NANOSECONDS)
@Warmup(iterations = 3, time = 1)
@Measurement(iterations = 5, time = 1)
@Fork(1)
public class StringBench {
    String a = "hello", b = "world";

    @Benchmark
    public String plus() { return a + b; }

    @Benchmark
    public String builder() { return new StringBuilder().append(a).append(b).toString(); }
}
```

**JMHは、ウォームアップ、フォーク、結果の消費（`Blackhole`）を、自動で行います**。

## 7. 性能改善の、定石

| 対象 | 方法 |
| --- | --- |
| **アルゴリズム** | 計算量を下げる。**最も効果が大きい** |
| **オブジェクトの生成** | ループ内の不要な生成を避ける。**エスケープ解析**で、JITが消すこともある |
| **ボクシング** | `List<Integer>`より、`int[]`や、プリミティブ用のコレクション（Eclipse Collections、fastutil）。`IntStream`など |
| **文字列結合** | ループ内では、`StringBuilder`（単発の`+`は、JITが最適化する） |
| **正規表現** | **`Pattern.compile`は、1回だけ**（static finalに保持する） |
| **I/O** | バッファリングする。**まとめて読む**。必要なら、非同期に |
| **データベース** | **N+1問題**を避ける。インデックス。バッチ処理 |
| **ロック競合** | ロックの範囲を狭める。`ConcurrentHashMap`、`LongAdder`（カウンタの競合を減らす） |
| **起動時間** | **CDS（Class Data Sharing）**、**GraalVM Native Image**、**Project CRaC** |

## 8. 計測の順序

1. **何が遅いのか**を特定する（ログ、メトリクス）。
2. **プロファイラ**（JFR、async-profiler）で、**どこで時間／メモリを使っているか**を見る。
3. **仮説を立てて、1つだけ変更**する。
4. **同じ条件で、再計測**して、効果を確認する。

**推測で最適化しない**。**本番に近い負荷**（データ量、並行数）で、計測します。

## 9. 本番運用のためのチェックリスト

- **メトリクス**（Micrometer）：ヒープ使用量、GC時間、スレッド数、リクエストのレイテンシ。
- **OOM時のヒープダンプ**を、出力する設定にする。
- **GCログ**を、有効にしておく（オーバーヘッドは、小さい）。
- **コンテナでは、`-XX:MaxRAMPercentage`**で、メモリ制限を意識する。
- **スレッドダンプ**を、取れる手順（`jcmd`）を、用意しておく。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
