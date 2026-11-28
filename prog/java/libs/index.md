---
layout: default
title: Java：ライブラリ紹介
parent: Java
nav_order: 3
has_children: true
date: 2026-11-28
---

{% raw %}
# Java：ライブラリ紹介

**実務で使われる、定番のライブラリ**を、**実際に動かして**紹介します。導入方法（Maven/Gradle）、基本的な使い方、使いどころ、**落とし穴**までをまとめています。

1. [ライブラリの選び方と全体像](./overview.html)：目的別の定番、選定のチェックリスト、依存関係の管理
2. [Guava](./guava.html)：`Multimap`、`BiMap`、`Table`、`Range`、`Joiner`／`Splitter`、キャッシュ
3. [Apache Commons](./commons.html)：Lang3、IO、CSV、Codec、Collections4
4. [Jackson](./jackson.html)：JSON、アノテーション、`java.time`、ツリーモデル、多態性、ストリーミング
5. [Lombok](./lombok.html)：`@Data`、`@Value`、`@Builder`、`record`との使い分け
6. [ロギング（SLF4JとLogback）](./logging.html)：ログレベル、MDC、設定、構造化ログ
7. [テスト（JUnit 5・AssertJ・Mockito）](./testing.html)：パラメータ化テスト、アサーション、モック
8. [データベース（JDBC・H2・HikariCP）](./database.html)：`PreparedStatement`、トランザクション、接続プール
9. [Caffeine](./caffeine.html)：キャッシュ、有効期限、非同期、設計の指針
10. [picocli](./picocli.html)：CLIツール、サブコマンド、ヘルプの自動生成
11. [Resilience4j](./resilience4j.html)：リトライ、サーキットブレーカー、フォールバック

関連：[Java：中上級テクニック](../advanced/)
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
