---
layout: default
title: 並行処理
parent: Java：基礎
grand_parent: Java
nav_order: 12
date: 2026-11-28
---

{% raw %}
# 並行処理

複数の処理を、**同時に**進める仕組みです。難しい分野なので、**基本と、よくある落とし穴**を押さえます。

## スレッドの基本

```java
public class ThreadDemo {
    public static void main(String[] args) throws InterruptedException {
        Thread t = new Thread(() -> {
            System.out.println("別スレッドで実行: " + Thread.currentThread().getName());
        }, "worker-1");
        t.start();
        t.join();                    // 終了を待つ
        System.out.println("main に戻った");
    }
}
```

**実行結果**

```
別スレッドで実行: worker-1
main に戻った
```

## 共有データの競合（データ競合）

複数のスレッドが、**同じ変数を同時に更新**すると、結果が不正になります。

```java
public class RaceDemo {
    static int unsafeCount = 0;
    static int safeCount = 0;
    static final Object lock = new Object();

    public static void main(String[] args) throws InterruptedException {
        Runnable r = () -> {
            for (int i = 0; i < 100_000; i++) {
                unsafeCount++;                          // 競合する（読み・加算・書き込みが分割される）
                synchronized (lock) { safeCount++; }    // 排他制御
            }
        };
        Thread a = new Thread(r), b = new Thread(r);
        a.start(); b.start();
        a.join(); b.join();

        System.out.println("安全: " + safeCount);                          // 常に200000
        System.out.println("不正の可能性: " + (unsafeCount == 200_000 ? "たまたま一致" : "値が不正"));
    }
}
```

**実行結果**

```
安全: 200000
不正の可能性: 値が不正
```

（`unsafeCount`の結果は、実行のたびに変わる可能性があります。）

## `synchronized`と`Atomic`

| 手段 | 内容 |
| --- | --- |
| `synchronized` | ブロックやメソッドを、**同時に1スレッドだけ**が実行できるようにする |
| `AtomicInteger`など | **ロックなしで**、安全に加算などができる |
| `ConcurrentHashMap` | スレッドセーフなマップ |
| `volatile` | 変数の変更を、他のスレッドに確実に見せる（原子性は保証しない） |

```java
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.ConcurrentHashMap;

public class AtomicDemo {
    public static void main(String[] args) throws InterruptedException {
        AtomicInteger counter = new AtomicInteger();
        ConcurrentHashMap<String, Integer> map = new ConcurrentHashMap<>();

        Runnable r = () -> {
            for (int i = 0; i < 100_000; i++) {
                counter.incrementAndGet();
                map.merge("count", 1, Integer::sum);
            }
        };
        Thread a = new Thread(r), b = new Thread(r);
        a.start(); b.start();
        a.join(); b.join();
        System.out.println(counter.get() + " " + map.get("count"));
    }
}
```

**実行結果**

```
200000 200000
```

## ExecutorService（スレッドプール）

スレッドを直接作るのではなく、**スレッドプール**に、タスクを渡します。

```java
import java.util.*;
import java.util.concurrent.*;

public class ExecutorDemo {
    public static void main(String[] args) throws Exception {
        try (ExecutorService pool = Executors.newFixedThreadPool(4)) {     // Java 19以降は、try-with-resources が使える
            List<Future<Integer>> futures = new ArrayList<>();
            for (int i = 1; i <= 5; i++) {
                final int n = i;
                futures.add(pool.submit(() -> n * n));          // 結果を返すタスク
            }
            int sum = 0;
            for (Future<Integer> f : futures) sum += f.get();   // 結果を待つ
            System.out.println("2乗の合計: " + sum);
        }
    }
}
```

**実行結果**

```
2乗の合計: 55
```

## CompletableFuture（非同期処理の組み合わせ）

```java
import java.util.concurrent.CompletableFuture;

public class CfDemo {
    public static void main(String[] args) {
        CompletableFuture<Integer> a = CompletableFuture.supplyAsync(() -> 10);
        CompletableFuture<Integer> b = CompletableFuture.supplyAsync(() -> 20);

        CompletableFuture<Integer> sum = a.thenCombine(b, Integer::sum);
        CompletableFuture<String> text = sum.thenApply(v -> "合計は " + v);
        System.out.println(text.join());

        CompletableFuture<Integer> failing = CompletableFuture.supplyAsync(() -> {
            throw new IllegalStateException("失敗");
        });
        System.out.println(failing.exceptionally(e -> -1).join());    // エラー時の代替値
    }
}
```

**実行結果**

```
合計は 30
-1
```

## 仮想スレッド（Java 21）

**数千・数万のスレッドを、軽量に**作れる機能です。待ち時間の多い処理（通信、ファイルなど）を、**1リクエスト1スレッド**の単純な書き方で、大量にさばけます。

```java
import java.util.concurrent.*;
import java.util.concurrent.atomic.AtomicInteger;

public class VirtualDemo {
    public static void main(String[] args) throws Exception {
        AtomicInteger done = new AtomicInteger();
        try (ExecutorService ex = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < 10_000; i++) {
                ex.submit(() -> {
                    Thread.sleep(10);               // 待ち時間（スレッドは、ほかの仮想スレッドに譲られる）
                    done.incrementAndGet();
                    return null;
                });
            }
        }   // close() で、すべての完了を待つ
        System.out.println("完了: " + done.get());
    }
}
```

**実行結果**

```
完了: 10000
```

## 心得

- **可能なら、共有しない**（イミュータブルなオブジェクトを使う）。
- **自分でスレッドを管理せず、`ExecutorService`や`CompletableFuture`を使う**。
- **デッドロック**（互いに相手のロックを待つ）に注意する。ロックを取る順序を、一定にする。
- テストでは、**実行のたびに結果が変わるバグ**が出ることがある。**再現しにくい**ので、設計で防ぐ。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
