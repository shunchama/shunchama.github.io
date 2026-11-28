---
layout: default
title: 関数型スタイルと設計のテクニック
parent: Java：中上級テクニック
grand_parent: Java
nav_order: 3
date: 2026-11-28
---

{% raw %}
# 関数型スタイルと設計のテクニック

Javaで、**バグが入りにくい、読みやすいコード**を書くための、設計の方法です。

## 1. イミュータブル（不変）なオブジェクト

**作った後に、変更できない**オブジェクトは、**スレッド間で安全に共有**でき、**状態の推測が簡単**です。

| 手段 | 内容 |
| --- | --- |
| `record` | 不変のデータクラス（フィールドは`final`） |
| `final`フィールド、`private` | 手書きのクラス |
| **防御的コピー** | コレクションを受け取る/返すときに、コピーする |
| `List.copyOf` / `Map.copyOf` | **変更できないコピー**を作る |

```java
import java.util.*;

public class Immutable {
    record Team(String name, List<String> members) {
        Team {
            members = List.copyOf(members);        // 防御的コピー：呼び出し側の変更が、影響しない
        }
        Team withMember(String m) {                // 変更せずに、新しいオブジェクトを返す
            List<String> next = new ArrayList<>(members);
            next.add(m);
            return new Team(name, next);
        }
    }

    public static void main(String[] args) {
        List<String> src = new ArrayList<>(List.of("A", "B"));
        Team t = new Team("dev", src);
        src.add("C");                              // 元のリストを変えても、Team には影響しない
        System.out.println(t.members());

        Team t2 = t.withMember("D");
        System.out.println(t.members() + " → " + t2.members());

        try { t.members().add("X"); }
        catch (UnsupportedOperationException e) { System.out.println("変更不可"); }
    }
}
```

**実行結果**

```
[A, B]
[A, B] → [A, B, D]
変更不可
```

## 2. 純粋関数と副作用の分離

**同じ入力に、同じ出力を返し、外部に影響を与えない**関数（**純粋関数**）は、テストしやすく、並列にも安全です。**I/Oなどの副作用は、外側（境界）に押し出します**。

## 3. 高階関数と関数の合成

```java
import java.util.*;
import java.util.function.*;

public class Compose {
    public static void main(String[] args) {
        Function<String, String> trim = String::trim;
        Function<String, String> upper = String::toUpperCase;
        Function<String, Integer> length = String::length;

        Function<String, Integer> pipeline = trim.andThen(upper).andThen(length);
        System.out.println(pipeline.apply("  hello "));

        // 関数を返す関数（カリー化）
        Function<Integer, Function<Integer, Integer>> add = a -> b -> a + b;
        Function<Integer, Integer> add10 = add.apply(10);
        System.out.println(add10.apply(5));

        // 述語の合成
        Predicate<String> notEmpty = s -> !s.isEmpty();
        Predicate<String> shortStr = s -> s.length() < 5;
        System.out.println(List.of("", "ab", "abcdef").stream().filter(notEmpty.and(shortStr)).toList());

        // 振る舞いを、引数で渡す（戦略パターンの代わり）
        BinaryOperator<Integer> op = Math::max;
        System.out.println(List.of(3, 9, 4).stream().reduce(op).get());
    }
}
```

**実行結果**

```
5
15
[ab]
9
```

## 4. メモ化（キャッシュ）

**同じ入力の計算を、繰り返さない**ための、高階関数です。

```java
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;
import java.util.function.Function;

public class Memo {
    static <T, R> Function<T, R> memoize(Function<T, R> f) {
        Map<T, R> cache = new ConcurrentHashMap<>();
        return x -> cache.computeIfAbsent(x, f);
    }

    static int calls = 0;

    public static void main(String[] args) {
        Function<Integer, Integer> slowSquare = n -> { calls++; return n * n; };
        Function<Integer, Integer> fast = memoize(slowSquare);

        System.out.println(fast.apply(9) + " " + fast.apply(9) + " " + fast.apply(9));
        System.out.println("実際の計算回数: " + calls);
    }
}
```

**実行結果**

```
81 81 81
実際の計算回数: 1
```

（再帰関数で、`computeIfAbsent`の中から、同じマップを更新すると、`ConcurrentHashMap`では例外になることがあります。動的計画法は、配列やループで書く方が確実です。）

## 5. 遅延評価（`Supplier`）

**必要になるまで、計算しない**。ログのメッセージ生成や、重い初期化に使います。

```java
import java.util.function.Supplier;

public class Lazy {
    static class LazyValue<T> {
        private Supplier<T> supplier;
        private T value;
        LazyValue(Supplier<T> s) { this.supplier = s; }
        synchronized T get() {
            if (supplier != null) { value = supplier.get(); supplier = null; }
            return value;
        }
    }

    public static void main(String[] args) {
        LazyValue<String> v = new LazyValue<>(() -> { System.out.println("計算中..."); return "結果"; });
        System.out.println("作成直後（まだ計算されない）");
        System.out.println(v.get());
        System.out.println(v.get());        // 2回目は、計算されない
    }
}
```

**実行結果**

```
作成直後（まだ計算されない）
計算中...
結果
結果
```

## 6. Result型：例外を使わないエラーの表現

**成功か失敗かを、型で表す**と、**エラー処理の漏れを、コンパイラが検出**できます（`sealed`とパターンマッチングを使う）。

```java
import java.util.function.Function;

public class ResultType {

    sealed interface Result<T> permits Ok, Err {}
    record Ok<T>(T value) implements Result<T> {}
    record Err<T>(String error) implements Result<T> {}

    static Result<Integer> parse(String s) {
        try { return new Ok<>(Integer.parseInt(s)); }
        catch (NumberFormatException e) { return new Err<>("数値ではない: " + s); }
    }

    static Result<Integer> safeDivide(int a, int b) {
        return b == 0 ? new Err<>("0で割れない") : new Ok<>(a / b);
    }

    // map と flatMap：成功のときだけ、次の処理に進む
    static <T, R> Result<R> flatMap(Result<T> r, Function<T, Result<R>> f) {
        return switch (r) {
            case Ok<T> ok -> f.apply(ok.value());
            case Err<T> err -> new Err<>(err.error());
        };
    }

    static String show(Result<Integer> r) {
        return switch (r) {
            case Ok<Integer> ok -> "成功: " + ok.value();
            case Err<Integer> err -> "失敗: " + err.error();
        };
    }

    public static void main(String[] args) {
        System.out.println(show(flatMap(parse("20"), n -> safeDivide(100, n))));
        System.out.println(show(flatMap(parse("0"), n -> safeDivide(100, n))));
        System.out.println(show(flatMap(parse("x"), n -> safeDivide(100, n))));
    }
}
```

**実行結果**

```
成功: 5
失敗: 0で割れない
失敗: 数値ではない: x
```

## 7. Optionalの正しい使い方

| 良い使い方 | 避ける使い方 |
| --- | --- |
| **メソッドの戻り値**で、「ない」ことを表す | フィールド、引数、コレクションの要素にする |
| `map`、`flatMap`、`orElse`、`orElseGet`、`orElseThrow`で、**連鎖**させる | `isPresent()` + `get()`（`null`チェックと同じ） |
| `orElseGet(() -> 重い計算)`：**必要なときだけ計算** | `orElse(重い計算)`：**常に評価される** |

```java
import java.util.*;

public class OptionalUse {
    record User(String name, Optional<String> email) {}

    static Optional<User> find(String name) {
        return name.equals("taro") ? Optional.of(new User("taro", Optional.of("taro@example.com")))
             : name.equals("jiro") ? Optional.of(new User("jiro", Optional.empty()))
             : Optional.empty();
    }

    public static void main(String[] args) {
        for (String n : List.of("taro", "jiro", "nobody")) {
            String mail = find(n)
                .flatMap(User::email)                    // Optional の連鎖
                .map(String::toLowerCase)
                .orElse("(メールなし)");
            System.out.println(n + " → " + mail);
        }
        // 見つからない場合に、例外にする
        try { find("nobody").orElseThrow(() -> new NoSuchElementException("ユーザーなし")); }
        catch (NoSuchElementException e) { System.out.println(e.getMessage()); }
    }
}
```

**実行結果**

```
taro → taro@example.com
jiro → (メールなし)
nobody → (メールなし)
ユーザーなし
```

## 8. Builderパターン（引数が多いとき）

```java
public class BuilderDemo {

    static final class Request {
        private final String url, method;
        private final int timeoutMs;
        private final boolean followRedirects;

        private Request(Builder b) {
            this.url = b.url; this.method = b.method;
            this.timeoutMs = b.timeoutMs; this.followRedirects = b.followRedirects;
        }

        static Builder builder(String url) { return new Builder(url); }

        static final class Builder {
            private final String url;                    // 必須
            private String method = "GET";               // 既定値のある、省略可能な項目
            private int timeoutMs = 3000;
            private boolean followRedirects = true;

            private Builder(String url) { this.url = url; }
            Builder method(String m) { this.method = m; return this; }
            Builder timeoutMs(int t) { this.timeoutMs = t; return this; }
            Builder followRedirects(boolean f) { this.followRedirects = f; return this; }

            Request build() {
                if (timeoutMs <= 0) throw new IllegalArgumentException("timeout は正の値");   // 検証は、ここで一括
                return new Request(this);
            }
        }

        @Override public String toString() {
            return method + " " + url + " timeout=" + timeoutMs + " redirects=" + followRedirects;
        }
    }

    public static void main(String[] args) {
        System.out.println(Request.builder("https://example.com").build());
        System.out.println(Request.builder("https://example.com/api").method("POST").timeoutMs(500).followRedirects(false).build());
    }
}
```

**実行結果**

```
GET https://example.com timeout=3000 redirects=true
POST https://example.com/api timeout=500 redirects=false
```

（`record`で、項目が少ないなら、Builderは不要です。項目が多く、省略可能なものが多いときに有効です。）

## 9. 設計の心得

- **まず、イミュータブルにして**、変更が必要になった項目だけを可変にする。
- **`null`を返さない**（`Optional`、空のコレクション、例外、Result型）。
- **コンストラクタで、不正な状態を作らせない**（検証する）。
- **メソッドは、短く、1つのことをする**。副作用を持つメソッドと、値を返すメソッドを、区別する。
- **「パラメータを増やす」より、「型を作る」**。`(String, String, int)`の引数ではなく、`record`にする。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
