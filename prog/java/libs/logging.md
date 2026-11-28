---
layout: default
title: ロギング（SLF4JとLogback）
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 6
date: 2026-11-28
---

{% raw %}
# ロギング（SLF4JとLogback）

**`System.out.println`を、本番のログに使わない**のが、基本です。**ログレベル、出力先、書式、ローテーション**を制御できる、ロギングライブラリを使います。

## 全体像

Javaのロギングは、**API（ファサード）と、実装を分ける**構造です。

| 役割 | ライブラリ |
| --- | --- |
| **API（ファサード）** | **SLF4J**（Simple Logging Facade for Java）。コードは、これだけに依存する |
| **実装（バックエンド）** | **Logback**、**Log4j 2**、`java.util.logging`、`slf4j-simple`（簡易） |

**ライブラリは、SLF4Jだけに依存し、アプリケーションが、実装を選ぶ**のが、慣習です（ログの設定が、アプリ側に集約される）。

| 項目 | 内容 |
| --- | --- |
| 動作確認 | SLF4J 2.0.17、Logback 1.5.18、JDK 21 |
| 注意 | **Log4j 2の過去の脆弱性（Log4Shell、2021年）**を踏まえ、**バージョンを最新に保つ** |

## 導入（Maven）

```xml
<!-- Logback を使う場合：SLF4J の API も、推移的に入る -->
<dependency>
  <groupId>ch.qos.logback</groupId>
  <artifactId>logback-classic</artifactId>
  <version>1.5.18</version>
</dependency>
```

## 1. ログの書き方

```java
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class LogDemo {
    private static final Logger log = LoggerFactory.getLogger(LogDemo.class);     // クラスごとに、1つ

    public static void main(String[] args) {
        System.setProperty("org.slf4j.simpleLogger.logFile", "System.out");       // このデモは、標準出力に出す
        System.setProperty("org.slf4j.simpleLogger.showDateTime", "false");
        System.setProperty("org.slf4j.simpleLogger.defaultLogLevel", "debug");

        log.debug("デバッグ情報");
        log.info("ユーザー {} が、{} 件を処理しました", "taro", 3);              // {} に、引数が入る
        log.warn("残りの容量が少ない");
        try {
            Integer.parseInt("abc");
        } catch (NumberFormatException e) {
            log.error("変換に失敗: input={}", "abc", e);                          // 最後の引数が、例外なら、スタックトレースも出る
        }
    }
}
```

（`slf4j-simple`は、簡易な実装です。上の設定は、デモのための、システムプロパティです。実務では、Logbackの設定ファイルを使います。）

## 2. ログレベル

| レベル | 用途 |
| --- | --- |
| `TRACE` | **非常に詳細**（通常は、無効） |
| `DEBUG` | 開発時の詳細な情報（本番では、通常、無効） |
| `INFO` | **正常な処理の、節目**（起動、リクエストの完了など） |
| `WARN` | **異常ではないが、注意が必要**（リトライした、非推奨の機能の利用） |
| `ERROR` | **処理が失敗した**（調査・対応が必要） |

**ログの指針**

- **`{}`のプレースホルダ**を使う。`"a" + b`の連結は、**ログが無効でも、文字列が作られる**ため、無駄になる。
- **例外は、最後の引数に渡す**（スタックトレースが、出力される）。`e.getMessage()`だけを出さない。
- **ログに、機密情報**（パスワード、トークン、個人情報、カード番号）を**出さない**。
- **例外を、ログに出して、再度投げる**のは、**二重にログが出る**ため、避ける（**どちらか1か所**で）。
- **重い計算が必要なログ**は、`log.isDebugEnabled()`、またはラムダ（`log.atDebug().log(() -> ...)`、SLF4J 2.x）で守る。

## 3. Logbackの設定（`logback.xml`）

`src/main/resources/logback.xml`に置きます。

```xml
<configuration>
  <!-- コンソール出力 -->
  <appender name="STDOUT" class="ch.qos.logback.core.ConsoleAppender">
    <encoder>
      <pattern>%d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level %logger{36} - %msg%n</pattern>
    </encoder>
  </appender>

  <!-- ファイル出力（日付と、サイズでローテーション） -->
  <appender name="FILE" class="ch.qos.logback.core.rolling.RollingFileAppender">
    <file>logs/app.log</file>
    <rollingPolicy class="ch.qos.logback.core.rolling.SizeAndTimeBasedRollingPolicy">
      <fileNamePattern>logs/app.%d{yyyy-MM-dd}.%i.log.gz</fileNamePattern>
      <maxFileSize>50MB</maxFileSize>
      <maxHistory>14</maxHistory>
      <totalSizeCap>2GB</totalSizeCap>
    </rollingPolicy>
    <encoder>
      <pattern>%d %-5level [%thread] %logger{36} - %msg%n</pattern>
    </encoder>
  </appender>

  <!-- パッケージごとにレベルを指定 -->
  <logger name="com.example.myapp" level="DEBUG"/>
  <logger name="org.hibernate.SQL" level="WARN"/>

  <root level="INFO">
    <appender-ref ref="STDOUT"/>
    <appender-ref ref="FILE"/>
  </root>
</configuration>
```

**コンテナ環境**（Docker、Kubernetes）では、**ファイルではなく、標準出力に出力**して、**基盤側でログを収集**する（12-Factor Appの考え方）のが、一般的です。

## 4. MDC：リクエストごとの文脈情報

**スレッドごとに、キーと値を持たせ、すべてのログ行に、自動で付加**できます。**リクエストIDやユーザーIDを、ログに含めて、追跡**するのに、必須です。

```java
import org.slf4j.*;

public class MdcDemo {
    private static final Logger log = LoggerFactory.getLogger(MdcDemo.class);

    static void handle(String requestId) {
        MDC.put("requestId", requestId);                 // このスレッドの、以降のログに付く
        try {
            log.info("処理開始");
            log.info("処理終了");
        } finally {
            MDC.clear();                                  // スレッドプールでは、必ずクリアする
        }
    }

    public static void main(String[] args) {
        // Logback の設定を、プログラムから行う（デモのため。実務では logback.xml を使う）
        ch.qos.logback.classic.LoggerContext ctx = (ch.qos.logback.classic.LoggerContext) LoggerFactory.getILoggerFactory();
        ctx.reset();
        var enc = new ch.qos.logback.classic.encoder.PatternLayoutEncoder();
        enc.setContext(ctx);
        enc.setPattern("%-5level [%X{requestId}] %msg%n");        // %X{キー} で、MDC の値を出力
        enc.start();
        var app = new ch.qos.logback.core.ConsoleAppender<ch.qos.logback.classic.spi.ILoggingEvent>();
        app.setContext(ctx);
        app.setEncoder(enc);
        app.setTarget("System.out");
        app.start();
        ctx.getLogger(Logger.ROOT_LOGGER_NAME).addAppender(app);

        handle("req-001");
        handle("req-002");
    }
}
```

**実行結果**

```
INFO  [req-001] 処理開始
INFO  [req-001] 処理終了
INFO  [req-002] 処理開始
INFO  [req-002] 処理終了
```

## 5. 構造化ログ（JSON）

**ログをJSONで出力**すると、**ログ基盤（Elasticsearch、Datadog、CloudWatchなど）で、フィールドごとに検索・集計**できます。**Logstash Logback Encoder**などで、実現できます。

```
{"@timestamp":"2026-11-28T09:00:00.123Z","level":"INFO","logger":"com.example.App","message":"order placed","requestId":"req-001","orderId":42}
```

## 6. ログの設計の指針

| 指針 | 内容 |
| --- | --- |
| **何を、いつ、なぜ** | 後から、**障害の原因を追える**情報を、残す |
| **ID（リクエストID、ユーザーID）を含める** | MDCで、自動付加する |
| **出しすぎない** | ログが多すぎると、**本当に重要なものが、埋もれる**。コストも増える |
| **レベルを、守る** | 正常系の通常の処理は`INFO`以下。`ERROR`は、**対応が必要なもの**だけ |
| **ログを、テストする** | 重要なイベントは、出力されることを、確認する |
| **非同期アペンダ**（`AsyncAppender`） | ログ出力が、処理の速度に影響する場合 |

## 7. 他の選択肢

| ライブラリ | 内容 |
| --- | --- |
| **Log4j 2** | 高機能・高性能。**非同期ロギング**（LMAX Disruptor）が得意。SLF4Jからも使える（`log4j-slf4j2-impl`） |
| `java.util.logging`（JUL） | **標準**。機能は限定的。`jul-to-slf4j`で、SLF4Jに橋渡しできる |
| **System.Logger**（Java 9以降） | **標準の、ロギングAPI**（ファサード）。実装を、差し替え可能 |

**SLF4J + Logback**は、**Spring Bootの、既定の組み合わせ**です。

公式：<https://www.slf4j.org/>、<https://logback.qos.ch/>（リンクは記憶に基づく）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
