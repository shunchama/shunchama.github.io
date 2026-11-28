---
layout: default
title: Resilience4j（リトライ・サーキットブレーカー）
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 11
date: 2026-11-28
---

{% raw %}
# Resilience4j（リトライ・サーキットブレーカー）

**外部サービスの呼び出しが、失敗・遅延したとき**に、**システム全体を守る**ための、**耐障害性（レジリエンス）**のパターンを実装した、軽量なライブラリです。**関数型のAPI**で、ラムダを包みます。

| 項目 | 内容 |
| --- | --- |
| 座標 | `io.github.resilience4j:resilience4j-retry`、`resilience4j-circuitbreaker`など |
| 動作確認 | Resilience4j 2.4.0、JDK 21 |
| モジュール | **Retry**、**CircuitBreaker**、**RateLimiter**、**Bulkhead**、**TimeLimiter**、**Cache** |

## なぜ必要か

分散システムでは、**外部の呼び出しは、必ず失敗する**ものとして設計します。

| 問題 | 対策 |
| --- | --- |
| **一時的な障害**（ネットワークの瞬断） | **リトライ**（再試行） |
| **障害が続いている**相手に、呼び続けて、**自分まで、スレッドが枯渇する** | **サーキットブレーカー**（一定時間、呼び出しを遮断する） |
| **遅い**呼び出し | **タイムアウト**（TimeLimiter） |
| **過負荷** | **レートリミッタ**、**Bulkhead**（同時実行数の制限） |

## 導入（Maven）

```xml
<dependency>
  <groupId>io.github.resilience4j</groupId>
  <artifactId>resilience4j-retry</artifactId>
  <version>2.4.0</version>
</dependency>
<dependency>
  <groupId>io.github.resilience4j</groupId>
  <artifactId>resilience4j-circuitbreaker</artifactId>
  <version>2.4.0</version>
</dependency>
```

Spring Bootでは、`resilience4j-spring-boot3`で、**アノテーション**（`@Retry`、`@CircuitBreaker`）と、**設定ファイル**で使えます。

## 1. Retry：リトライ

```java
import io.github.resilience4j.retry.*;
import java.time.Duration;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Supplier;

public class RetryDemo {
    public static void main(String[] args) {
        AtomicInteger attempts = new AtomicInteger();

        // 不安定な呼び出し：最初の2回は失敗、3回目で成功
        Supplier<String> flaky = () -> {
            int n = attempts.incrementAndGet();
            if (n < 3) throw new IllegalStateException("一時的なエラー #" + n);
            return "成功（" + n + " 回目）";
        };

        RetryConfig config = RetryConfig.custom()
            .maxAttempts(5)                                        // 最大5回
            .waitDuration(Duration.ofMillis(10))                   // 待ち時間
            .retryExceptions(IllegalStateException.class)          // この例外のときだけ、リトライ
            .build();
        Retry retry = Retry.of("demo", config);

        Supplier<String> decorated = Retry.decorateSupplier(retry, flaky);   // 関数を、リトライ付きに包む
        System.out.println(decorated.get());
        System.out.println("試行回数: " + attempts.get());

        // 全部失敗した場合
        AtomicInteger n2 = new AtomicInteger();
        Retry retry2 = Retry.of("fail", RetryConfig.custom().maxAttempts(3).waitDuration(Duration.ofMillis(1)).build());
        try {
            Retry.decorateSupplier(retry2, () -> { n2.incrementAndGet(); throw new RuntimeException("ずっと失敗"); }).get();
        } catch (RuntimeException e) {
            System.out.println("最終的に失敗: " + e.getMessage() + " / 試行 " + n2.get() + " 回");
        }
    }
}
```

**実行結果**

```
成功（3 回目）
試行回数: 3
最終的に失敗: ずっと失敗 / 試行 3 回
```

**リトライの設計の注意点**

- **リトライしてよい操作だけ**（**冪等**な操作。課金など、2回実行すると困る処理は、**冪等キー**を使う）。
- **すぐに再試行しない**：**待ち時間**を置く。**指数バックオフ**（待ち時間を、倍々にする）と、**ジッタ**（ランダムなばらつき）を加えると、**一斉の再試行による負荷の集中**を避けられる。
- **リトライしても、無駄なエラー**（`400`、認証エラー）は、**リトライしない**（`retryExceptions` / `ignoreExceptions`）。
- **上限回数と、全体のタイムアウト**を、決める。

```java
RetryConfig config = RetryConfig.custom()
    .maxAttempts(5)
    .intervalFunction(IntervalFunction.ofExponentialRandomBackoff(100, 2.0, 0.5))   // 100ms、×2、ジッタ50%
    .build();
```

## 2. CircuitBreaker：サーキットブレーカー

電気の**ブレーカー**のように、**失敗が続く相手への呼び出しを、遮断**します。**状態**は、3つです。

| 状態 | 内容 |
| --- | --- |
| **CLOSED**（閉） | 通常。呼び出しを通す。**失敗率を、監視** |
| **OPEN**（開） | **失敗率が、しきい値を超えた**。**呼び出しを、即座に拒否**（相手に、負荷をかけない） |
| **HALF_OPEN**（半開） | **一定時間後に、少数の呼び出しを、試しに通す**。成功すれば、CLOSEDへ。失敗すれば、再びOPEN |

```java
import io.github.resilience4j.circuitbreaker.*;
import java.time.Duration;
import java.util.function.Supplier;

public class CircuitBreakerDemo {
    static boolean serviceDown = true;

    public static void main(String[] args) throws Exception {
        CircuitBreakerConfig config = CircuitBreakerConfig.custom()
            .slidingWindowType(CircuitBreakerConfig.SlidingWindowType.COUNT_BASED)
            .slidingWindowSize(4)                                    // 直近4回の呼び出しで、判定
            .minimumNumberOfCalls(4)
            .failureRateThreshold(50)                                // 失敗率が50%以上で、OPEN
            .waitDurationInOpenState(Duration.ofMillis(100))         // OPEN から、HALF_OPEN になるまでの時間
            .permittedNumberOfCallsInHalfOpenState(2)
            .build();
        CircuitBreaker cb = CircuitBreaker.of("backend", config);

        Supplier<String> call = () -> {
            if (serviceDown) throw new IllegalStateException("相手がダウン");
            return "OK";
        };
        Supplier<String> guarded = CircuitBreaker.decorateSupplier(cb, call);

        // 失敗が続くと、OPEN になる
        for (int i = 1; i <= 6; i++) {
            try {
                guarded.get();
            } catch (CallNotPermittedException e) {
                System.out.println(i + ": 遮断中（相手を呼ばずに、即座に失敗） state=" + cb.getState());
            } catch (Exception e) {
                System.out.println(i + ": 失敗 state=" + cb.getState());
            }
        }

        // 一定時間後、相手が復旧していれば、HALF_OPEN を経て、CLOSED に戻る
        Thread.sleep(150);
        serviceDown = false;
        System.out.println("待機後: " + guarded.get() + " state=" + cb.getState());
        System.out.println(guarded.get() + " state=" + cb.getState());
    }
}
```

**実行結果**

```
1: 失敗 state=CLOSED
2: 失敗 state=CLOSED
3: 失敗 state=CLOSED
4: 失敗 state=OPEN
5: 遮断中（相手を呼ばずに、即座に失敗） state=OPEN
6: 遮断中（相手を呼ばずに、即座に失敗） state=OPEN
待機後: OK state=HALF_OPEN
OK state=CLOSED
```

## 3. 組み合わせ：Retry + CircuitBreaker + フォールバック

**関数を、何重にも包みます**。順序が重要です。**一般的には、内側から、`Bulkhead` → `TimeLimiter` → `CircuitBreaker` → `Retry`**の順に、**外側ほど後**に適用する構成が使われます（**Retryが、CircuitBreakerの外側**にあると、遮断中は、リトライしない）。

```java
import io.github.resilience4j.circuitbreaker.CircuitBreaker;
import io.github.resilience4j.retry.*;
import java.time.Duration;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.function.Supplier;

public class ComposeDemo {

    // フォールバック：最終手段として、既定値を返す
    static <T> T withFallback(Supplier<T> s, T fallback) {
        try { return s.get(); } catch (RuntimeException e) { return fallback; }
    }

    public static void main(String[] args) {
        AtomicInteger calls = new AtomicInteger();
        Supplier<String> unstable = () -> {
            if (calls.incrementAndGet() < 3) throw new IllegalStateException("失敗");
            return "取得できた";
        };

        Retry retry = Retry.of("r", RetryConfig.custom().maxAttempts(3).waitDuration(Duration.ofMillis(1)).build());
        CircuitBreaker cb = CircuitBreaker.ofDefaults("c");

        // 内側から順に、包んでいく：呼び出し → サーキットブレーカー → リトライ → フォールバック
        Supplier<String> inner = CircuitBreaker.decorateSupplier(cb, unstable);
        Supplier<String> retried = Retry.decorateSupplier(retry, inner);
        System.out.println(withFallback(retried, "既定値（フォールバック）") + " / 呼び出し回数=" + calls.get());

        // 常に失敗する場合は、フォールバックが使われる
        Retry retry2 = Retry.of("r2", RetryConfig.custom().maxAttempts(2).waitDuration(Duration.ofMillis(1)).build());
        Supplier<String> alwaysFail = Retry.decorateSupplier(retry2, () -> { throw new RuntimeException("常に失敗"); });
        System.out.println(withFallback(alwaysFail, "既定値（フォールバック）"));
    }
}
```

**実行結果**

```
取得できた / 呼び出し回数=3
既定値（フォールバック）
```

**`Decorators`ビルダー**（`resilience4j-all`モジュール）を使うと、`Decorators.ofSupplier(...).withCircuitBreaker(cb).withRetry(retry).withFallback(...).decorate()`のように、**流れるように**、書けます。

## 4. 他のモジュール

| モジュール | 内容 |
| --- | --- |
| **RateLimiter** | **一定時間あたりの、呼び出し回数を制限**（自分が、外部APIのレート制限を守る／自分のAPIを守る） |
| **Bulkhead** | **同時実行数を制限**して、**1つの障害が、他に波及しない**ようにする（船の隔壁の意味） |
| **TimeLimiter** | **非同期処理**（`CompletableFuture`）の、**タイムアウト** |
| **Cache** | JCacheによる、キャッシュ |

## 5. 運用の観点

- **メトリクスを監視する**：Micrometerと連携して、**CircuitBreakerの状態、失敗率、リトライ回数**を可視化する。
- **フォールバックの設計**：**古いキャッシュを返す、既定値を返す、機能を縮退する**（その機能だけ止めて、全体は動かす）。
- **設定値は、実測に基づいて調整**する（しきい値、待ち時間）。
- **テスト**：**障害を、意図的に起こして**（カオスエンジニアリング）、**期待通りに動くか**を確認する。

## 6. 他の選択肢

| | 内容 |
| --- | --- |
| **Spring Retry** | Springの`@Retryable`。リトライのみ |
| **Failsafe** | 軽量。同様のパターンを、実装 |
| **Netflix Hystrix** | **メンテナンスモード**（新規利用は、非推奨）。Resilience4jが、後継 |
| **Service Mesh**（Istio、Envoy） | **インフラ側**で、リトライやサーキットブレーカーを実現（アプリのコードは、変更不要） |

公式：<https://resilience4j.readme.io/>、<https://github.com/resilience4j/resilience4j>（リンクは記憶に基づく）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
