---
layout: default
title: Jackson（JSON処理）
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 4
date: 2026-11-28
---

{% raw %}
# Jackson（JSON処理）

**JavaのJSONライブラリの、事実上の標準**です。Spring Bootの既定のJSON処理でもあります。**オブジェクトとJSONの相互変換**（データバインディング）、**ツリーモデル**、**ストリーミング**に対応します。

| 項目 | 内容 |
| --- | --- |
| 座標 | `com.fasterxml.jackson.core:jackson-databind` |
| 動作確認 | Jackson 2.23.0、JDK 21 |
| 日時 | `jackson-datatype-jsr310`（`java.time`対応）が別途必要 |
| 競合 | **Gson**（Google）、**JSON-B**（Jakarta標準）、**Moshi** |

**注意：Jackson 3**（`tools.jackson`パッケージ）が登場しており、**パッケージ名とAPIが変わります**。このページは、**Jackson 2.x**（`com.fasterxml.jackson`）の例です。

## 導入（Maven）

```xml
<dependency>
  <groupId>com.fasterxml.jackson.core</groupId>
  <artifactId>jackson-databind</artifactId>
  <version>2.23.0</version>
</dependency>
<dependency>
  <groupId>com.fasterxml.jackson.datatype</groupId>
  <artifactId>jackson-datatype-jsr310</artifactId>
  <version>2.23.0</version>
</dependency>
```

## 1. オブジェクト ⇔ JSON

```java
import com.fasterxml.jackson.databind.*;
import java.util.*;

public class BasicDemo {
    record Address(String city, String zip) {}
    record User(String name, int age, List<String> tags, Address address) {}

    public static void main(String[] args) throws Exception {
        ObjectMapper mapper = new ObjectMapper();                     // スレッドセーフ。使い回す

        User u = new User("Taro", 30, List.of("dev", "java"), new Address("Tokyo", "100-0001"));

        // オブジェクト → JSON
        String json = mapper.writeValueAsString(u);
        System.out.println(json);
        System.out.println(mapper.writerWithDefaultPrettyPrinter().writeValueAsString(Map.of("k", List.of(1, 2))));

        // JSON → オブジェクト（record にも対応）
        User back = mapper.readValue(json, User.class);
        System.out.println(back);
        System.out.println(back.equals(u));

        // ジェネリクスを含む型：TypeReference で型を指定する（型消去のため）
        List<User> users = mapper.readValue("[" + json + "," + json + "]", new com.fasterxml.jackson.core.type.TypeReference<>() {});
        System.out.println(users.size());
    }
}
```

**実行結果**

```
{"name":"Taro","age":30,"tags":["dev","java"],"address":{"city":"Tokyo","zip":"100-0001"}}
{
  "k" : [ 1, 2 ]
}
User[name=Taro, age=30, tags=[dev, java], address=Address[city=Tokyo, zip=100-0001]]
true
2
```

**`ObjectMapper`は、作成にコストがかかる**ため、**1つを作って、使い回します**（スレッドセーフ。ただし、設定の変更は、使い始める前に）。

## 2. アノテーションによる制御

| アノテーション | 内容 |
| --- | --- |
| `@JsonProperty("name")` | JSONのキー名を指定 |
| `@JsonIgnore` | 出力・入力から除外 |
| `@JsonIgnoreProperties(ignoreUnknown = true)` | **未知のキーを、無視**（APIの互換性のために重要） |
| `@JsonInclude(NON_NULL)` | `null`のフィールドを、出力しない |
| `@JsonFormat(pattern = "...")` | 日時や数値の書式 |
| `@JsonCreator` | **コンストラクタ／ファクトリで、デシリアライズ** |
| `@JsonTypeInfo` / `@JsonSubTypes` | **多態性（型の判別）** |
| `@JsonAlias` | 入力時に、別名も受け付ける |

```java
import com.fasterxml.jackson.annotation.*;
import com.fasterxml.jackson.databind.ObjectMapper;

public class AnnotationDemo {
    @JsonInclude(JsonInclude.Include.NON_NULL)
    @JsonIgnoreProperties(ignoreUnknown = true)
    static class Product {
        @JsonProperty("product_name") public String name;
        public int price;
        @JsonIgnore public String internalMemo = "非公開";
        public String description;                                    // null なら出力しない
    }

    public static void main(String[] args) throws Exception {
        ObjectMapper m = new ObjectMapper();
        Product p = new Product();
        p.name = "Pen"; p.price = 120;
        System.out.println(m.writeValueAsString(p));

        // 未知のキー（extra）があっても、無視して読み込める
        Product q = m.readValue("{\"product_name\":\"Book\",\"price\":900,\"extra\":true}", Product.class);
        System.out.println(q.name + " " + q.price);
    }
}
```

**実行結果**

```
{"price":120,"product_name":"Pen"}
Book 900
```

## 3. 日時の扱い（`java.time`）

**`JavaTimeModule`を登録**し、**日付を、タイムスタンプの数値ではなく、ISO形式の文字列**で出力します。

```java
import com.fasterxml.jackson.databind.*;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import java.time.*;

public class TimeDemo {
    record Event(String name, LocalDate date, Instant at) {}

    public static void main(String[] args) throws Exception {
        ObjectMapper m = new ObjectMapper()
            .registerModule(new JavaTimeModule())
            .disable(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS);      // 配列ではなく、ISO 8601 の文字列にする

        Event e = new Event("release", LocalDate.of(2026, 11, 28), Instant.parse("2026-11-28T00:00:00Z"));
        String json = m.writeValueAsString(e);
        System.out.println(json);
        System.out.println(m.readValue(json, Event.class).date().getDayOfWeek());
    }
}
```

**実行結果**

```
{"name":"release","date":"2026-11-28","at":"2026-11-28T00:00:00Z"}
SATURDAY
```

## 4. ツリーモデル（`JsonNode`）

**クラスを定義せずに**、JSONを、木構造として扱います。**構造が不定なJSON**や、**一部だけを取り出す**ときに便利です。

```java
import com.fasterxml.jackson.databind.*;
import com.fasterxml.jackson.databind.node.*;

public class TreeDemo {
    public static void main(String[] args) throws Exception {
        ObjectMapper m = new ObjectMapper();
        JsonNode root = m.readTree("""
            {"user": {"name": "Taro", "emails": ["a@example.com", "b@example.com"]},
             "items": [{"id": 1, "price": 100}, {"id": 2, "price": 250}]}
            """);

        System.out.println(root.path("user").path("name").asText());
        System.out.println(root.at("/user/emails/1").asText());              // JSON Pointer
        System.out.println(root.path("missing").path("x").asText("(なし)"));    // path は、存在しなくても例外にならない

        int total = 0;
        for (JsonNode item : root.path("items")) total += item.path("price").asInt();
        System.out.println("合計: " + total);

        // 組み立て
        ObjectNode out = m.createObjectNode();
        out.put("status", "ok");
        out.putArray("ids").add(1).add(2);
        System.out.println(out);

        // ツリー → オブジェクトの変換
        record Item(int id, int price) {}
        System.out.println(m.treeToValue(root.path("items").get(0), Item.class));
    }
}
```

**実行結果**

```
Taro
b@example.com
(なし)
合計: 350
{"status":"ok","ids":[1,2]}
Item[id=1, price=100]
```

## 5. 多態性：型の判別

**インターフェースや、親クラスのJSON**を、正しい子クラスに復元します。**`sealed`インターフェースと、相性が良い**です。

```java
import com.fasterxml.jackson.annotation.*;
import com.fasterxml.jackson.databind.ObjectMapper;
import java.util.List;

public class PolymorphicDemo {
    @JsonTypeInfo(use = JsonTypeInfo.Id.NAME, property = "type")
    @JsonSubTypes({
        @JsonSubTypes.Type(value = Circle.class, name = "circle"),
        @JsonSubTypes.Type(value = Rect.class, name = "rect")
    })
    sealed interface Shape permits Circle, Rect {}
    record Circle(double radius) implements Shape {}
    record Rect(double w, double h) implements Shape {}

    public static void main(String[] args) throws Exception {
        ObjectMapper m = new ObjectMapper();
        var listType = new com.fasterxml.jackson.core.type.TypeReference<List<Shape>>() {};

        // 注意：List.of(...) を、そのまま writeValueAsString すると、型消去のため、要素の型が分からず、
        //       "type" が出力されない。writerFor(型) で、要素の型を教える
        String json = m.writerFor(listType).writeValueAsString(List.of(new Circle(1.5), new Rect(2, 3)));
        System.out.println(json);

        List<Shape> shapes = m.readValue(json, listType);
        for (Shape s : shapes) {
            System.out.println(switch (s) {
                case Circle c -> "円 r=" + c.radius();
                case Rect r -> "長方形 " + r.w() + "x" + r.h();
            });
        }
    }
}
```

**実行結果**

```
[{"type":"circle","radius":1.5},{"type":"rect","w":2.0,"h":3.0}]
円 r=1.5
長方形 2.0x3.0
```

**ジェネリクスの落とし穴**：`List<Shape>`を書き出すときは、**`writerFor(new TypeReference<List<Shape>>() {})`で、要素の型を教える**必要があります（上の例）。教えないと、型の判別情報（`"type"`）が、出力されません。

**セキュリティ**：`@JsonTypeInfo(use = Id.CLASS)`のように、**JSONの中のクラス名で、任意のクラスをインスタンス化する**設定は、**脆弱性（デシリアライゼーション攻撃）**の原因になります。**`Id.NAME`と、許可する型の一覧**を使います。

## 6. ストリーミングAPI：巨大なJSON

**メモリに全体を載せず、トークンを順に読む**ことで、**数GBのJSON**も処理できます。

```java
import com.fasterxml.jackson.core.*;
import java.io.StringReader;

public class StreamingDemo {
    public static void main(String[] args) throws Exception {
        String json = "{\"items\":[{\"v\":1},{\"v\":2},{\"v\":3}]}";
        long sum = 0;
        try (JsonParser p = new JsonFactory().createParser(new StringReader(json))) {
            while (p.nextToken() != null) {
                if (p.currentToken() == JsonToken.FIELD_NAME && "v".equals(p.currentName())) {
                    p.nextToken();
                    sum += p.getIntValue();
                }
            }
        }
        System.out.println("v の合計: " + sum);
    }
}
```

**実行結果**

```
v の合計: 6
```

## 7. カスタムのシリアライザ

```java
import com.fasterxml.jackson.core.*;
import com.fasterxml.jackson.databind.*;
import com.fasterxml.jackson.databind.module.SimpleModule;
import java.io.IOException;

public class CustomDemo {
    record Money(long amount, String currency) {}

    static class MoneySerializer extends JsonSerializer<Money> {
        @Override public void serialize(Money v, JsonGenerator g, SerializerProvider p) throws IOException {
            g.writeString(v.amount() + " " + v.currency());           // "1000 JPY" の形式
        }
    }
    static class MoneyDeserializer extends JsonDeserializer<Money> {
        @Override public Money deserialize(JsonParser p, DeserializationContext c) throws IOException {
            String[] parts = p.getText().split(" ");
            return new Money(Long.parseLong(parts[0]), parts[1]);
        }
    }

    record Order(String id, Money total) {}

    public static void main(String[] args) throws Exception {
        ObjectMapper m = new ObjectMapper().registerModule(new SimpleModule()
            .addSerializer(Money.class, new MoneySerializer())
            .addDeserializer(Money.class, new MoneyDeserializer()));

        String json = m.writeValueAsString(new Order("A-1", new Money(1000, "JPY")));
        System.out.println(json);
        System.out.println(m.readValue(json, Order.class));
    }
}
```

**実行結果**

```
{"id":"A-1","total":"1000 JPY"}
Order[id=A-1, total=Money[amount=1000, currency=JPY]]
```

## 8. エラーの扱いと、設定

```java
import com.fasterxml.jackson.databind.*;
import com.fasterxml.jackson.core.JsonProcessingException;

public class ErrorDemo {
    record P(String name, int age) {}

    public static void main(String[] args) throws Exception {
        ObjectMapper m = new ObjectMapper();

        try { m.readValue("{\"name\":\"x\",\"age\":\"abc\"}", P.class); }
        catch (JsonProcessingException e) { System.out.println("型の不一致: " + e.getClass().getSimpleName()); }

        // 未知のキーは、既定ではエラー
        try { m.readValue("{\"name\":\"x\",\"age\":1,\"extra\":0}", P.class); }
        catch (JsonProcessingException e) { System.out.println("未知のキー: " + e.getClass().getSimpleName()); }

        // 設定で、許容する
        ObjectMapper lenient = new ObjectMapper().configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
        System.out.println(lenient.readValue("{\"name\":\"x\",\"age\":1,\"extra\":0}", P.class));
    }
}
```

**実行結果**

```
型の不一致: InvalidFormatException
未知のキー: UnrecognizedPropertyException
P[name=x, age=1]
```

## 使いどころの指針

- **`ObjectMapper`は、使い回す**。設定は、起動時に行う。
- **外部APIを呼ぶとき**は、**`FAIL_ON_UNKNOWN_PROPERTIES`を無効**にする（相手が項目を追加しても、壊れない）。
- **日時は、`JavaTimeModule` + ISO 8601**。
- **入力のJSONを、信用しない**（サイズ上限、深さの制限：`StreamReadConstraints`）。
- **巨大なJSON**は、ストリーミングAPI。
- **Gson**：シンプルだが、機能はJacksonより少ない。**JSON-B**：標準仕様。

公式：<https://github.com/FasterXML/jackson>（リンクは記憶に基づく）
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
