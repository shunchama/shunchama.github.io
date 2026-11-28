---
layout: default
title: テスト（JUnit 5・AssertJ・Mockito）
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 7
date: 2026-11-28
---

{% raw %}
# テスト（JUnit 5・AssertJ・Mockito）

Javaのテストの、**標準的な3点セット**です。

| ライブラリ | 役割 |
| --- | --- |
| **JUnit 5**（Jupiter） | **テストの記述と実行**の、基盤 |
| **AssertJ** | **読みやすい、流れるようなアサーション** |
| **Mockito** | **モック**（偽の依存オブジェクト）の作成 |

動作確認：JUnit 5.12.2（Platform 1.12.2）、AssertJ 3.27.3、Mockito 5.17.0、JDK 21。**以下のテストは、すべて実際に実行して、成功することを確認**しています（JUnit Platform Console Launcherでの結果：1つ目は、14件中13件が成功・1件は`@Disabled`でスキップ、AssertJのテストは5件すべて成功、Mockitoのテストは4件すべて成功）。

## 導入（Maven）

```xml
<dependencies>
  <dependency>
    <groupId>org.junit.jupiter</groupId>
    <artifactId>junit-jupiter</artifactId>
    <version>5.12.2</version>
    <scope>test</scope>
  </dependency>
  <dependency>
    <groupId>org.assertj</groupId>
    <artifactId>assertj-core</artifactId>
    <version>3.27.3</version>
    <scope>test</scope>
  </dependency>
  <dependency>
    <groupId>org.mockito</groupId>
    <artifactId>mockito-core</artifactId>
    <version>5.17.0</version>
    <scope>test</scope>
  </dependency>
</dependencies>

<build>
  <plugins>
    <plugin>
      <groupId>org.apache.maven.plugins</groupId>
      <artifactId>maven-surefire-plugin</artifactId>
      <version>3.5.3</version>
    </plugin>
  </plugins>
</build>
```

（**JUnit 6**も公開されています。移行時は、公式のリリースノートを確認してください。）

## 1. JUnit 5の基本

```java
import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.*;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.*;
import java.util.*;

public class JUnitBasicTest {

    static class Calculator {
        int add(int a, int b) { return a + b; }
        int divide(int a, int b) { return a / b; }
        boolean isPrime(int n) {
            if (n < 2) return false;
            for (int d = 2; d * d <= n; d++) if (n % d == 0) return false;
            return true;
        }
    }

    private Calculator calc;

    @BeforeEach                                 // 各テストの前に実行
    void setUp() { calc = new Calculator(); }

    @Test
    @DisplayName("足し算ができる")
    void add() {
        assertEquals(5, calc.add(2, 3));
    }

    @Test
    void divideByZeroThrows() {
        ArithmeticException e = assertThrows(ArithmeticException.class, () -> calc.divide(1, 0));
        assertEquals("/ by zero", e.getMessage());
    }

    @ParameterizedTest                          // 複数の入力で、同じテストを実行
    @CsvSource({"1,1,2", "0,0,0", "-1,1,0", "100,200,300"})
    void addMany(int a, int b, int expected) {
        assertEquals(expected, calc.add(a, b));
    }

    @ParameterizedTest
    @ValueSource(ints = {2, 3, 5, 7, 11})
    void primes(int n) {
        assertTrue(calc.isPrime(n));
    }

    @Test
    void groupedAssertions() {
        assertAll("複数の検証をまとめて実行",
            () -> assertEquals(4, calc.add(2, 2)),
            () -> assertFalse(calc.isPrime(9)),
            () -> assertNotNull(calc));
    }

    @Nested                                      // テストを、階層化する
    class WhenNegative {
        @Test void addNegative() { assertEquals(-1, calc.add(-3, 2)); }
    }

    @Test
    @Disabled("例：一時的に無効にする")
    void disabled() { fail(); }
}
```

**実行方法**：Mavenでは`mvn test`、Gradleでは`./gradlew test`。IDEからは、クラスやメソッドを、右クリックして実行できます。

**JUnit 5の主なアノテーション**

| アノテーション | 内容 |
| --- | --- |
| `@Test` | テストメソッド |
| `@BeforeEach` / `@AfterEach` | 各テストの前後 |
| `@BeforeAll` / `@AfterAll` | クラス全体で、1回（`static`） |
| `@ParameterizedTest` + `@ValueSource` / `@CsvSource` / `@MethodSource` | **パラメータ化テスト** |
| `@DisplayName` | レポートに表示する名前 |
| `@Nested` | テストの階層化 |
| `@Disabled` | 無効化 |
| `@Timeout` | 時間制限 |
| `@TempDir` | 一時ディレクトリの注入 |
| `@Tag` | 分類（実行対象の絞り込み） |

## 2. AssertJ：読みやすいアサーション

`assertThat(実際の値).…`の形で、**メソッドを連鎖**させます。**IDEの補完**が効き、**失敗時のメッセージが、詳細**です。

```java
import static org.assertj.core.api.Assertions.*;
import org.junit.jupiter.api.Test;
import java.util.*;

public class AssertJTest {

    record User(String name, int age, List<String> roles) {}

    @Test
    void strings() {
        assertThat("Hello, World")
            .startsWith("Hello")
            .contains("World")
            .hasSize(12)
            .isEqualToIgnoringCase("hello, world");
    }

    @Test
    void collections() {
        List<Integer> nums = List.of(5, 3, 9, 1);
        assertThat(nums)
            .hasSize(4)
            .contains(3, 9)
            .doesNotContain(7)
            .containsExactlyInAnyOrder(1, 3, 5, 9)
            .allMatch(n -> n > 0)
            .isNotEmpty();
    }

    @Test
    void objectsAndFields() {
        List<User> users = List.of(new User("Taro", 30, List.of("admin")), new User("Hanako", 25, List.of("dev")));

        assertThat(users).extracting(User::name).containsExactly("Taro", "Hanako");     // 項目を取り出して、検証
        assertThat(users).filteredOn(u -> u.age() > 28).hasSize(1);
        assertThat(users.get(0)).usingRecursiveComparison()                              // 項目ごとの、再帰的な比較
            .isEqualTo(new User("Taro", 30, List.of("admin")));
    }

    @Test
    void numbersAndExceptions() {
        assertThat(0.1 + 0.2).isCloseTo(0.3, within(1e-9));
        assertThat(10).isBetween(1, 20).isPositive();

        assertThatThrownBy(() -> Integer.parseInt("abc"))
            .isInstanceOf(NumberFormatException.class)
            .hasMessageContaining("abc");

        assertThatCode(() -> Integer.parseInt("123")).doesNotThrowAnyException();
    }

    @Test
    void optionalsAndMaps() {
        assertThat(Optional.of("x")).isPresent().contains("x");
        assertThat(Map.of("a", 1, "b", 2)).containsEntry("a", 1).containsKeys("a", "b").hasSize(2);
    }
}
```

## 3. Mockito：モックによる、依存の置き換え

**外部サービス、データベース、時刻**などの、**テストしにくい依存を、偽物に置き換えます**。

```java
import static org.assertj.core.api.Assertions.*;
import static org.mockito.Mockito.*;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;
import java.util.*;

public class MockitoTest {

    interface UserRepository {
        Optional<String> findName(int id);
        void save(String name);
    }

    interface Mailer { void send(String to, String body); }

    static class WelcomeService {
        private final UserRepository repo;
        private final Mailer mailer;
        WelcomeService(UserRepository repo, Mailer mailer) { this.repo = repo; this.mailer = mailer; }

        String welcome(int id) {
            String name = repo.findName(id).orElseThrow(() -> new NoSuchElementException("ユーザーなし: " + id));
            mailer.send(name + "@example.com", "ようこそ、" + name + "さん");
            return name;
        }
    }

    @Test
    void stubbingAndVerification() {
        UserRepository repo = mock(UserRepository.class);
        Mailer mailer = mock(Mailer.class);
        when(repo.findName(1)).thenReturn(Optional.of("taro"));                   // スタブ：戻り値を設定

        String name = new WelcomeService(repo, mailer).welcome(1);

        assertThat(name).isEqualTo("taro");
        verify(mailer).send("taro@example.com", "ようこそ、taroさん");               // 呼ばれたことを検証
        verify(mailer, times(1)).send(anyString(), anyString());
        verifyNoMoreInteractions(mailer);
    }

    @Test
    void exceptionsAndNeverCalled() {
        UserRepository repo = mock(UserRepository.class);
        Mailer mailer = mock(Mailer.class);
        when(repo.findName(anyInt())).thenReturn(Optional.empty());

        assertThatThrownBy(() -> new WelcomeService(repo, mailer).welcome(99))
            .isInstanceOf(NoSuchElementException.class).hasMessage("ユーザーなし: 99");
        verify(mailer, never()).send(any(), any());                                // 呼ばれていない
    }

    @Test
    void argumentCaptor() {
        UserRepository repo = mock(UserRepository.class);
        Mailer mailer = mock(Mailer.class);
        when(repo.findName(2)).thenReturn(Optional.of("hanako"));
        new WelcomeService(repo, mailer).welcome(2);

        ArgumentCaptor<String> body = ArgumentCaptor.forClass(String.class);       // 渡された引数を、取り出す
        verify(mailer).send(eq("hanako@example.com"), body.capture());
        assertThat(body.getValue()).contains("hanako");
    }

    @Test
    void answersAndSpy() {
        // 呼び出しに応じた、動的な戻り値
        UserRepository repo = mock(UserRepository.class);
        when(repo.findName(anyInt())).thenAnswer(inv -> Optional.of("user" + inv.getArgument(0)));
        assertThat(repo.findName(7)).contains("user7");

        // spy：本物のオブジェクトの一部だけを、置き換える
        List<String> real = new ArrayList<>();
        List<String> spy = spy(real);
        spy.add("a");
        doReturn(100).when(spy).size();
        assertThat(spy.size()).isEqualTo(100);
        assertThat(spy.get(0)).isEqualTo("a");
    }
}
```

## 4. テストの設計の指針

| 指針 | 内容 |
| --- | --- |
| **Arrange-Act-Assert** | **準備 → 実行 → 検証**の順に書く |
| **1テスト1事柄** | テスト名で、**何を保証するか**が分かるように（`日本語`のテスト名も、実用的） |
| **振る舞いをテストする** | 内部の実装ではなく、**外から見た結果**（リファクタリングに強くなる） |
| **モックは、境界だけ** | **外部システム**（DB、HTTP、メール、時刻）に限る。**自分のクラスを、むやみにモックしない** |
| **決定的にする** | 時刻（`Clock`）、乱数（シード）、並行処理（待ち合わせ）を、制御する |
| **テストの独立性** | **実行順序に依存しない**。共有の状態を、持たない |
| **境界値・異常系** | 0、空、`null`、最大値、不正な入力 |
| **速く** | 単体テストは、**数ミリ秒**。遅いテストは、実行されなくなる |

### テストの種類

| 種類 | 内容 | 道具 |
| --- | --- | --- |
| **単体テスト** | クラス・メソッド単位 | JUnit、AssertJ、Mockito |
| **結合テスト** | DB、HTTPなどを含む | **Testcontainers**（Dockerで、本物のDBなどを起動）、Spring Boot Test |
| **契約テスト** | サービス間のAPIの合意 | Pact、Spring Cloud Contract |
| **E2Eテスト** | 画面を含む、全体 | Selenium、Playwright |
| **性能テスト** | 負荷 | JMH、Gatling、k6 |

## 5. その他のツール

| ツール | 内容 |
| --- | --- |
| **JaCoCo** | **コードカバレッジ**の計測 |
| **PIT（Pitest）** | **ミューテーションテスト**（テストの質を、測る） |
| **Awaitility** | **非同期処理**の、待ち合わせ（`await().until(...)`） |
| **WireMock** | **HTTP APIのモックサーバー** |
| **Testcontainers** | **本物のDB・メッセージキューを、テスト中に起動** |
| **ArchUnit** | **アーキテクチャのルール**（依存の方向など）を、テストで検証 |
| **jqwik** | **プロパティベーステスト** |

公式：<https://junit.org/junit5/>、<https://assertj.github.io/doc/>、<https://site.mockito.org/>（リンクは記憶に基づく）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
