---
layout: default
title: Java：中上級テクニック
parent: Java
nav_order: 2
has_children: true
date: 2026-11-28
---

{% raw %}
# Java：中上級テクニック

基礎（[Java：基礎](../group-basic.html)）を終えた人向けに、**実務で差がつく、設計と技法**をまとめます。すべてのコード例は、**JDK 21**で、実際に実行して確認しています。

1. [Stream・Collectorの上級テクニック](./streams-advanced.html)：`groupingBy`の下流、`teeing`、`mapMulti`、独自のCollector、並列Streamの注意
2. [java.util.concurrentの実践](./concurrency-advanced.html)：`BlockingQueue`、`Semaphore`、ロック、`CompletableFuture`の合成、Fork/Join、メモリモデル
3. [関数型スタイルと設計のテクニック](./functional-design.html)：イミュータブル、メモ化、Result型、`Optional`の使い方、Builder
4. [ジェネリクスの応用](./generics-advanced.html)：PECS、型消去、再帰的な境界、型トークン
5. [リフレクションとアノテーション](./reflection-annotation.html)：カスタムアノテーション、動的プロキシ、`MethodHandle`、`ServiceLoader`
6. [NIOとネットワークプログラミング](./nio-network.html)：`ByteBuffer`、`FileChannel`、HTTPサーバーとクライアント、仮想スレッドのソケットサーバー
7. [JVMと性能・診断](./jvm-performance.html)：GCの選び方、JFR、メモリリークの調査、JMH
8. [設計パターンの実践](./design-patterns.html)：Strategy、Observer、Visitor（sealed）、Decorator、DI、SOLID
9. [文字列・数値・日時の落とし穴](./pitfalls.html)：ロケール、Unicode正規化、`BigDecimal`、夏時間、コレクションの罠

関連：[Java：ライブラリ紹介](../libs/)、[C言語：中上級テクニック](../../c/advanced/)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
