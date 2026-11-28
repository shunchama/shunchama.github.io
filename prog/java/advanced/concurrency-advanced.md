---
layout: default
title: java.util.concurrentの実践
parent: Java：中上級テクニック
grand_parent: Java
nav_order: 2
date: 2026-11-28
---

{% raw %}
# java.util.concurrentの実践

基本は[並行処理](../concurrency.html)で扱っています。ここでは、**実務で使う道具と、設計の考え方**を紹介します。

## 方針

1. **共有しない**（スレッドごとにデータを持つ、イミュータブルにする）。
2. 共有するなら、**高水準のクラス**（`BlockingQueue`、`ConcurrentHashMap`、`Atomic*`）を使う。
3. **`synchronized`や`Lock`を、直接使うのは最後**。

## 1. BlockingQueue：生産者・消費者

**空のとき`take`が待ち、満杯のとき`put`が待つ**キューです。`wait`/`notify`を自分で書く必要がなくなります。

```java
import java.util.concurrent.*;

public class ProducerConsumer {
    static final int POISON = -1;     // 終了の合図（ポイズンピル）

    public static void main(String[] args) throws Exception {
        BlockingQueue<Integer> queue = new ArrayBlockingQueue<>(3);     // 容量3：満杯になると put が待つ

        Thread producer = new Thread(() -> {
            try {
                for (int i = 1; i <= 10; i++) queue.put(i);
                queue.put(POISON);
            } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
        });

        long[] sum = {0};
        Thread consumer = new Thread(() -> {
            try {
                for (int v; (v = queue.take()) != POISON; ) sum[0] += v;
            } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
        });

        producer.start(); consumer.start();
        producer.join(); consumer.join();
        System.out.println("合計: " + sum[0]);
    }
}
```

**実行結果**

```
合計: 55
```

## 2. 同期のための部品

| クラス | 用途 |
| --- | --- |
| `CountDownLatch` | **N個の処理が終わるまで**、待つ（1回きり） |
| `CyclicBarrier` | **全員が揃うまで**待つ（繰り返し使える） |
| `Semaphore` | **同時に実行できる数を制限**する（接続数の制限など） |
| `Phaser` | 段階的に、参加者が入れ替わる同期 |
| `Exchanger` | 2つのスレッドが、データを交換する |

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

public class Sync {
    public static void main(String[] args) throws Exception {
        // CountDownLatch：3つのワーカーの完了を待つ
        CountDownLatch done = new CountDownLatch(3);
        AtomicInteger finished = new AtomicInteger();
        for (int i = 0; i < 3; i++) {
            Thread.startVirtualThread(() -> { finished.incrementAndGet(); done.countDown(); });
        }
        done.await();
        System.out.println("完了: " + finished.get());

        // Semaphore：同時に2つまで
        Semaphore sem = new Semaphore(2);
        AtomicInteger running = new AtomicInteger(), maxRunning = new AtomicInteger();
        try (ExecutorService ex = Executors.newFixedThreadPool(6)) {
            for (int i = 0; i < 6; i++) {
                ex.submit(() -> {
                    sem.acquireUninterruptibly();
                    try {
                        int now = running.incrementAndGet();
                        maxRunning.accumulateAndGet(now, Math::max);
                        Thread.sleep(20);
                        running.decrementAndGet();
                    } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
                    finally { sem.release(); }
                });
            }
        }
        System.out.println("同時実行の最大数: " + maxRunning.get());
    }
}
```

**実行結果**

```
完了: 3
同時実行の最大数: 2
```

## 3. ロック：`ReentrantLock`と`ReadWriteLock`

`synchronized`より**柔軟**です（タイムアウト付きの取得、公平性、条件変数が複数、など）。**`finally`で必ず`unlock`**します。

```java
import java.util.*;
import java.util.concurrent.locks.*;

public class Locks {
    // 読み込みが多く、書き込みが少ないデータ：複数の読み手が、同時に読める
    static class Cache {
        private final Map<String, String> map = new HashMap<>();
        private final ReadWriteLock rw = new ReentrantReadWriteLock();

        String get(String k) {
            rw.readLock().lock();
            try { return map.get(k); }
            finally { rw.readLock().unlock(); }
        }
        void put(String k, String v) {
            rw.writeLock().lock();
            try { map.put(k, v); }
            finally { rw.writeLock().unlock(); }
        }
    }

    public static void main(String[] args) throws Exception {
        Cache c = new Cache();
        c.put("a", "1");
        System.out.println(c.get("a"));

        ReentrantLock lock = new ReentrantLock();
        if (lock.tryLock()) {                    // 取れなければ、待たずに諦める
            try { System.out.println("ロックを取得"); }
            finally { lock.unlock(); }
        }
    }
}
```

**実行結果**

```
1
ロックを取得
```

**仮想スレッド（Java 21）と`synchronized`**：Java 21では、`synchronized`の中でブロックすると、仮想スレッドが、キャリアスレッドを固定（ピン留め）します。**長時間ブロックする処理には、`ReentrantLock`**が推奨されます。

## 4. ConcurrentHashMapの、アトミックな操作

**「取得して、変更して、書き戻す」を、1つの操作**で行います（競合しない）。

```java
import java.util.*;
import java.util.concurrent.*;

public class CHM {
    public static void main(String[] args) throws Exception {
        ConcurrentHashMap<String, Integer> counts = new ConcurrentHashMap<>();
        List<String> words = new ArrayList<>();
        for (int i = 0; i < 10000; i++) words.add("w" + (i % 4));

        try (ExecutorService ex = Executors.newFixedThreadPool(4)) {
            for (String w : words) {
                ex.submit(() -> counts.merge(w, 1, Integer::sum));        // アトミックに加算
            }
        }
        System.out.println(new TreeMap<>(counts));

        // computeIfAbsent：なければ作る（重い処理が、1回だけ実行される）
        ConcurrentHashMap<Integer, String> cache = new ConcurrentHashMap<>();
        System.out.println(cache.computeIfAbsent(1, k -> "computed-" + k));
        System.out.println(cache.computeIfAbsent(1, k -> "never"));
    }
}
```

**実行結果**

```
{w0=2500, w1=2500, w2=2500, w3=2500}
computed-1
computed-1
```

**悪い例**：`if (!map.containsKey(k)) map.put(k, v);`は、**確認と書き込みの間に、他のスレッドが割り込める**ため、競合します（`putIfAbsent`、`computeIfAbsent`を使う）。

## 5. 定期実行：ScheduledExecutorService

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Scheduled {
    public static void main(String[] args) throws Exception {
        ScheduledExecutorService ses = Executors.newScheduledThreadPool(1);
        AtomicInteger ticks = new AtomicInteger();
        CountDownLatch latch = new CountDownLatch(3);

        ScheduledFuture<?> f = ses.scheduleAtFixedRate(() -> {
            System.out.println("tick " + ticks.incrementAndGet());
            latch.countDown();
        }, 0, 50, TimeUnit.MILLISECONDS);

        latch.await();                    // 3回実行されるまで待つ
        f.cancel(false);
        ses.shutdown();
        System.out.println("停止");
    }
}
```

**実行結果**

```
tick 1
tick 2
tick 3
停止
```

| メソッド | 内容 |
| --- | --- |
| `schedule` | 一定時間後に、1回実行 |
| `scheduleAtFixedRate` | **開始時刻の間隔**を一定にする（処理が間隔より長いと、連続実行になる） |
| `scheduleWithFixedDelay` | **前の終了から、次の開始まで**の間隔を一定にする |

**定期タスクの中で例外が出ると、以降の実行が止まります**。必ず`try-catch`で包みます。

## 6. CompletableFutureの合成とタイムアウト

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.stream.*;

public class CfAdvanced {
    static CompletableFuture<Integer> fetch(int id, long delayMs) {
        return CompletableFuture.supplyAsync(() -> {
            try { Thread.sleep(delayMs); } catch (InterruptedException e) { throw new RuntimeException(e); }
            return id * 10;
        });
    }

    public static void main(String[] args) throws Exception {
        // 複数の非同期処理を、全部待って、結果をまとめる
        List<CompletableFuture<Integer>> fs = IntStream.rangeClosed(1, 4).mapToObj(i -> fetch(i, 30)).toList();
        CompletableFuture.allOf(fs.toArray(CompletableFuture[]::new)).join();
        System.out.println(fs.stream().map(CompletableFuture::join).toList());

        // 連鎖：結果に応じて、次の非同期処理を呼ぶ（thenCompose）
        System.out.println(fetch(1, 10).thenCompose(v -> fetch(v, 10)).join());

        // 最初に完了したものを採用
        Object first = CompletableFuture.anyOf(fetch(1, 200), fetch(2, 10)).join();
        System.out.println("最初に完了: " + first);

        // タイムアウト（Java 9以降）とフォールバック
        int r = fetch(9, 500).orTimeout(50, TimeUnit.MILLISECONDS).exceptionally(e -> -1).join();
        System.out.println("タイムアウト時: " + r);

        // 例外の扱い：handle は、成功と失敗の両方を処理する
        String msg = CompletableFuture.<Integer>supplyAsync(() -> { throw new IllegalStateException("boom"); })
            .handle((v, e) -> e == null ? "ok" : "失敗: " + e.getCause().getMessage()).join();
        System.out.println(msg);
    }
}
```

**実行結果**

```
[10, 20, 30, 40]
100
最初に完了: 20
タイムアウト時: -1
失敗: boom
```

**`CompletableFuture`の注意点**

- `supplyAsync`の既定は、**共通のForkJoinPool**。**ブロッキングI/O**は、専用の`Executor`を渡す（または、仮想スレッドを使う）。
- **例外は、握りつぶされやすい**。`exceptionally`か`handle`で、必ず処理する。
- **タイムアウト**（`orTimeout`、`completeOnTimeout`）を、設定する習慣をつける。

## 7. Fork/Join：再帰的な分割統治

大きな問題を、**小さな問題に分割して並列に解き**、結果を結合します（並列Streamの内部でも使用）。

```java
import java.util.concurrent.*;

public class ForkJoinDemo {
    static class SumTask extends RecursiveTask<Long> {
        final int[] a; final int lo, hi;
        SumTask(int[] a, int lo, int hi) { this.a = a; this.lo = lo; this.hi = hi; }

        @Override protected Long compute() {
            if (hi - lo <= 10_000) {                      // 小さければ、直接計算
                long s = 0;
                for (int i = lo; i < hi; i++) s += a[i];
                return s;
            }
            int mid = (lo + hi) >>> 1;
            SumTask left = new SumTask(a, lo, mid);
            left.fork();                                   // 左を、別スレッドで
            long right = new SumTask(a, mid, hi).compute(); // 右は、このスレッドで
            return left.join() + right;
        }
    }

    public static void main(String[] args) {
        int[] a = new int[1_000_000];
        for (int i = 0; i < a.length; i++) a[i] = i % 100;
        long sum = ForkJoinPool.commonPool().invoke(new SumTask(a, 0, a.length));
        System.out.println(sum);
    }
}
```

**実行結果**

```
49500000
```

## 8. スレッドの中断（interrupt）

スレッドを**強制終了する方法はありません**（`stop`は廃止）。**`interrupt()`で、中断を依頼**し、スレッド側が、**定期的に確認して終了**します。

```java
public class Interrupt {
    public static void main(String[] args) throws Exception {
        Thread t = new Thread(() -> {
            try {
                while (!Thread.currentThread().isInterrupted()) {
                    Thread.sleep(10);                    // sleep や wait は、中断されると例外を投げる
                }
            } catch (InterruptedException e) {
                // 中断の例外：状態をリセットして、後始末をして、終了する
                System.out.println("中断を受けて終了");
            }
        });
        t.start();
        Thread.sleep(50);
        t.interrupt();
        t.join();
    }
}
```

**実行結果**

```
中断を受けて終了
```

**`InterruptedException`を握りつぶさない**。捕まえたら、**終了処理をする**か、**`Thread.currentThread().interrupt()`で、状態を戻して**、上に伝えます。

## 9. Javaメモリモデルの要点

| 概念 | 内容 |
| --- | --- |
| **可視性** | あるスレッドの書き込みが、別のスレッドに**見える**とは限らない |
| **happens-before** | 「この操作は、あの操作より前に起きた」と**保証される関係** |
| `volatile` | 書き込みと読み込みの間に、happens-beforeが成立。**原子性は保証しない**（`i++`は不可） |
| `synchronized` / `Lock` | アンロックとロックの間に、happens-before |
| `Thread.start` / `join` | 開始前の書き込みは、子から見える。終了後の書き込みは、`join`した側から見える |
| **イミュータブル**（`final`フィールド） | 正しく構築されれば、**安全に公開**できる |

## 10. 設計の指針

- **ロックの範囲を、小さく**する。**ロックを持ったまま、I/Oや外部呼び出しをしない**。
- **ロックを取る順序を、統一**する（デッドロックを避ける）。
- **スレッドを直接作らず**、`ExecutorService`を使う。**使い終えたら、`shutdown`（または、`try-with-resources`）**。
- **スレッドセーフかどうか**を、クラスのドキュメントに書く。
- テストは、**繰り返し実行**して、**ストレスをかける**（再現しにくいため）。**jcstress**などのツールもある。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
