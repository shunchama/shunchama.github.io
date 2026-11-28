---
layout: default
title: Caffeine（高性能キャッシュ）
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 9
date: 2026-11-28
---

{% raw %}
# Caffeine（高性能キャッシュ）

**Javaの、高性能なインメモリキャッシュ**です。**サイズ上限、有効期限、自動読み込み、非同期、統計**に対応します。**Spring Bootのキャッシュ機能の、既定の候補**でもあります。Guava Cacheの後継として、設計されました。

| 項目 | 内容 |
| --- | --- |
| 座標 | `com.github.ben-manes.caffeine:caffeine` |
| 動作確認 | Caffeine 3.3.1、JDK 21 |
| 特徴 | **W-TinyLFU**という、ヒット率の高い追い出しアルゴリズム。高い並行性能 |

## 導入（Maven）

```xml
<dependency>
  <groupId>com.github.ben-manes.caffeine</groupId>
  <artifactId>caffeine</artifactId>
  <version>3.3.1</version>
</dependency>
```

## なぜキャッシュを使うのか

**重い処理（DBの検索、外部APIの呼び出し、複雑な計算）の結果を、メモリに保存**して、再利用します。ただし、**キャッシュは、古いデータを返す**リスクがあり、**メモリを使う**ため、**上限と有効期限の設計**が、必要です。

## 1. 基本の使い方

```java
import com.github.benmanes.caffeine.cache.*;
import java.time.Duration;
import java.util.concurrent.atomic.AtomicInteger;

public class CaffeineBasic {
    public static void main(String[] args) {
        AtomicInteger loads = new AtomicInteger();

        Cache<String, String> cache = Caffeine.newBuilder()
            .maximumSize(100)                          // 件数の上限（超えると、使われていないものから追い出す）
            .expireAfterWrite(Duration.ofMinutes(10))  // 書き込みから10分で期限切れ
            .recordStats()                             // 統計を記録
            .build();

        cache.put("a", "apple");
        System.out.println(cache.getIfPresent("a") + " " + cache.getIfPresent("zzz"));

        // get(key, 関数)：なければ、関数で計算して保存（同じキーは、同時に1回だけ計算される）
        String v1 = cache.get("b", k -> { loads.incrementAndGet(); return k.toUpperCase(); });
        String v2 = cache.get("b", k -> { loads.incrementAndGet(); return "再計算"; });
        System.out.println(v1 + " " + v2 + " / 計算回数=" + loads.get());

        System.out.println("推定サイズ=" + cache.estimatedSize());
        cache.invalidate("a");                         // 個別に無効化
        System.out.println(cache.getIfPresent("a"));

        var stats = cache.stats();
        System.out.println("ヒット=" + stats.hitCount() + " ミス=" + stats.missCount() + " ヒット率=" + String.format("%.2f", stats.hitRate()));
    }
}
```

**実行結果**

```
apple null
B B / 計算回数=1
推定サイズ=2
null
ヒット=2 ミス=3 ヒット率=0.40
```

## 2. LoadingCache：読み込み処理を、組み込む

**キャッシュに「読み込み方」を、持たせます**。呼び出し側は、`get(key)`だけを呼びます。

```java
import com.github.benmanes.caffeine.cache.*;
import java.util.concurrent.atomic.AtomicInteger;

public class LoadingDemo {
    static final AtomicInteger dbCalls = new AtomicInteger();

    static String loadFromDb(int id) {            // 重い処理の、代わり
        dbCalls.incrementAndGet();
        return "user-" + id;
    }

    public static void main(String[] args) {
        LoadingCache<Integer, String> users = Caffeine.newBuilder()
            .maximumSize(1_000)
            .build(LoadingDemo::loadFromDb);

        System.out.println(users.get(1) + " " + users.get(1) + " " + users.get(2));
        System.out.println("DBアクセス: " + dbCalls.get() + " 回");

        // 一括取得
        System.out.println(users.getAll(java.util.List.of(1, 2, 3)));
        System.out.println("DBアクセス: " + dbCalls.get() + " 回");
    }
}
```

**実行結果**

```
user-1 user-1 user-2
DBアクセス: 2 回
{1=user-1, 2=user-2, 3=user-3}
DBアクセス: 3 回
```

## 3. 有効期限と追い出しの方針

| 設定 | 内容 |
| --- | --- |
| `maximumSize(n)` | **件数の上限** |
| `maximumWeight(w)` + `weigher` | **重み（バイト数など）の上限** |
| `expireAfterWrite(d)` | **書き込みから、一定時間後**に期限切れ（データの鮮度の保証に） |
| `expireAfterAccess(d)` | **最後のアクセスから、一定時間後**に期限切れ |
| `expireAfter(Expiry)` | **エントリごとに、有効期限を動的に決める** |
| `refreshAfterWrite(d)` | **一定時間後に、バックグラウンドで再読み込み**（古い値を返しつつ、更新）。**`LoadingCache`のみ** |
| `weakKeys()` / `softValues()` | GCに回収を任せる（挙動が、予測しにくいので、通常は、サイズ上限が良い） |

```java
import com.github.benmanes.caffeine.cache.*;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicLong;

public class ExpireDemo {
    public static void main(String[] args) {
        // テストでは、時間を制御できる Ticker を渡す（実際に待たなくて済む）
        AtomicLong nanos = new AtomicLong();
        Cache<String, String> cache = Caffeine.newBuilder()
            .expireAfterWrite(10, TimeUnit.MINUTES)
            .ticker(nanos::get)
            .executor(Runnable::run)                  // 同期的に実行（テスト向け）
            .build();

        cache.put("k", "v");
        System.out.println("直後: " + cache.getIfPresent("k"));

        nanos.addAndGet(TimeUnit.MINUTES.toNanos(11));          // 11分、進める
        System.out.println("11分後: " + cache.getIfPresent("k"));
    }
}
```

**実行結果**

```
直後: v
11分後: null
```

## 4. 追い出されたときの、通知

```java
import com.github.benmanes.caffeine.cache.*;

public class RemovalDemo {
    public static void main(String[] args) {
        Cache<Integer, String> cache = Caffeine.newBuilder()
            .maximumSize(2)
            .executor(Runnable::run)
            .removalListener((Integer k, String v, RemovalCause cause) ->
                System.out.println("削除: " + k + " 理由=" + cause))
            .build();

        cache.put(1, "a");
        cache.put(2, "b");
        cache.invalidate(1);                      // 明示的な削除
        cache.put(3, "c");
        cache.put(4, "d");                        // 上限超過で追い出される
        cache.cleanUp();
    }
}
```

**実行結果**

```
削除: 1 理由=EXPLICIT
削除: 3 理由=SIZE
```

## 5. 非同期のキャッシュ

**読み込みが、非同期**（HTTP呼び出しなど）のとき、`AsyncLoadingCache`が、`CompletableFuture`を返します。

```java
import com.github.benmanes.caffeine.cache.*;
import java.util.concurrent.CompletableFuture;

public class AsyncDemo {
    public static void main(String[] args) {
        AsyncLoadingCache<String, Integer> cache = Caffeine.newBuilder()
            .maximumSize(100)
            .buildAsync(key -> key.length());              // 読み込み処理は、非同期に実行される

        CompletableFuture<Integer> f = cache.get("hello");
        System.out.println(f.join());
        System.out.println(cache.get("hello").join());      // 2回目は、キャッシュから
    }
}
```

**実行結果**

```
5
5
```

## 6. キャッシュ設計の指針

| 指針 | 内容 |
| --- | --- |
| **必ず上限を付ける** | `maximumSize`などを付けない**無制限のキャッシュは、メモリリーク**（[JVMと性能](../advanced/jvm-performance.html)を参照） |
| **有効期限（TTL）を決める** | **データがどれだけ古くても許されるか**を、業務で決める |
| **ヒット率を監視する** | `recordStats()`でメトリクス化する。**ヒット率が低い**なら、キャッシュの意味が薄い |
| **キャッシュのキーを、正しく設計する** | **イミュータブル**で、`equals`/`hashCode`が正しいもの |
| **`null`を、キャッシュするか** | Caffeineは、`null`を保存しない。「存在しない」を保存するなら、`Optional`などで表す |
| **更新時の無効化** | データを更新したら、**対応するキャッシュを、無効化**する（難しいので、TTLと併用） |
| **スタンピード対策** | 期限切れの瞬間に、**多数のスレッドが、同時に計算する**のを避ける（`get(key, 関数)`は、同じキーの計算を1つにまとめる） |
| **複数サーバー** | インメモリのキャッシュは、**サーバーごとに別**。**一貫性が必要**なら、**Redis**などの分散キャッシュ |

## 7. 他の選択肢

| ライブラリ | 内容 |
| --- | --- |
| **Guava Cache** | 古い。新規には、Caffeineを推奨 |
| **Ehcache** | 機能が豊富（ディスク、分散）。JCache対応 |
| **Redis**（Lettuce、Jedisなど） | **分散キャッシュ**。複数サーバーで、共有できる |
| **Spring Cache**（`@Cacheable`） | **アノテーションで、キャッシュを宣言**。実装に、Caffeineを選べる |

公式：<https://github.com/ben-manes/caffeine>（リンクは記憶に基づく）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
