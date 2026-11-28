---
layout: default
title: Lombok（ボイラープレートの削減）
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 5
date: 2026-11-28
---

{% raw %}
# Lombok（ボイラープレートの削減）

**ゲッター、セッター、コンストラクタ、`equals`/`hashCode`/`toString`、Builder**などの**定型コードを、アノテーションから、コンパイル時に自動生成**するライブラリです。**アノテーションプロセッサ**として動作します。

| 項目 | 内容 |
| --- | --- |
| 座標 | `org.projectlombok:lombok` |
| 動作確認 | Lombok 1.18.48、JDK 21 |
| スコープ | **`provided`**（コンパイル時のみ必要。実行時の依存は、不要） |

## 導入

**Maven**

```xml
<dependency>
  <groupId>org.projectlombok</groupId>
  <artifactId>lombok</artifactId>
  <version>1.18.48</version>
  <scope>provided</scope>
</dependency>
```

**Gradle**

```groovy
compileOnly 'org.projectlombok:lombok:1.18.48'
annotationProcessor 'org.projectlombok:lombok:1.18.48'
testCompileOnly 'org.projectlombok:lombok:1.18.48'
testAnnotationProcessor 'org.projectlombok:lombok:1.18.48'
```

**IDE**：IntelliJ IDEAは、**標準で対応**。Eclipse、VS Codeは、プラグイン／拡張が必要な場合がある。**アノテーション処理を有効**にする。

## 1. 主なアノテーション

| アノテーション | 生成されるもの |
| --- | --- |
| `@Getter` / `@Setter` | ゲッター／セッター |
| `@ToString` | `toString()` |
| `@EqualsAndHashCode` | `equals()`と`hashCode()` |
| `@NoArgsConstructor` / `@AllArgsConstructor` / `@RequiredArgsConstructor` | コンストラクタ（引数なし／全項目／`final`と`@NonNull`の項目） |
| `@Data` | **`@Getter` + `@Setter` + `@ToString` + `@EqualsAndHashCode` + `@RequiredArgsConstructor`** |
| `@Value` | **不変**のクラス（全項目`private final`、ゲッターのみ） |
| `@Builder` | **Builderパターン** |
| `@With` | **1項目を変更した、新しいコピー**を返すメソッド |
| `@Slf4j` ほか | **ロガーの宣言**（`log`フィールド）：[ロギング](./logging.html) |
| `@NonNull` | `null`チェックの自動挿入 |
| `@SneakyThrows` | チェック例外を、宣言なしで投げる |
| `@Cleanup` | リソースの自動クローズ（`try-with-resources`推奨） |
| `val` / `var` | ローカル変数の型推論 |

```java
import lombok.*;

public class LombokDemo {

    @Data                                    // getter / setter / toString / equals / hashCode / コンストラクタ
    static class Person {
        private final String name;           // final なので、コンストラクタの引数になる
        private int age;
    }

    @Value                                   // 不変クラス
    static class Point {
        int x;
        int y;
    }

    @Builder
    @ToString
    static class Request {
        private final String url;
        @Builder.Default private final String method = "GET";
        private final int timeoutMs;
    }

    @With @Value
    static class Config {
        String env;
        int retries;
    }

    public static void main(String[] args) {
        Person p = new Person("Taro");
        p.setAge(30);
        System.out.println(p + " " + p.getName() + " " + p.equals(new Person("Taro")));

        Point pt = new Point(1, 2);
        System.out.println(pt + " x=" + pt.getX());

        System.out.println(Request.builder().url("https://example.com").timeoutMs(500).build());

        Config c = new Config("dev", 3);
        System.out.println(c.withRetries(5));                 // 1項目だけ変えた、新しいオブジェクト
    }
}
```

**実行結果**

```
LombokDemo.Person(name=Taro, age=30) Taro false
LombokDemo.Point(x=1, y=2) x=1
LombokDemo.Request(url=https://example.com, method=GET, timeoutMs=500)
LombokDemo.Config(env=dev, retries=5)
```

## 2. `@NonNull`と`@SneakyThrows`

```java
import lombok.*;

public class NonNullDemo {
    static String greet(@NonNull String name) {          // null なら、NullPointerException を投げるコードが挿入される
        return "Hello, " + name;
    }

    @SneakyThrows                                         // チェック例外を、throws 宣言なしで投げられる
    static void risky() {
        throw new java.io.IOException("I/O error");
    }

    public static void main(String[] args) {
        System.out.println(greet("Taro"));
        try { greet(null); } catch (NullPointerException e) { System.out.println(e.getMessage()); }
        try { risky(); } catch (Exception e) { System.out.println(e.getClass().getSimpleName()); }
    }
}
```

**実行結果**

```
Hello, Taro
name is marked non-null but is null
IOException
```

## 3. `record`との使い分け

Java 16以降は、**`record`が、不変のデータクラスを、標準で提供**します。Lombokの`@Value`と、役割が重なります。

| | `record` | Lombok |
| --- | --- | --- |
| 不変のデータクラス | **標準。第一候補** | `@Value` |
| **可変**のクラス（JPAのエンティティなど） | 使えない | **`@Getter`/`@Setter`/`@Data`** |
| Builder | 標準にない | `@Builder`（recordにも付けられる） |
| 継承 | 不可 | 可 |
| IDEの対応・ツール | 標準なので、問題なし | **プラグイン・設定が必要** |

## 4. 注意点（`@Data`の落とし穴）

- **JPAのエンティティに`@Data`を付けない**：`equals`/`hashCode`/`toString`が、**遅延ロードや、双方向の関連（循環参照）**で問題を起こす。`@Getter`/`@Setter`のみ、必要なら`@EqualsAndHashCode(onlyExplicitlyIncluded = true)`。
- **`@EqualsAndHashCode`と継承**：`callSuper`の指定に注意する。
- **`@ToString`に、機密情報（パスワード）を含めない**：`@ToString.Exclude`を使う。
- **`@Builder`と継承**：`@SuperBuilder`が必要。
- **コンパイルエラーのメッセージが、分かりにくい**場合がある。
- **デバッグ時に、生成されたコードが見えない**：`delombok`でソースを展開できる。

## 5. 賛否

| 利点 | 欠点 |
| --- | --- |
| **コードが減る**（ゲッター・セッター・コンストラクタが不要） | **標準のJavaではない**（ツールチェーンの設定が必要） |
| 項目を追加しても、`equals`などの更新を忘れない | 内部のAPIを使うため、**JDKの新バージョンで、動かなくなる**ことがある（追従は、早い） |
| 学習コストが低い | **コードを読む人が、Lombokを知っている必要がある** |
| — | **`record`、`sealed`など、標準の機能が、同じ目的を果たす**ようになった |

**新規のコードでは、`record`を優先**し、**Lombokは、可変のクラス（JPAのエンティティなど）や、既存のコードベースで**使う、という方針が、現実的です。

公式：<https://projectlombok.org/>（リンクは記憶に基づく）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
