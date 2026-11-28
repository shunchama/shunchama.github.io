---
layout: default
title: 継承とインターフェース
parent: Java：基礎
grand_parent: Java
nav_order: 7
date: 2026-11-28
---

{% raw %}
# 継承とインターフェース

## 継承（`extends`）

既存のクラスを引き継いで、機能を追加・変更します。Javaは**単一継承**（親クラスは1つだけ）です。

```java
public class InheritDemo {

    static class Animal {
        protected final String name;
        Animal(String name) { this.name = name; }
        String sound() { return "..."; }
        void speak() { System.out.println(name + "：" + sound()); }
    }

    static class Dog extends Animal {
        Dog(String name) { super(name); }          // 親のコンストラクタを呼ぶ
        @Override String sound() { return "ワン"; }
    }

    static class Cat extends Animal {
        Cat(String name) { super(name); }
        @Override String sound() { return "ニャー"; }
    }

    public static void main(String[] args) {
        Animal[] animals = {new Dog("ポチ"), new Cat("タマ"), new Animal("謎")};
        for (Animal a : animals) {
            a.speak();                              // 実際の型のメソッドが呼ばれる（多態性）
        }
    }
}
```

**実行結果**

```
ポチ：ワン
タマ：ニャー
謎：...
```

- `@Override`：上書きであることを明示する。**間違いをコンパイラが検出**してくれる。
- **多態性（ポリモーフィズム）**：親の型の変数から、子のメソッドが呼ばれる。

## 抽象クラス

**一部のメソッドを、実装せずに宣言**し、子クラスに実装させるクラスです。インスタンスは作れません。

```java
public class AbstractDemo {

    static abstract class Shape {
        abstract double area();                    // 実装は子クラスに任せる
        void describe() {
            System.out.printf("%s の面積: %.2f%n", getClass().getSimpleName(), area());
        }
    }

    static class Circle extends Shape {
        final double r;
        Circle(double r) { this.r = r; }
        double area() { return Math.PI * r * r; }
    }

    static class Rectangle extends Shape {
        final double w, h;
        Rectangle(double w, double h) { this.w = w; this.h = h; }
        double area() { return w * h; }
    }

    public static void main(String[] args) {
        new Circle(2).describe();
        new Rectangle(3, 4).describe();
    }
}
```

**実行結果**

```
Circle の面積: 12.57
Rectangle の面積: 12.00
```

## インターフェース

**クラスが持つべきメソッドの「約束」**です。クラスは、複数のインターフェースを実装（`implements`）できます。

```java
import java.util.*;

public class InterfaceDemo {

    interface Greeter {
        String name();
        default String greet() {                  // デフォルトメソッド
            return "こんにちは、" + name() + "さん";
        }
        static Greeter of(String n) { return () -> n; }   // 静的メソッド
    }

    interface Flyable { String fly(); }
    interface Swimmable { String swim(); }

    static class Duck implements Flyable, Swimmable {     // 複数のインターフェースを実装
        public String fly() { return "飛ぶ"; }
        public String swim() { return "泳ぐ"; }
    }

    public static void main(String[] args) {
        System.out.println(Greeter.of("太郎").greet());

        Duck d = new Duck();
        System.out.println(d.fly() + "・" + d.swim());

        List<Flyable> list = List.of(new Duck(), () -> "ヘリコプターも飛ぶ");
        for (Flyable f : list) System.out.println(f.fly());
    }
}
```

**実行結果**

```
こんにちは、太郎さん
飛ぶ・泳ぐ
飛ぶ
ヘリコプターも飛ぶ
```

### 抽象クラスとインターフェースの使い分け

| | 抽象クラス | インターフェース |
| --- | --- | --- |
| 継承できる数 | 1つ | 複数の実装が可能 |
| フィールド | 持てる（状態を持てる） | 定数のみ |
| 使いどころ | **共通の実装と状態**を持たせたい | **「できること」の約束**を表したい |

迷ったら、まず**インターフェース**を検討します。

## `instanceof`とキャスト

```java
public class InstanceofDemo {
    static class A {}
    static class B extends A { void onlyB() { System.out.println("Bだけのメソッド"); } }

    public static void main(String[] args) {
        A x = new B();
        if (x instanceof B b) {           // 型を判定して、同時に変数に束縛（Java 16以降）
            b.onlyB();
        }
        System.out.println(x instanceof B);
    }
}
```

**実行結果**

```
Bだけのメソッド
true
```

## `Object`の継承

すべてのクラスは、暗黙に`Object`を継承しています。`toString`、`equals`、`hashCode`などは、`Object`から引き継いだものです（[クラスとオブジェクト](./classes.html)を参照）。

## 継承より委譲（コンポジション）

継承は強い結びつきを作ります。**「Aは、Bの一種である」**（is-a）が成り立つときだけ、継承を使い、**「Aは、Bを持っている」**（has-a）なら、**フィールドとして持つ（委譲）**のが一般的に推奨されます。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
