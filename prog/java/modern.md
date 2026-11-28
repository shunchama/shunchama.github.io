---
layout: default
title: モダンJava（record・sealedなど）
parent: Java：基礎
grand_parent: Java
nav_order: 11
date: 2026-11-28
---

{% raw %}
# モダンJava（record・sealedなど）

Java 17、21で、書き方がより簡潔になりました。

## record（Java 16以降）

**データを持つだけのクラス**を、1行で書けます。コンストラクタ、ゲッター、`equals`、`hashCode`、`toString`が自動で作られます。**フィールドは、変更できません**。

```java
import java.util.*;

public class RecordDemo {
    record Point(int x, int y) {
        // 検証付きのコンストラクタ（コンパクトコンストラクタ）
        Point {
            if (x < 0 || y < 0) throw new IllegalArgumentException("負の値は不可");
        }
        // メソッドも持てる
        double distance() { return Math.sqrt(x * x + y * y); }
        // 静的ファクトリ
        static Point origin() { return new Point(0, 0); }
    }

    public static void main(String[] args) {
        Point a = new Point(3, 4);
        System.out.println(a);                               // Point[x=3, y=4]
        System.out.println(a.x() + " " + a.distance());      // ゲッターは x()
        System.out.println(a.equals(new Point(3, 4)));        // true
        System.out.println(Point.origin());
        System.out.println(new HashSet<>(List.of(a, new Point(3, 4))).size());   // 1
    }
}
```

**実行結果**

```
Point[x=3, y=4]
3 5.0
true
Point[x=0, y=0]
1
```

## enum

**決まった値の集まり**を表します。メソッドやフィールドも持てます。

```java
public class EnumDemo {
    enum Planet {
        EARTH(5.97e24, 6.37e6), MARS(6.42e23, 3.39e6);

        private final double mass, radius;
        Planet(double mass, double radius) { this.mass = mass; this.radius = radius; }
        double gravity() { return 6.67e-11 * mass / (radius * radius); }
    }

    enum Level { LOW, MIDDLE, HIGH }

    public static void main(String[] args) {
        for (Planet p : Planet.values()) {
            System.out.printf("%s: %.2f%n", p, p.gravity());
        }
        Level l = Level.valueOf("MIDDLE");
        System.out.println(l + " " + l.ordinal() + " " + l.compareTo(Level.HIGH));

        String s = switch (l) {                    // enum は、網羅性が検査される
            case LOW -> "低";
            case MIDDLE -> "中";
            case HIGH -> "高";
        };
        System.out.println(s);
    }
}
```

**実行結果**

```
EARTH: 9.81
MARS: 3.73
MIDDLE 1 -1
中
```

## sealedクラスとパターンマッチング（Java 17〜21）

**継承できるクラスを限定**（`sealed`）して、`switch`で**型ごとに分岐**（パターンマッチング）すると、**漏れがコンパイル時に検出されます**。

```java
public class SealedDemo {

    sealed interface Shape permits Circle, Rect, Triangle {}
    record Circle(double r) implements Shape {}
    record Rect(double w, double h) implements Shape {}
    record Triangle(double base, double height) implements Shape {}

    static double area(Shape s) {
        return switch (s) {                            // すべての型を網羅しているので、default は不要
            case Circle c -> Math.PI * c.r() * c.r();
            case Rect r -> r.w() * r.h();
            case Triangle t -> t.base() * t.height() / 2;
        };
    }

    public static void main(String[] args) {
        System.out.printf("%.2f%n", area(new Circle(1)));
        System.out.printf("%.2f%n", area(new Rect(3, 4)));
        System.out.printf("%.2f%n", area(new Triangle(3, 4)));
    }
}
```

**実行結果**

```
3.14
12.00
6.00
```

`Shape`に新しい型を追加すると、**`area`の`switch`がコンパイルエラーになり、対応漏れに気づけます**。

## switchのパターンマッチング（Java 21）

```java
public class PatternDemo {
    static String describe(Object o) {
        return switch (o) {
            case null -> "null";
            case Integer i when i > 100 -> "大きな整数: " + i;     // ガード付き
            case Integer i -> "整数: " + i;
            case String s -> "文字列（" + s.length() + "文字）";
            case int[] a -> "int配列（" + a.length + "要素）";
            default -> "その他: " + o.getClass().getSimpleName();
        };
    }

    public static void main(String[] args) {
        System.out.println(describe(42));
        System.out.println(describe(1000));
        System.out.println(describe("hello"));
        System.out.println(describe(new int[3]));
        System.out.println(describe(3.14));
        System.out.println(describe(null));
    }
}
```

**実行結果**

```
整数: 42
大きな整数: 1000
文字列（5文字）
int配列（3要素）
その他: Double
null
```

## recordパターン（Java 21）

recordの中身を、**分解して取り出す**ことができます。

```java
public class RecordPattern {
    record Point(int x, int y) {}
    record Line(Point from, Point to) {}

    static String show(Object o) {
        if (o instanceof Line(Point(var x1, var y1), Point(var x2, var y2))) {
            return "線分 (" + x1 + "," + y1 + ")→(" + x2 + "," + y2 + ")";
        }
        return "その他";
    }

    public static void main(String[] args) {
        System.out.println(show(new Line(new Point(0, 0), new Point(3, 4))));
    }
}
```

**実行結果**

```
線分 (0,0)→(3,4)
```

## そのほかの新しい機能

| 機能 | バージョン | 内容 |
| --- | --- | --- |
| `var` | 10 | ローカル変数の型推論 |
| switch式 | 14 | 値を返す`switch` |
| テキストブロック | 15 | `"""`で複数行の文字列 |
| `record` | 16 | データクラス |
| `instanceof`のパターン | 16 | `if (o instanceof String s)` |
| `sealed` | 17 | 継承の限定 |
| switchのパターンマッチング | 21 | 型での分岐 |
| 仮想スレッド | 21 | 軽量なスレッド（[並行処理](./concurrency.html)を参照） |
| Sequenced Collections | 21 | `getFirst()`、`getLast()`、`reversed()` |

```java
import java.util.*;

public class Sequenced {
    public static void main(String[] args) {
        List<Integer> list = new ArrayList<>(List.of(1, 2, 3));
        System.out.println(list.getFirst() + " " + list.getLast());   // Java 21
        System.out.println(list.reversed());
    }
}
```

**実行結果**

```
1 3
[3, 2, 1]
```
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
