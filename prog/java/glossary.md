---
layout: default
title: Java：用語集
parent: Java
nav_order: 4
date: 2026-11-29
---

# Java：用語集

Javaの用語を、**分野ごと**にまとめました。右端の「詳しくは」から、解説ページへ移動できます。**忘れやすい用語**は、実際のコード例のページへ、リンクしています。


## まず、これだけ：クラスとインスタンス

| 用語 | たとえ | 内容 |
| --- | --- | --- |
| **クラス** | **たい焼きの型** | **設計図**。「どんなデータを持ち、何ができるか」を、決めたもの |
| **インスタンス**（オブジェクト） | **型から焼いた、たい焼き1個** | クラスから、`new`で作った**実体**。1つ1つが、**別々のデータ**を持つ |
| **フィールド** | たい焼きの「あんこの種類」 | インスタンスが持つ**データ** |
| **メソッド** | たい焼きの「食べる」 | インスタンスができる**処理** |
| **コンストラクタ** | 型に生地を流し込む手順 | `new`のときに呼ばれる、**初期化の処理** |

**インスタンスを作る＝`new`する**、と覚えると、迷いません。

```java
public class Dog {
    String name;                       // フィールド（このクラスの、データ）
    int age;

    Dog(String name, int age) {        // コンストラクタ（インスタンスを作るときの初期化）
        this.name = name;
        this.age = age;
    }

    void bark() {                      // メソッド（このクラスの、処理）
        System.out.println(name + "：ワン！");
    }

    public static void main(String[] args) {
        Dog a = new Dog("ポチ", 3);     // new で、インスタンスを作る
        Dog b = new Dog("タロ", 5);     // 同じクラスから、別のインスタンス
        a.bark();
        b.bark();
        System.out.println(a == b);                  // 別の実体なので false
        a.age = 4;                                   // a だけが変わる
        System.out.println(a.age + " " + b.age);
        Dog c = a;                                   // 参照のコピー：c は a と、同じ実体を指す
        c.name = "ポチ2世";
        System.out.println(a.name);                  // a の名前も変わる
    }
}
```

**実行結果**

```
ポチ：ワン！
タロ：ワン！
false
4 5
ポチ2世
```

- `Dog`が**クラス**、`a`と`b`が**インスタンス**です。
- `a`と`b`は、**同じクラスから作っても、別々の実体**です（`a.age`を変えても、`b.age`は変わらない）。
- `Dog c = a;`は、**実体のコピーではなく、同じ実体を指す「参照」のコピー**です。だから、`c`を変えると、`a`も変わります。

## 目次

- [実行環境・基本](#g0)
- [言語の基本・オブジェクト指向](#g1)
- [型・ジェネリクス・メタ](#g2)
- [例外](#g3)
- [コレクション・Stream・関数型](#g4)
- [並行処理](#g5)
- [ビルド・テスト・周辺](#g6)


<h2 id="g0">実行環境・基本</h2>

| 用語 | 正式名・読み | 意味 | 詳しくは |
| --- | --- | --- | --- |
| **JDK** | Java Development Kit | **開発に必要な一式**（コンパイラ`javac`、`java`コマンド、各種ツール、標準ライブラリ）。 | [はじめに](./intro.html) |
| **JRE** | Java Runtime Environment | **実行だけ**に必要な環境（JVM＋標準ライブラリ）。現在は、JDKだけを入れるのが一般的。 |  |
| **JVM** | Java Virtual Machine | **バイトコードを実行する仮想マシン**。OSの違いを吸収する。 | [JVMと性能](./advanced/jvm-performance.html) |
| **バイトコード** |  | `javac`が作る、**JVM用の中間コード**（`.class`ファイル）。 |  |
| **JIT** | Just-In-Time コンパイラ | **実行中に、頻繁に使われるコードを、機械語へ**コンパイルする仕組み。最初は遅く、慣れると速くなる（ウォームアップ）。 | [JVMと性能](./advanced/jvm-performance.html) |
| **GC** | Garbage Collection | **使われなくなったオブジェクトを、自動で回収**する仕組み。G1、ZGCなど。 | [JVMと性能](./advanced/jvm-performance.html) |
| **ヒープ** |  | オブジェクトが置かれるメモリ領域。GCの対象。 |  |
| **スタック** |  | メソッド呼び出しごとの、ローカル変数などを置く領域（スレッドごと）。 |  |
| **クラスパス** | classpath | **クラスやJARを探す場所**の一覧（`-cp`）。 |  |
| **パッケージ** | package | クラスを、**名前空間でまとめる**単位（`com.example.app`）。 | [クラス](./classes.html) |
| **モジュール** | JPMS | Java 9の**モジュールシステム**。`module-info.java`で、公開範囲と依存を宣言する。 |  |
| **JAR** | Java ARchive | クラスファイルなどを、**1つにまとめた配布用ファイル**。 | [ビルドとテスト](./build-test.html) |
| **LTS** | Long-Term Support | **長期サポート版**のJava（8、11、17、21、25…）。 |  |
| **OpenJDK** |  | Javaの**オープンソースの実装**。Temurin、Corretto、Zuluなど、配布元が複数ある。 |  |

<h2 id="g1">言語の基本・オブジェクト指向</h2>

| 用語 | 正式名・読み | 意味 | 詳しくは |
| --- | --- | --- | --- |
| **プリミティブ型** | primitive | `int`、`double`、`boolean`など、**オブジェクトでない基本型**。 | [基本文法](./basics.html) |
| **参照型** | reference type | オブジェクトを**指す**型（`String`、配列、クラスなど）。変数は、参照（アドレス）を持つ。 |  |
| **ラッパークラス** | wrapper | プリミティブ型を、オブジェクトにしたもの（`Integer`、`Double`）。コレクションに入れるときに必要。 | [基本文法](./basics.html) |
| **オートボクシング** | autoboxing | `int`⇔`Integer`の、**自動変換**。`null`の変換で、`NullPointerException`になることがある。 |  |
| **クラス** | class | **データ（フィールド）と処理（メソッド）をまとめた設計図**。 | [クラス](./classes.html) |
| **インスタンス** | instance | クラスから、`new`で作った**実体**。オブジェクトとも言う。 |  |
| **フィールド** | field | クラスが持つ**変数**（状態）。 |  |
| **メソッド** | method | クラスが持つ**処理**（関数）。 |  |
| **コンストラクタ** | constructor | インスタンスを作るときに呼ばれる、**初期化の処理**。 |  |
| **カプセル化** | encapsulation | **内部のデータを隠し**、メソッド経由でだけ、操作させる設計。`private`を使う。 | [クラス](./classes.html) |
| **継承** | inheritance | **既存のクラスを引き継いで**、拡張する仕組み（`extends`）。Javaは、単一継承。 | [継承](./inheritance.html) |
| **多態性（ポリモーフィズム）** | polymorphism | **同じ型の変数から、実際の型に応じた処理**が、呼ばれること。 | [継承](./inheritance.html) |
| **オーバーライド** | override | **親クラスのメソッドを、子クラスで上書き**する（`@Override`）。 |  |
| **オーバーロード** | overload | **同じ名前で、引数が異なる**メソッドを、複数定義する。 | [制御構文](./control.html) |
| **抽象クラス** | abstract class | **一部が未実装**で、インスタンスを作れないクラス。 | [継承](./inheritance.html) |
| **インターフェース** | interface | **クラスが持つべきメソッドの約束**。複数実装できる。`default`メソッドも持てる。 | [継承](./inheritance.html) |
| **`static`** |  | **インスタンスではなく、クラスに属する**フィールド・メソッド。 |  |
| **`final`** |  | **変更できない**変数、**上書きできない**メソッド、**継承できない**クラス。 |  |
| **アクセス修飾子** | access modifier | `public`／`protected`／（なし）／`private`。**どこから使えるか**を決める。 | [クラス](./classes.html) |
| **内部クラス** | inner class | クラスの中に、定義したクラス。`static`な入れ子クラスと、外側のインスタンスを持つ内部クラスがある。 |  |
| **無名クラス** | anonymous class | **名前のない、その場限りの**クラス。現在は、ラムダ式で書くことが多い。 |  |
| **`this` / `super`** |  | **自分自身**／**親クラス**を指す。 |  |
| **`Object`** |  | **すべてのクラスの、親**。`toString`、`equals`、`hashCode`を持つ。 | [クラス](./classes.html) |
| **`equals` / `hashCode`** |  | **内容が等しいか**／**ハッシュ値**。**`equals`を上書きしたら、`hashCode`も必ず**上書きする。 | [クラス](./classes.html) |
| **イミュータブル** | immutable | **作成後に、変更できない**こと。`String`、`record`、`List.of`など。 | [関数型設計](./advanced/functional-design.html) |
| **カリー化** | currying | **複数の引数を取る関数を、1引数の関数の連鎖**にすること。 |  |

<h2 id="g2">型・ジェネリクス・メタ</h2>

| 用語 | 正式名・読み | 意味 | 詳しくは |
| --- | --- | --- | --- |
| **ジェネリクス** | generics | **型をパラメータにして**、型安全に再利用する仕組み（`List<String>`）。 | [ジェネリクス・ラムダ・Stream](./lambda-stream.html) |
| **型引数** | type argument | `List<String>`の`String`。 |  |
| **型消去** | type erasure | **コンパイル後に、ジェネリクスの型情報が消える**こと。 | [ジェネリクスの応用](./advanced/generics-advanced.html) |
| **ワイルドカード** | wildcard | `?`、`? extends T`、`? super T`。**型の柔軟性**を補う。 | [ジェネリクスの応用](./advanced/generics-advanced.html) |
| **PECS** | Producer Extends, Consumer Super | **読むなら`extends`、書くなら`super`**、というワイルドカードの指針。 | [ジェネリクスの応用](./advanced/generics-advanced.html) |
| **型推論** | type inference | コンパイラが、**型を推測**すること。`var`、ダイヤモンド演算子`<>`。 | [基本文法](./basics.html) |
| **アノテーション** | annotation | コードに付ける**メタデータ**（`@Override`、`@Test`）。 | [リフレクションとアノテーション](./advanced/reflection-annotation.html) |
| **リフレクション** | reflection | **実行時に、クラスの構造を調べ、操作**する仕組み。 | [リフレクションとアノテーション](./advanced/reflection-annotation.html) |
| **動的プロキシ** | dynamic proxy | **インターフェースの実装を、実行時に生成**する仕組み。AOPなどで使う。 | [リフレクションとアノテーション](./advanced/reflection-annotation.html) |
| **`record`** |  | **不変のデータクラス**を、1行で定義できる（Java 16以降）。 | [モダンJava](./modern.html) |
| **`sealed`** |  | **継承できるクラスを、限定**する（Java 17以降）。 | [モダンJava](./modern.html) |
| **パターンマッチング** | pattern matching | **型や構造で、分岐・分解**する機能（`instanceof`、`switch`）。 | [モダンJava](./modern.html) |
| **`enum`** | enumeration | **決まった値の集まり**を表す型。 | [モダンJava](./modern.html) |
| **テキストブロック** | text block | `"""`で書く、**複数行の文字列**（Java 15以降）。 | [文字列](./strings.html) |

<h2 id="g3">例外</h2>

| 用語 | 正式名・読み | 意味 | 詳しくは |
| --- | --- | --- | --- |
| **例外** | exception | **実行時のエラー**を表すオブジェクト。 | [例外処理](./exceptions.html) |
| **チェック例外** | checked exception | **`catch`か`throws`が必須**の例外（`IOException`など）。 | [例外処理](./exceptions.html) |
| **非チェック例外** | unchecked exception | **宣言不要**の例外（`RuntimeException`の子）。多くは、プログラムのバグ。 | [例外処理](./exceptions.html) |
| **`try-with-resources`** |  | **使い終わったリソースを、自動で閉じる**構文。`AutoCloseable`を実装する。 | [例外処理](./exceptions.html) |
| **`NullPointerException`（NPE）** |  | **`null`のメソッドやフィールドを使った**ときの例外。 |  |
| **スタックトレース** | stack trace | **例外が起きた時点の、呼び出しの履歴**。 |  |

<h2 id="g4">コレクション・Stream・関数型</h2>

| 用語 | 正式名・読み | 意味 | 詳しくは |
| --- | --- | --- | --- |
| **コレクション** | collection | **複数の要素を扱う**クラス群（`List`、`Set`、`Map`）。 | [配列とコレクション](./collections.html) |
| **`List` / `Set` / `Map`** |  | **順序あり・重複可**／**重複なし**／**キーと値**。 | [配列とコレクション](./collections.html) |
| **`Deque`** |  | **両端キュー**。スタックとキューの両方に使える（`ArrayDeque`）。 | [配列とコレクション](./collections.html) |
| **`Comparable` / `Comparator`** |  | **自然な順序を持つ**型／**並べ替えの基準を、外から与える**オブジェクト。 | [配列とコレクション](./collections.html) |
| **イテレータ** | iterator | **要素を、順に取り出す**ためのオブジェクト。拡張`for`の裏側。 |  |
| **ラムダ式** | lambda | **名前のない関数**を、`(x) -> x * 2`のように書く（Java 8以降）。 | [ジェネリクス・ラムダ・Stream](./lambda-stream.html) |
| **関数型インターフェース** | functional interface | **抽象メソッドが1つだけ**のインターフェース。`Function`、`Predicate`、`Supplier`など。 | [ジェネリクス・ラムダ・Stream](./lambda-stream.html) |
| **メソッド参照** | method reference | `String::length`のように、**既存のメソッドを、関数として渡す**書き方。 |  |
| **Stream** |  | **コレクションの要素を、宣言的に処理**するAPI（`filter`、`map`、`collect`）。 | [ジェネリクス・ラムダ・Stream](./lambda-stream.html) |
| **中間操作／終端操作** | intermediate / terminal | Streamの、**遅延される処理**（`filter`など）／**実行を開始する処理**（`collect`、`sum`など）。 | [Streamの応用](./advanced/streams-advanced.html) |
| **`Collector`** |  | Streamの結果を**まとめる**部品。`groupingBy`、`toList`など。 | [Streamの応用](./advanced/streams-advanced.html) |
| **`Optional`** |  | **値がないかもしれない**ことを表す、入れ物。`null`の代わりに使う。 | [関数型設計](./advanced/functional-design.html) |
| **高階関数** | higher-order function | **関数を、引数に取る・戻り値にする**関数。 |  |

<h2 id="g5">並行処理</h2>

| 用語 | 正式名・読み | 意味 | 詳しくは |
| --- | --- | --- | --- |
| **スレッド** | thread | **並行して動く、処理の流れ**。 | [並行処理](./concurrency.html) |
| **`synchronized`** |  | **同時に1つのスレッドだけ**が、そのブロックを実行できるようにする（排他制御）。 | [並行処理](./concurrency.html) |
| **`volatile`** |  | **変数の変更を、他のスレッドに確実に見せる**。原子性は保証しない。 | [java.util.concurrent](./advanced/concurrency-advanced.html) |
| **データ競合** | data race | **複数のスレッドが、同じ変数を同時に更新**して、結果が不正になること。 | [並行処理](./concurrency.html) |
| **デッドロック** | deadlock | **互いに、相手のロックを待ち続けて、止まる**こと。 | [java.util.concurrent](./advanced/concurrency-advanced.html) |
| **`ExecutorService`** |  | **スレッドプール**に、タスクを渡して実行する仕組み。 | [並行処理](./concurrency.html) |
| **`Future` / `CompletableFuture`** |  | **非同期処理の結果**を表す。`CompletableFuture`は、連鎖や合成ができる。 | [java.util.concurrent](./advanced/concurrency-advanced.html) |
| **`Atomic*`** |  | **ロックなしで、安全に更新**できる変数（`AtomicInteger`）。 | [並行処理](./concurrency.html) |
| **`ConcurrentHashMap`** |  | **スレッドセーフな`Map`**。 | [java.util.concurrent](./advanced/concurrency-advanced.html) |
| **仮想スレッド** | virtual thread | **軽量なスレッド**（Java 21）。数万個作れる。待ち時間の多い処理に向く。 | [並行処理](./concurrency.html) |
| **CAS** | Compare-And-Swap | **期待値と一致するときだけ、書き換える**、アトミックな操作。ロックフリーの基礎。 |  |
| **happens-before** |  | **ある操作の結果が、別の操作から見えること**を保証する、メモリモデルの関係。 | [java.util.concurrent](./advanced/concurrency-advanced.html) |

<h2 id="g6">ビルド・テスト・周辺</h2>

| 用語 | 正式名・読み | 意味 | 詳しくは |
| --- | --- | --- | --- |
| **Maven / Gradle** |  | **ビルドツール**。依存ライブラリの取得、コンパイル、テスト、パッケージ化。 | [ビルドとテスト](./build-test.html) |
| **`pom.xml`** |  | **Mavenの設定ファイル**。 |  |
| **依存関係（dependency）** |  | **使うライブラリ**。推移的に、そのライブラリが使うものも入る。 | [ライブラリの選び方](./libs/overview.html) |
| **JUnit** |  | **テストフレームワーク**の定番。 | [テスト](./libs/testing.html) |
| **モック** | mock | **テスト用の、偽の依存オブジェクト**（Mockito）。 | [テスト](./libs/testing.html) |
| **DI** | Dependency Injection | **依存するオブジェクトを、外から渡す**設計。Springなどが自動化する。 | [設計パターン](./advanced/design-patterns.html) |
| **AOP** | Aspect-Oriented Programming | **ログ・トランザクションなど、横断的な処理**を、分離して適用する仕組み。 |  |
| **POJO** | Plain Old Java Object | **特別なフレームワークに、依存しない**、普通のJavaオブジェクト。 |  |
| **DTO** | Data Transfer Object | **データの受け渡し**専用の、オブジェクト（`record`が向く）。 |  |
| **JavaBeans** |  | `getXxx`／`setXxx`と、引数なしコンストラクタを持つ、**命名規約**のクラス。 |  |
| **ORM / JPA** | Object-Relational Mapping / Jakarta Persistence | **オブジェクトとDBのテーブルを対応付ける**仕組み／その標準仕様（Hibernateが実装）。 | [データベース](./libs/database.html) |
| **JDBC** | Java Database Connectivity | **JavaからDBを使うための、標準API**。 | [データベース](./libs/database.html) |
| **JNI / FFM** | Java Native Interface / Foreign Function & Memory API | **C言語などのネイティブコードを、呼び出す**仕組み（FFMは、新しい方式）。 |  |
| **GraalVM** |  | **高速化・ネイティブイメージ化**に対応する、JVMの実装。 |  |
| **Spring / Spring Boot** |  | **最も使われる**、Javaのアプリケーションフレームワーク。 | [ライブラリの選び方](./libs/overview.html) |

## 補足：よく混同される用語

| 比べる用語 | 違い |
| --- | --- |
| **JDK / JRE / JVM** | **JDK**＝開発用の一式、**JRE**＝実行環境、**JVM**＝バイトコードを動かす仮想マシン |
| **オーバーライド / オーバーロード** | **上書き**（親子で、同じ署名）／**同名で、引数が違う**（同じクラス内） |
| **抽象クラス / インターフェース** | **共通の実装と状態を持たせる**／**できることの約束**。複数実装できるのは、インターフェース |
| **チェック例外 / 非チェック例外** | **`catch`か`throws`が必須**／**宣言不要**（バグを表す） |
| **`==` / `equals`** | **参照が同じか**／**内容が等しいか** |
| **`List` / `Set` / `Map`** | 順序あり・重複可／重複なし／キーと値 |
| **`Comparable` / `Comparator`** | **型自身が持つ**自然な順序／**外から与える**比較の基準 |
| **中間操作 / 終端操作** | **遅延される**（`filter`）／**実行を開始する**（`collect`） |
| **`synchronized` / `volatile`** | **排他制御**（原子性あり）／**可視性のみ**（原子性なし） |
| **`Thread` / `ExecutorService`** | **スレッドを直接扱う**／**プールを使って、タスクを渡す**（推奨） |
| **`final` / `immutable`** | **変数の再代入ができない**／**オブジェクトの中身が、変わらない** |
| **Maven / Gradle** | **XMLで宣言する、規約重視**／**スクリプトで書く、柔軟で高速** |


関連：[Java：基礎](./group-basic.html)、[Java：中上級テクニック](./advanced/)、[Java：ライブラリ紹介](./libs/)

---

© 2026 shunchama. Built with GitHub Pages.
