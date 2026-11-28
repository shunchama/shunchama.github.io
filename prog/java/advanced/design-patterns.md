---
layout: default
title: 設計パターンの実践
parent: Java：中上級テクニック
grand_parent: Java
nav_order: 8
date: 2026-11-28
---

{% raw %}
# 設計パターンの実践

GoFのデザインパターンを、**モダンJava（ラムダ、record、sealed）で、簡潔に書く**方法を紹介します。**パターンを使うこと自体が、目的ではありません**。「変更しやすさ」のための、道具です。

## 1. Strategy：振る舞いを、差し替える

**アルゴリズムを、部品として切り出して、差し替え可能**にします。**関数型インターフェース+ラムダ**で、クラスを作らずに書けます。

```java
import java.util.*;
import java.util.function.*;

public class StrategyDemo {
    enum Plan {
        REGULAR(price -> price),
        MEMBER(price -> (int) (price * 0.9)),
        SALE(price -> Math.max(0, price - 500));

        private final IntUnaryOperator discount;
        Plan(IntUnaryOperator d) { this.discount = d; }
        int apply(int price) { return discount.applyAsInt(price); }
    }

    public static void main(String[] args) {
        for (Plan p : Plan.values()) {
            System.out.println(p + ": " + p.apply(3000));
        }
        // 呼び出し側で、その場で戦略を作ることもできる
        IntUnaryOperator custom = price -> price / 2;
        System.out.println("custom: " + custom.applyAsInt(3000));
    }
}
```

**実行結果**

```
REGULAR: 3000
MEMBER: 2700
SALE: 2500
custom: 1500
```

## 2. Observer：変更を通知する

```java
import java.util.*;
import java.util.function.Consumer;

public class ObserverDemo {
    static class EventBus<T> {
        private final List<Consumer<T>> listeners = new ArrayList<>();

        Runnable subscribe(Consumer<T> l) {
            listeners.add(l);
            return () -> listeners.remove(l);            // 解除用の関数を返す（解除し忘れを防ぎやすい）
        }
        void publish(T event) { new ArrayList<>(listeners).forEach(l -> l.accept(event)); }   // 通知中の変更に備え、コピーして反復
    }

    record OrderPlaced(String id, int amount) {}

    public static void main(String[] args) {
        EventBus<OrderPlaced> bus = new EventBus<>();
        bus.subscribe(e -> System.out.println("メール送信: " + e.id()));
        Runnable unsubscribe = bus.subscribe(e -> System.out.println("在庫更新: " + e.amount()));

        bus.publish(new OrderPlaced("A-1", 3));
        unsubscribe.run();
        bus.publish(new OrderPlaced("A-2", 5));
    }
}
```

**実行結果**

```
メール送信: A-1
在庫更新: 3
メール送信: A-2
```

## 3. Visitor：sealedとパターンマッチングで

**データ構造と、その処理を分離**します。従来のVisitorは、冗長でしたが、**`sealed` + `switch`のパターンマッチング**で、簡潔になります。**新しい型を追加したとき、処理の追加漏れを、コンパイラが検出**します。

```java
public class VisitorDemo {
    sealed interface Expr permits Num, Add, Mul, Neg {}
    record Num(double value) implements Expr {}
    record Add(Expr left, Expr right) implements Expr {}
    record Mul(Expr left, Expr right) implements Expr {}
    record Neg(Expr operand) implements Expr {}

    // 処理1：評価
    static double eval(Expr e) {
        return switch (e) {
            case Num n -> n.value();
            case Add a -> eval(a.left()) + eval(a.right());
            case Mul m -> eval(m.left()) * eval(m.right());
            case Neg n -> -eval(n.operand());
        };
    }

    // 処理2：文字列化（データ構造は、変更せずに、処理を追加できる）
    static String show(Expr e) {
        return switch (e) {
            case Num n -> String.valueOf(n.value());
            case Add a -> "(" + show(a.left()) + " + " + show(a.right()) + ")";
            case Mul m -> show(m.left()) + " * " + show(m.right());
            case Neg n -> "-" + show(n.operand());
        };
    }

    public static void main(String[] args) {
        Expr e = new Add(new Num(2), new Mul(new Num(3), new Neg(new Num(4))));
        System.out.println(show(e) + " = " + eval(e));
    }
}
```

**実行結果**

```
(2.0 + 3.0 * -4.0) = -10.0
```

## 4. Decorator：機能を重ねる

```java
import java.util.function.Function;

public class DecoratorDemo {
    interface TextProcessor { String process(String s); }

    // 同じインターフェースを実装して、別の処理を「包む」
    record Trim() implements TextProcessor { public String process(String s) { return s.trim(); } }
    record Upper(TextProcessor inner) implements TextProcessor { public String process(String s) { return inner.process(s).toUpperCase(); } }
    record Bracket(TextProcessor inner) implements TextProcessor { public String process(String s) { return "[" + inner.process(s) + "]"; } }

    public static void main(String[] args) {
        TextProcessor p = new Bracket(new Upper(new Trim()));
        System.out.println(p.process("  hello  "));

        // 関数の合成で、同じことをする
        Function<String, String> f = Function.<String>identity().andThen(String::trim).andThen(String::toUpperCase).andThen(s -> "[" + s + "]");
        System.out.println(f.apply("  hello  "));
    }
}
```

**実行結果**

```
[HELLO]
[HELLO]
```

## 5. Factory：生成を、隠す

```java
import java.util.*;
import java.util.function.Supplier;

public class FactoryDemo {
    interface Notifier { void send(String msg); }
    record EmailNotifier() implements Notifier { public void send(String m) { System.out.println("[email] " + m); } }
    record SmsNotifier() implements Notifier { public void send(String m) { System.out.println("[sms] " + m); } }

    // 登録式のファクトリ：新しい種類を、既存のコードを変えずに追加できる
    static final Map<String, Supplier<Notifier>> REGISTRY = new TreeMap<>();
    static {
        REGISTRY.put("email", EmailNotifier::new);
        REGISTRY.put("sms", SmsNotifier::new);
    }

    static Notifier create(String type) {
        Supplier<Notifier> s = REGISTRY.get(type);
        if (s == null) throw new IllegalArgumentException("未対応: " + type);
        return s.get();
    }

    public static void main(String[] args) {
        create("email").send("こんにちは");
        create("sms").send("こんにちは");
        try { create("fax"); } catch (IllegalArgumentException e) { System.out.println(e.getMessage()); }
    }
}
```

**実行結果**

```
[email] こんにちは
[sms] こんにちは
未対応: fax
```

## 6. Singleton：避けられるなら、避ける

**グローバルな状態**は、テストを難しくし、依存関係を隠します。**どうしても必要なら**、`enum`が、最も安全です（シリアライズやリフレクションにも強い）。

```java
public class SingletonDemo {
    enum Config {
        INSTANCE;
        private String env = "dev";
        String env() { return env; }
        void setEnv(String e) { this.env = e; }
    }

    public static void main(String[] args) {
        Config.INSTANCE.setEnv("prod");
        System.out.println(Config.INSTANCE.env());
    }
}
```

**実行結果**

```
prod
```

**代替**：**依存性の注入（DI）**。インスタンスを、**コンストラクタで受け取る**。

## 7. 依存性の注入（DI）：手動で

**クラスが、自分で依存先を`new`せず、外から受け取る**。**テストで、偽物に差し替えられ**ます（Spring、Guice、Daggerなどは、この組み立てを、自動化する）。

```java
import java.util.*;

public class DiDemo {
    interface UserRepository { Optional<String> findName(int id); }
    interface Clock { int hour(); }

    // 依存を、コンストラクタで受け取る
    static class GreetingService {
        private final UserRepository repo;
        private final Clock clock;
        GreetingService(UserRepository repo, Clock clock) { this.repo = repo; this.clock = clock; }

        String greet(int id) {
            String name = repo.findName(id).orElse("guest");
            return (clock.hour() < 12 ? "おはよう" : "こんにちは") + "、" + name;
        }
    }

    public static void main(String[] args) {
        // 本番：本物（ここでは、簡易な実装）
        UserRepository repo = id -> id == 1 ? Optional.of("太郎") : Optional.empty();

        // テスト：時刻を固定した、偽の Clock を渡せる
        System.out.println(new GreetingService(repo, () -> 9).greet(1));
        System.out.println(new GreetingService(repo, () -> 15).greet(1));
        System.out.println(new GreetingService(repo, () -> 15).greet(99));
    }
}
```

**実行結果**

```
おはよう、太郎
こんにちは、太郎
こんにちは、guest
```

## 8. Template Method：処理の骨組み

**全体の流れ**を、親クラスに書き、**一部の手順**だけを、子クラスで実装します。**継承を使うので、柔軟性が低い**。**ラムダを引数で渡す**方が、簡潔な場合が多くあります。

```java
import java.util.function.Supplier;

public class TemplateDemo {
    // 「前後の処理」を共通化し、中身だけを、ラムダで渡す
    static <T> T measure(String label, Supplier<T> task) {
        long t0 = System.nanoTime();
        try {
            return task.get();
        } finally {
            System.out.println(label + " 完了（時間は、環境で変わる）");
        }
    }

    public static void main(String[] args) {
        int result = measure("合計計算", () -> {
            int s = 0;
            for (int i = 1; i <= 100; i++) s += i;
            return s;
        });
        System.out.println(result);
    }
}
```

**実行結果**

```
合計計算 完了（時間は、環境で変わる）
5050
```

## 9. 設計原則（SOLID）

| 原則 | 内容 |
| --- | --- |
| **S**：単一責任 | クラスは、**変更する理由を、1つだけ**持つ |
| **O**：開放閉鎖 | **拡張に開き、修正に閉じる**（既存のコードを、変えずに追加できる） |
| **L**：リスコフの置換 | 親の型を、子の型で置き換えても、**正しく動く** |
| **I**：インターフェース分離 | **使わないメソッドを、強制しない**（小さなインターフェース） |
| **D**：依存性逆転 | **具体ではなく、抽象に依存**する |

## 10. 心得

- **まず、単純に書く**。**同じ変更が、何度も入る箇所**に、パターンを適用する。
- **継承より、委譲（コンポジション）**。
- **インターフェースと、小さなクラス**で、組み立てる。
- **パターン名は、コミュニケーションの道具**。チームで共通の語彙として使う。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
