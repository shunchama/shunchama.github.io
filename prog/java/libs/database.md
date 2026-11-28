---
layout: default
title: データベース（JDBC・H2・HikariCP）
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 8
date: 2026-11-28
---

{% raw %}
# データベース（JDBC・H2・HikariCP）

Javaからデータベースを使う、**基本の仕組み**（JDBC）と、**接続プール**を扱います。

| 層 | 技術 |
| --- | --- |
| **JDBC** | **標準のAPI**。SQLを、直接実行する |
| **接続プール** | **HikariCP**（接続を、使い回す） |
| **SQLの補助** | **Spring JdbcTemplate**、**JDBI**、**jOOQ**（型安全なSQL）、**MyBatis** |
| **ORM** | **JPA / Hibernate**（オブジェクトとテーブルの対応） |
| **マイグレーション** | **Flyway**、**Liquibase**（スキーマの、バージョン管理） |

動作確認：H2 2.5.252（インメモリ）、HikariCP 6.3.0、JDK 21。**H2は、Javaで書かれた、組み込みのデータベース**で、**学習やテストに便利**です（本番は、PostgreSQL、MySQLなど）。

## 導入（Maven）

```xml
<dependency>
  <groupId>com.h2database</groupId>
  <artifactId>h2</artifactId>
  <version>2.5.252</version>
</dependency>
<dependency>
  <groupId>com.zaxxer</groupId>
  <artifactId>HikariCP</artifactId>
  <version>6.3.0</version>
</dependency>
```

本番では、**使用するDBのJDBCドライバ**（`org.postgresql:postgresql`など）を入れます。

## 1. JDBCの基本

```java
import java.sql.*;

public class JdbcBasic {
    public static void main(String[] args) throws SQLException {
        // インメモリDB（このプロセスの間だけ存在する）
        try (Connection conn = DriverManager.getConnection("jdbc:h2:mem:demo")) {

            try (Statement st = conn.createStatement()) {
                st.execute("CREATE TABLE users (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(50), age INT)");
            }

            // 挿入：PreparedStatement（SQLインジェクション対策）
            try (PreparedStatement ps = conn.prepareStatement("INSERT INTO users (name, age) VALUES (?, ?)")) {
                String[][] rows = {{"Taro", "30"}, {"Hanako", "25"}, {"Jiro", "35"}};
                for (String[] r : rows) {
                    ps.setString(1, r[0]);
                    ps.setInt(2, Integer.parseInt(r[1]));
                    ps.executeUpdate();
                }
            }

            // 検索
            try (PreparedStatement ps = conn.prepareStatement("SELECT id, name, age FROM users WHERE age >= ? ORDER BY age")) {
                ps.setInt(1, 28);
                try (ResultSet rs = ps.executeQuery()) {
                    while (rs.next()) {
                        System.out.println(rs.getInt("id") + " " + rs.getString("name") + " " + rs.getInt("age"));
                    }
                }
            }

            // 集計
            try (Statement st = conn.createStatement(); ResultSet rs = st.executeQuery("SELECT COUNT(*), AVG(age) FROM users")) {
                rs.next();
                System.out.println("件数=" + rs.getInt(1) + " 平均年齢=" + rs.getDouble(2));
            }
        }
    }
}
```

**実行結果**

```
1 Taro 30
3 Jiro 35
件数=3 平均年齢=30.0
```

## 2. SQLインジェクション対策

**ユーザーの入力を、SQL文に、文字列として連結しない**。**必ず、`PreparedStatement`の`?`**を使います。

```java
import java.sql.*;

public class SqlInjection {
    public static void main(String[] args) throws SQLException {
        try (Connection conn = DriverManager.getConnection("jdbc:h2:mem:inj")) {
            conn.createStatement().execute("CREATE TABLE t (name VARCHAR(50)); INSERT INTO t VALUES ('taro'), ('hanako');");

            String input = "x' OR '1'='1";             // 悪意のある入力

            // 悪い例：文字列連結 → 全件が、返ってしまう
            try (Statement st = conn.createStatement();
                 ResultSet rs = st.executeQuery("SELECT COUNT(*) FROM t WHERE name = '" + input + "'")) {
                rs.next();
                System.out.println("連結（危険）: " + rs.getInt(1) + " 件ヒット");
            }

            // 正しい例：プレースホルダ → 入力は、値として扱われる
            try (PreparedStatement ps = conn.prepareStatement("SELECT COUNT(*) FROM t WHERE name = ?")) {
                ps.setString(1, input);
                try (ResultSet rs = ps.executeQuery()) {
                    rs.next();
                    System.out.println("プレースホルダ（安全）: " + rs.getInt(1) + " 件ヒット");
                }
            }
        }
    }
}
```

**実行結果**

```
連結（危険）: 2 件ヒット
プレースホルダ（安全）: 0 件ヒット
```

## 3. トランザクション

**複数の操作を、全部成功するか、全部なかったことにする**単位です。JDBCは、既定で**自動コミット**なので、明示的に制御します。

```java
import java.sql.*;

public class TxDemo {
    static int balance(Connection c, String name) throws SQLException {
        try (PreparedStatement ps = c.prepareStatement("SELECT balance FROM account WHERE name = ?")) {
            ps.setString(1, name);
            try (ResultSet rs = ps.executeQuery()) { rs.next(); return rs.getInt(1); }
        }
    }

    static void transfer(Connection c, String from, String to, int amount) throws SQLException {
        c.setAutoCommit(false);                              // トランザクション開始
        try (PreparedStatement ps = c.prepareStatement("UPDATE account SET balance = balance + ? WHERE name = ?")) {
            ps.setInt(1, -amount); ps.setString(2, from); ps.executeUpdate();
            if (balance(c, from) < 0) throw new IllegalStateException("残高不足");      // 業務ルール違反
            ps.setInt(1, amount); ps.setString(2, to); ps.executeUpdate();
            c.commit();                                      // 成功：確定
        } catch (Exception e) {
            c.rollback();                                    // 失敗：すべて取り消す
            throw e;
        } finally {
            c.setAutoCommit(true);
        }
    }

    public static void main(String[] args) throws Exception {
        try (Connection c = DriverManager.getConnection("jdbc:h2:mem:tx")) {
            c.createStatement().execute("CREATE TABLE account (name VARCHAR(20) PRIMARY KEY, balance INT);"
                + "INSERT INTO account VALUES ('A', 1000), ('B', 0);");

            transfer(c, "A", "B", 300);
            System.out.println("送金後: A=" + balance(c, "A") + " B=" + balance(c, "B"));

            try { transfer(c, "A", "B", 5000); }
            catch (IllegalStateException e) { System.out.println("失敗: " + e.getMessage()); }
            System.out.println("ロールバック後: A=" + balance(c, "A") + " B=" + balance(c, "B"));     // 変わらない
        }
    }
}
```

**実行結果**

```
送金後: A=700 B=300
失敗: 残高不足
ロールバック後: A=700 B=300
```

## 4. バッチ処理と、生成されたキーの取得

```java
import java.sql.*;

public class BatchDemo {
    public static void main(String[] args) throws SQLException {
        try (Connection c = DriverManager.getConnection("jdbc:h2:mem:batch")) {
            c.createStatement().execute("CREATE TABLE item (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(20))");

            // バッチ：1回の通信で、まとめて実行（大量の挿入では、桁違いに速い）
            try (PreparedStatement ps = c.prepareStatement("INSERT INTO item (name) VALUES (?)")) {
                for (int i = 1; i <= 1000; i++) { ps.setString(1, "item" + i); ps.addBatch(); }
                int[] counts = ps.executeBatch();
                System.out.println("挿入: " + counts.length + " 件");
            }

            // 自動採番された ID の取得
            try (PreparedStatement ps = c.prepareStatement("INSERT INTO item (name) VALUES (?)", Statement.RETURN_GENERATED_KEYS)) {
                ps.setString(1, "new item");
                ps.executeUpdate();
                try (ResultSet keys = ps.getGeneratedKeys()) { keys.next(); System.out.println("採番されたID: " + keys.getInt(1)); }
            }
        }
    }
}
```

**実行結果**

```
挿入: 1000 件
採番されたID: 1001
```

## 5. 接続プール（HikariCP）

**接続の確立は、重い処理**です。**接続を、プールして使い回す**のが、本番の基本です。**HikariCP**は、**高速・軽量**で、**Spring Bootの既定**のプールです。

```java
import com.zaxxer.hikari.*;
import java.sql.*;

public class PoolDemo {
    public static void main(String[] args) throws Exception {
        HikariConfig cfg = new HikariConfig();
        cfg.setJdbcUrl("jdbc:h2:mem:pool;DB_CLOSE_DELAY=-1");       // 接続が全部閉じても、DB を保持する
        cfg.setMaximumPoolSize(5);                                  // 接続の上限
        cfg.setConnectionTimeout(2000);                             // 接続を取得するまで、待つ時間（ms）
        cfg.setPoolName("demo-pool");

        try (HikariDataSource ds = new HikariDataSource(cfg)) {     // アプリ全体で、1つだけ作る
            try (Connection c = ds.getConnection(); Statement st = c.createStatement()) {
                st.execute("CREATE TABLE t (v INT)");
                st.execute("INSERT INTO t VALUES (1), (2), (3)");
            }

            // getConnection() で借りて、close() で返す（プールに戻るだけで、切断されない）
            try (Connection c = ds.getConnection(); Statement st = c.createStatement(); ResultSet rs = st.executeQuery("SELECT SUM(v) FROM t")) {
                rs.next();
                System.out.println("合計: " + rs.getInt(1));
            }
            System.out.println("プール名: " + ds.getPoolName() + " / 最大: " + ds.getMaximumPoolSize());
        }
    }
}
```

**実行結果**

```
合計: 6
プール名: demo-pool / 最大: 5
```

**接続プールの指針**

- **`DataSource`を、アプリ全体で1つ**にする。
- **接続は、必ず`close()`して、プールに返す**（`try-with-resources`）。**返し忘れると、枯渇して、全体が止まる**。
- **プールサイズは、大きすぎないように**（DBが処理できる、同時接続数に合わせる。経験則として、**CPUコア数の2倍＋ディスクの数**程度から、計測して調整）。
- **トランザクション中は、接続を占有**する。**外部APIの呼び出しを、トランザクション内で行わない**。

## 6. 型安全で、読みやすい書き方：`record`へのマッピング

JDBCの生のコードは冗長なので、**小さなヘルパー**を作るか、**JDBI、Spring JdbcTemplate、jOOQ**などを使います。

```java
import java.sql.*;
import java.util.*;

public class MappingDemo {
    record User(int id, String name, int age) {}

    @FunctionalInterface interface RowMapper<T> { T map(ResultSet rs) throws SQLException; }

    static <T> List<T> query(Connection c, String sql, RowMapper<T> mapper, Object... params) throws SQLException {
        try (PreparedStatement ps = c.prepareStatement(sql)) {
            for (int i = 0; i < params.length; i++) ps.setObject(i + 1, params[i]);
            try (ResultSet rs = ps.executeQuery()) {
                List<T> list = new ArrayList<>();
                while (rs.next()) list.add(mapper.map(rs));
                return list;
            }
        }
    }

    public static void main(String[] args) throws SQLException {
        try (Connection c = DriverManager.getConnection("jdbc:h2:mem:map")) {
            c.createStatement().execute("CREATE TABLE users (id INT, name VARCHAR(20), age INT);"
                + "INSERT INTO users VALUES (1,'Taro',30),(2,'Hanako',25),(3,'Jiro',35)");

            List<User> users = query(c, "SELECT * FROM users WHERE age > ? ORDER BY id",
                rs -> new User(rs.getInt("id"), rs.getString("name"), rs.getInt("age")), 26);
            users.forEach(System.out::println);
        }
    }
}
```

**実行結果**

```
User[id=1, name=Taro, age=30]
User[id=3, name=Jiro, age=35]
```

## 7. ORM（JPA / Hibernate）の位置づけ

| | JDBC / SQL寄り（JDBI、jOOQ、MyBatis） | ORM（JPA / Hibernate） |
| --- | --- | --- |
| **SQLの制御** | **完全**（性能の調整が容易） | 抽象化される（意図しないSQLが出ることがある） |
| **生産性** | SQLを書く必要がある | **CRUDが、ほぼ自動** |
| **よくある問題** | ボイラープレート | **N+1問題**、遅延ロード、キャッシュの複雑さ、`equals`/`hashCode` |
| **向く場面** | 複雑なクエリ、性能が重要 | 単純なCRUDが中心の業務アプリ |

**どちらも、「SQLを知らなくてよい」わけではありません**。**発行されるSQLを、必ず確認**します。

## 8. 指針

- **`PreparedStatement`を使う**（文字列連結しない）。
- **接続・文・結果セットは、`try-with-resources`で閉じる**。
- **接続プールを使う**。
- **トランザクションの範囲を、意識する**（短く）。
- **スキーマは、マイグレーションツール**（Flyway、Liquibase）で、バージョン管理する。
- **本番に近いDBで、結合テストする**（**Testcontainers**でPostgreSQLなどを起動）。H2は、**方言の違い**に注意する。
- **インデックス**と、**実行計画**（`EXPLAIN`）を、確認する。

公式：<https://www.h2database.com/>、<https://github.com/brettwooldridge/HikariCP>（リンクは記憶に基づく）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
