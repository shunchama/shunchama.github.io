---
layout: default
title: 4. 落とし穴と、提出前のチェック
parent: Java：競技プログラミング
grand_parent: Java
nav_order: 4
date: 2026-12-23
---

{% raw %}
# 4. 落とし穴と提出前のチェック

## 1. 整数のオーバーフロー

`int`同士の掛け算は、`int`で計算されます。結果を`long`に入れても、**計算が終わったあとで変換される**ため、手遅れです。

```java
int a = 100000, b = 100000;
long wrong = a * b;        // int同士で計算してあふれる
long right = (long) a * b; // 先にlongにする
```

## 2. 再帰が深いとき：StackOverflowError

深さ100万の再帰をそのまま実行するとこの環境では**`StackOverflowError`**になりました。スレッドを作り、**スタックサイズを指定**すると通ります。

```java
public class Rec {
    static int depth(int n) { return n == 0 ? 0 : 1 + depth(n - 1); }
    public static void main(String[] args) throws Exception {
        try { System.out.println(depth(1_000_000)); }
        catch (StackOverflowError e) { System.out.println("StackOverflowError"); }
        Thread t = new Thread(null, () -> System.out.println(depth(1_000_000)), "big", 512L * 1024 * 1024);
        t.start(); t.join();
    }
}
```

実行結果：

```
StackOverflowError
1000000
```

`new Thread(null, 処理, 名前, スタックサイズ)`の第4引数で、スタックを大きくします。ここでは512MBを指定しましたが、**大会によっては、メモリ制限に注意**が必要です。再帰をやめて、`ArrayDeque`で書き直す方法もあります。

## 3. HashMapの遅さ

`HashMap<Integer, ...>`は、ボクシング（`int`と`Integer`の変換）のため、**配列より何倍も遅い**ことがあります。キーが小さい整数なら、**配列で代用**します。

## 4. 比較は`equals`で

`Integer`同士を`==`で比べると、**-128〜127の範囲を超えると結果が不安定**です。`equals`か、`int`に変換して比べます。

## 5. 出力の`flush`忘れ

`PrintWriter`を使うとき、**最後の`flush()`か`close()`を忘れると何も出力されません。**

## 6. 小数の誤差

`double`は、**誤差を含みます**。等しいかの判定は、`Math.abs(a - b) < 1e-9`のように許容範囲で行います。可能なら、整数のまま計算します。

## 提出前のチェックリスト

| 確認 | 内容 |
| --- | --- |
| 入力の最大値 | `int`で足りるか。あふれるなら`long` |
| 計算量 | Nの大きさから、間に合うか |
| 入出力 | `BufferedReader`と`PrintWriter`か。`flush`したか |
| 境界値 | N=1、N=0、最大値、すべて同じ値 |
| 配列の添字 | 0始まりか、1始まりか。サイズは足りるか |
| クラス名 | 大会によって`Main`にする必要がある |
| 再帰 | 深くならないか。必要ならスレッドでスタック拡張 |

> クラス名の指定、使えるJavaのバージョン、メモリ制限は**大会ごとに違い、ここでは確認していません**。提出する前に、各サイトの規約を確認してください。

## 練習の進め方

1. 入出力の型を手元で動かして覚える。
2. 簡単な問題で、`TreeMap`・`PriorityQueue`の使い方に慣れる。
3. 二分探索、BFS、DPの順に定番問題を解く。
4. 解けなかった問題は**解説を読んだあとで、何も見ずに書き直す**。

[← 前へ](./03-algorithms.html)　[講座トップ →](./)

---

© 2026 shunchama. Built with GitHub Pages.
{% endraw %}
