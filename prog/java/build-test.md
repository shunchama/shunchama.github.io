---
layout: default
title: ビルドとテスト
parent: Java：基礎
grand_parent: Java
nav_order: 13
date: 2026-11-28
---

{% raw %}
# ビルドとテスト

小さなプログラムは`javac`だけで十分ですが、プロジェクトでは、**ビルドツール**を使います。

## パッケージとコンパイル（`javac`）

```
src/
└── com/example/app/
    ├── Main.java
    └── Util.java
```

```bash
# out/ にクラスファイルを出力してコンパイル
javac -d out src/com/example/app/*.java

# 実行（クラスパスと、パッケージ付きのクラス名を指定）
java -cp out com.example.app.Main
```

## JARファイル

クラスファイルを、**1つにまとめた**配布用のファイルです。

```bash
jar --create --file app.jar --main-class com.example.app.Main -C out .
java -jar app.jar
```

## ビルドツール

| ツール | 設定ファイル | 特徴 |
| --- | --- | --- |
| **Maven** | `pom.xml`（XML） | 規約が決まっていて、広く使われている |
| **Gradle** | `build.gradle`（Groovy／Kotlin） | 柔軟で高速。Androidの標準 |

どちらも、**依存ライブラリの取得**、**コンパイル**、**テスト**、**パッケージ化**を行います。

### Mavenの例

標準のディレクトリ構成です。

```
my-app/
├── pom.xml
└── src/
    ├── main/java/com/example/Calc.java
    └── test/java/com/example/CalcTest.java
```

**pom.xml**

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.example</groupId>
  <artifactId>my-app</artifactId>
  <version>1.0.0</version>

  <properties>
    <maven.compiler.release>21</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>

  <dependencies>
    <dependency>
      <groupId>org.junit.jupiter</groupId>
      <artifactId>junit-jupiter</artifactId>
      <version>5.10.2</version>
      <scope>test</scope>
    </dependency>
  </dependencies>
</project>
```

```bash
mvn compile          # コンパイル
mvn test             # テストの実行
mvn package          # JARの作成
mvn clean            # 生成物の削除
```

### Gradleの例

**build.gradle**

```groovy
plugins {
    id 'java'
}

repositories {
    mavenCentral()
}

dependencies {
    testImplementation 'org.junit.jupiter:junit-jupiter:5.10.2'
}

java {
    toolchain { languageVersion = JavaLanguageVersion.of(21) }
}

test {
    useJUnitPlatform()
}
```

```bash
./gradlew build      # ビルドとテスト
./gradlew test       # テストのみ
```

（バージョン番号は、記載時点の例です。最新のものを確認してください。）

## JUnit 5によるテスト

**テストするクラス：Calc.java**

```java
package com.example;

public class Calc {
    public static int add(int a, int b) { return a + b; }

    public static int divide(int a, int b) {
        if (b == 0) throw new IllegalArgumentException("0で割れません");
        return a / b;
    }
}
```

**テストクラス：CalcTest.java**

```java
package com.example;

import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

class CalcTest {

    @Test
    void addは2つの数を足す() {
        assertEquals(5, Calc.add(2, 3));
    }

    @Test
    void 0で割ると例外() {
        IllegalArgumentException e = assertThrows(
            IllegalArgumentException.class, () -> Calc.divide(1, 0));
        assertEquals("0で割れません", e.getMessage());
    }

    @ParameterizedTest
    @CsvSource({"1,1,2", "0,0,0", "-1,1,0"})
    void 複数の値でadd(int a, int b, int expected) {
        assertEquals(expected, Calc.add(a, b));
    }
}
```

| アサーション | 内容 |
| --- | --- |
| `assertEquals(期待値, 実際の値)` | 等しいこと |
| `assertTrue` / `assertFalse` | 真／偽 |
| `assertNull` / `assertNotNull` | `null`か |
| `assertThrows(例外クラス, 処理)` | 例外が投げられること |
| `assertAll(...)` | 複数の検証を、まとめて実行 |

## テストの心得

- **1つのテストで、1つのこと**を確かめる。
- **境界値**（0、空、最大値、`null`）を試す。
- **テスト名で、何を検証しているかが分かる**ようにする。
- **外部に依存する処理**（ネットワーク、DB、現在時刻）は、モックなどで置き換える（Mockitoなど）。

## ログ

`System.out.println`の代わりに、**ロギングライブラリ**（SLF4J + Logback、またはJava標準の`java.util.logging`）を使うのが一般的です。出力レベル（DEBUG、INFO、WARN、ERROR）を切り替えられます。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
