---
layout: default
title: リフレクションとアノテーション
parent: Java：中上級テクニック
grand_parent: Java
nav_order: 5
date: 2026-11-28
---

{% raw %}
# リフレクションとアノテーション

**実行時に、クラスの構造を調べて、操作する**仕組みです。Spring、Jackson、JUnit、Hibernateなどの**フレームワークの、土台**になっています。

## 1. リフレクションの基本

```java
import java.lang.reflect.*;
import java.util.*;

public class ReflectBasic {
    static class Person {
        private String name = "Taro";
        public int age = 30;
        public Person() {}
        public Person(String name, int age) { this.name = name; this.age = age; }
        public String greet(String other) { return name + " says hello to " + other; }
        private String secret() { return "秘密"; }
    }

    public static void main(String[] args) throws Exception {
        Class<?> c = Person.class;                      // または obj.getClass()、Class.forName("...")
        System.out.println(c.getSimpleName());

        // フィールドとメソッドの一覧
        for (Field f : c.getDeclaredFields()) System.out.println("field: " + Modifier.toString(f.getModifiers()) + " " + f.getType().getSimpleName() + " " + f.getName());
        Arrays.stream(c.getDeclaredMethods()).map(Method::getName).sorted().forEach(m -> System.out.println("method: " + m));

        // インスタンス生成とメソッド呼び出し
        Object p = c.getDeclaredConstructor(String.class, int.class).newInstance("Jiro", 25);
        Method greet = c.getMethod("greet", String.class);
        System.out.println(greet.invoke(p, "you"));

        // private へのアクセス（setAccessible）
        Field name = c.getDeclaredField("name");
        name.setAccessible(true);
        System.out.println("private フィールド: " + name.get(p));
        name.set(p, "Hanako");
        System.out.println(greet.invoke(p, "x"));
    }
}
```

**実行結果**

```
Person
field: private String name
field: public int age
method: greet
method: secret
Jiro says hello to you
private フィールド: Jiro
Hanako says hello to x
```

**注意点**

- **コンパイル時の型検査が効かない**（実行時エラーになる）。
- **`private`を破る**（`setAccessible`）と、カプセル化が壊れる。Java 9以降の**モジュールシステム**では、モジュール外のクラスへの`setAccessible`が、制限される（`--add-opens`で許可）。
- **通常の呼び出しより遅い**（`MethodHandle`や、コード生成で、改善できる）。

## 2. カスタムアノテーション

**コードに、メタデータを付ける**仕組みです。自作するときは、**保持期間（`@Retention`）**と**対象（`@Target`）**を指定します。

| `@Retention` | 内容 |
| --- | --- |
| `SOURCE` | ソースにだけ残る（`@Override`など。コンパイラやツールが使う） |
| `CLASS` | クラスファイルまでは残るが、実行時には見えない（既定） |
| **`RUNTIME`** | **実行時に、リフレクションで読める** |

## 3. アノテーションを使った、簡易バリデーション

```java
import java.lang.annotation.*;
import java.lang.reflect.Field;
import java.util.*;

public class Validator {

    @Retention(RetentionPolicy.RUNTIME)
    @Target(ElementType.FIELD)
    @interface NotBlank { String message() default "空にできません"; }

    @Retention(RetentionPolicy.RUNTIME)
    @Target(ElementType.FIELD)
    @interface Range { int min(); int max(); }

    static class User {
        @NotBlank String name;
        @Range(min = 18, max = 120) int age;
        User(String name, int age) { this.name = name; this.age = age; }
    }

    static List<String> validate(Object obj) throws IllegalAccessException {
        List<String> errors = new ArrayList<>();
        for (Field f : obj.getClass().getDeclaredFields()) {
            f.setAccessible(true);
            Object v = f.get(obj);
            if (f.isAnnotationPresent(NotBlank.class)) {
                if (v == null || v.toString().isBlank()) {
                    errors.add(f.getName() + ": " + f.getAnnotation(NotBlank.class).message());
                }
            }
            Range r = f.getAnnotation(Range.class);
            if (r != null) {
                int n = (Integer) v;
                if (n < r.min() || n > r.max()) errors.add(f.getName() + ": " + r.min() + "〜" + r.max() + " の範囲で指定");
            }
        }
        return errors;
    }

    public static void main(String[] args) throws Exception {
        System.out.println(validate(new User("Taro", 30)));
        System.out.println(validate(new User(" ", 10)));
    }
}
```

**実行結果**

```
[]
[name: 空にできません, age: 18〜120 の範囲で指定]
```

実務では、**Jakarta Bean Validation（Hibernate Validator）**が、同じ仕組みを、標準化しています。

## 4. 動的プロキシ（`java.lang.reflect.Proxy`）

**インターフェースの実装を、実行時に生成**し、**すべてのメソッド呼び出しを、1か所で受け取れます**。ログ、トランザクション、キャッシュ、アクセス制御などの、**横断的関心事（AOP）**に使われます（Spring AOP、MyBatis、Retrofitの内部）。

```java
import java.lang.reflect.*;
import java.util.*;

public class ProxyDemo {
    interface Calculator {
        int add(int a, int b);
        int mul(int a, int b);
    }

    static class RealCalculator implements Calculator {
        public int add(int a, int b) { return a + b; }
        public int mul(int a, int b) { return a * b; }
    }

    @SuppressWarnings("unchecked")
    static <T> T withLogging(T target, Class<T> iface) {
        InvocationHandler h = (proxy, method, args) -> {
            System.out.println("呼び出し: " + method.getName() + Arrays.toString(args));
            Object result = method.invoke(target, args);
            System.out.println("結果: " + result);
            return result;
        };
        return (T) Proxy.newProxyInstance(iface.getClassLoader(), new Class<?>[]{iface}, h);
    }

    public static void main(String[] args) {
        Calculator calc = withLogging(new RealCalculator(), Calculator.class);
        calc.add(2, 3);
        calc.mul(4, 5);
    }
}
```

**実行結果**

```
呼び出し: add[2, 3]
結果: 5
呼び出し: mul[4, 5]
結果: 20
```

**クラス（インターフェースを持たないもの）の、プロキシ**には、ByteBuddy、CGLIB（Springが内部で使用）などのライブラリを使います。

## 5. `MethodHandle`と`VarHandle`

| クラス | 内容 |
| --- | --- |
| `MethodHandle` | **型付けされた、メソッドへの参照**。リフレクションより高速（JITに最適化される） |
| `VarHandle` | フィールドや配列要素への、**アトミック操作を含む**、型安全なアクセス（`Unsafe`の代替） |

```java
import java.lang.invoke.*;

public class Handles {
    static class Counter { volatile int value; String hello(String n) { return "hello " + n; } }

    public static void main(String[] args) throws Throwable {
        MethodHandles.Lookup lookup = MethodHandles.lookup();
        MethodHandle mh = lookup.findVirtual(Counter.class, "hello", MethodType.methodType(String.class, String.class));
        System.out.println((String) mh.invoke(new Counter(), "world"));

        VarHandle vh = lookup.findVarHandle(Counter.class, "value", int.class);
        Counter c = new Counter();
        vh.set(c, 10);
        System.out.println(vh.compareAndSet(c, 10, 20) + " " + (int) vh.get(c));       // CAS
        System.out.println((int) vh.getAndAdd(c, 5) + " " + c.value);
    }
}
```

**実行結果**

```
hello world
true 20
20 25
```

## 6. `ServiceLoader`：プラグイン機構

**インターフェースの実装を、実行時に発見**して、読み込みます（JDBCドライバ、ログの実装など）。実装のJARを、クラスパスに置くだけで、有効になります。

```java
// 1) 拡張点のインターフェース
public interface Greeter { String greet(String name); }

// 2) 実装を、META-INF/services/com.example.Greeter ファイルに登録
//    （ファイルの中身：com.example.EnglishGreeter）
//    モジュールの場合は、module-info.java に provides ... with ... を書く

// 3) 利用側：すべての実装を、実行時に発見する
for (Greeter g : ServiceLoader.load(Greeter.class)) {
    System.out.println(g.greet("world"));
}
```

## 7. レコードと列挙型のリフレクション

```java
import java.lang.reflect.RecordComponent;
import java.util.*;

public class RecordReflect {
    record Point(int x, int y) {}
    enum Color { RED, GREEN, BLUE }

    public static void main(String[] args) throws Exception {
        Point p = new Point(3, 4);
        for (RecordComponent rc : Point.class.getRecordComponents()) {
            System.out.println(rc.getName() + " = " + rc.getAccessor().invoke(p));     // フィールド名と値を、汎用的に取り出す
        }
        System.out.println(Point.class.isRecord() + " " + Arrays.toString(Color.class.getEnumConstants()));
    }
}
```

**実行結果**

```
x = 3
y = 4
true [RED, GREEN, BLUE]
```

## 8. アノテーションプロセッサ（コンパイル時）

**コンパイル時に、アノテーションを読んで、コードを生成・検証**する仕組みです（`javax.annotation.processing`）。**Lombok、MapStruct、Dagger、AutoValue**などが、これを使います。**実行時のリフレクションを避ける**ため、**起動が速く、エラーをコンパイル時に検出**できます（[Lombok](../libs/lombok.html)を参照）。

## 9. 使いどころの指針

- **アプリケーションのコード**では、リフレクションを避ける（型安全性、可読性、性能）。
- **フレームワーク、シリアライザ、DIコンテナ、テストツール**を書くときに、使う。
- **`setAccessible`の乱用は、避ける**。
- **ネイティブイメージ（GraalVM）**では、リフレクションの設定が必要になる（静的解析が、実行時の動的な動作を、予測できないため）。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
