---
layout: default
title: ライブラリの選び方と全体像
parent: Java：ライブラリ紹介
grand_parent: Java
nav_order: 1
date: 2026-11-28
---

{% raw %}
# ライブラリの選び方と全体像

Javaの強みは、**豊富なライブラリとフレームワーク**です。**目的別に、定番の選択肢**を整理します。**このシリーズで、動作確認したものは、個別のページで詳しく紹介**しています。

## 目的別の定番

| 目的 | 定番 | このサイトの解説 |
| --- | --- | --- |
| **汎用ユーティリティ**（コレクション、文字列、前提条件） | Guava、Apache Commons | [Guava](./guava.html)、[Commons](./commons.html) |
| **JSON** | Jackson、Gson | [Jackson](./jackson.html) |
| **ボイラープレートの削減** | Lombok（または、`record`） | [Lombok](./lombok.html) |
| **ロギング** | SLF4J + Logback、Log4j 2 | [ロギング](./logging.html) |
| **テスト** | JUnit 5、AssertJ、Mockito | [テスト](./testing.html) |
| **データベース（JDBC）、接続プール** | HikariCP、H2（テスト用） | [データベース](./database.html) |
| **キャッシュ** | Caffeine、Redis | [Caffeine](./caffeine.html) |
| **CLIツール** | picocli | [picocli](./picocli.html) |
| **耐障害性** | Resilience4j | [Resilience4j](./resilience4j.html) |

## 紹介のみ：その他の定番ライブラリ・フレームワーク

以下は、**このサイトでは動作確認していない**ものです（一般的な知識に基づく紹介）。

### アプリケーションフレームワーク

| 名前 | 内容 |
| --- | --- |
| **Spring Boot** | **Javaで最も使われる**、アプリケーションフレームワーク。DI、Web、データアクセス、セキュリティ、設定など、**一式が揃う** |
| **Quarkus** | クラウドネイティブ向け。**起動が速く、メモリが小さい**。GraalVMのネイティブイメージに強い |
| **Micronaut** | 同様に、**コンパイル時にDIを解決**して、起動が速い |
| **Jakarta EE**（旧Java EE） | **標準仕様**（JAX-RS、JPA、CDIなど）。WildFly、Payaraなどで動く |
| **Javalin**、**Spark**、**Helidon** | **軽量**なWebフレームワーク |
| **Vert.x** | **ノンブロッキング、イベント駆動**のツールキット |

### データアクセス

| 名前 | 内容 |
| --- | --- |
| **Hibernate / JPA** | ORMの標準 |
| **jOOQ** | **型安全なSQL**をJavaで書く（DBのスキーマから、コードを生成） |
| **MyBatis** | SQLを、XMLやアノテーションで書き、結果をオブジェクトに対応付ける |
| **JDBI** | **軽量**なSQLヘルパー（JDBCの薄いラッパー） |
| **Flyway** / **Liquibase** | **DBスキーマの、バージョン管理** |
| **Lettuce** / **Jedis** | **Redis**のクライアント |

### ネットワーク・通信

| 名前 | 内容 |
| --- | --- |
| **Netty** | **高性能な、非同期ネットワーク**フレームワーク（多くのライブラリの土台） |
| **OkHttp** | **HTTPクライアント**（Android、Retrofitの土台） |
| **Retrofit** | インターフェースから、**HTTP APIのクライアント**を生成 |
| **gRPC-Java** | **gRPC**（Protocol Buffersによる、高速なRPC） |
| **Apache Kafka Client** | **イベントストリーミング** |

### 品質・運用

| 名前 | 内容 |
| --- | --- |
| **Testcontainers** | **テスト中に、Dockerで本物のDB・キューを起動** |
| **WireMock** | **HTTP APIのモック** |
| **Micrometer** | **メトリクスの抽象化**（Prometheusなどへ出力） |
| **OpenTelemetry** | **トレーシング、メトリクス、ログ**の、標準的な計装 |
| **JMH** | **マイクロベンチマーク**（[JVMと性能](../advanced/jvm-performance.html)を参照） |
| **SpotBugs**、**Error Prone**、**Checkstyle**、**SonarQube** | **静的解析**、コード品質 |
| **JaCoCo** | カバレッジ |

### 関数型・データ

| 名前 | 内容 |
| --- | --- |
| **Vavr** | **関数型のデータ構造**（`Option`、`Try`、`Either`、イミュータブルなコレクション） |
| **Eclipse Collections** / **fastutil** | **高性能なコレクション**（プリミティブ型専用など） |
| **MapStruct** | **オブジェクトの変換コードを、コンパイル時に生成** |
| **Immutables** / **AutoValue** | **不変オブジェクトの生成**（現在は、`record`で足りる場合が多い） |

## ライブラリの選び方（チェックリスト）

| 観点 | 確認すること |
| --- | --- |
| **メンテナンス状況** | **最終リリース日**、**コミットの頻度**、**課題への対応**。放置されていないか |
| **利用実績** | **GitHubのスター数**だけでなく、**どこで使われているか**（有名なプロジェクトの依存に入っているか） |
| **ライセンス** | **Apache 2.0、MIT、BSD**は、使いやすい。**GPL、AGPL**は、制約が大きい（法務に確認） |
| **セキュリティ** | **既知の脆弱性**（CVE）。**依存の更新が、早いか** |
| **依存関係** | **推移的に、何が入るか**。**重い依存**、**バージョンの衝突**に、注意 |
| **互換性** | **Javaのバージョン**、**他のライブラリとの組み合わせ**（Jackson 2と3、`javax`と`jakarta`など） |
| **ドキュメント** | **公式のガイド**、**例**が揃っているか |
| **標準で代替できないか** | **Java標準のAPIで足りるなら、依存を増やさない** |
| **撤退のしやすさ** | **使い方が、コードに散らばりすぎない**ように、薄いラッパーを挟む |

## 依存関係の管理

| 課題 | 対策 |
| --- | --- |
| **バージョンの衝突** | **BOM**（Bill of Materials）、`dependencyManagement`、`mvn dependency:tree`で確認 |
| **脆弱性** | **OWASP Dependency-Check**、**Dependabot**、**Renovate**、**`mvn versions:display-dependency-updates`** |
| **推移的な依存の、不要なものを除外** | `<exclusions>` |
| **ビルドの再現性** | バージョンを、固定する。**Gradleの`dependency locking`** |
| **サプライチェーン攻撃** | **信頼できるリポジトリ**を使う。**署名の検証**、**SBOM**（ソフトウェア部品表）の生成 |

```bash
mvn dependency:tree                              # 依存関係の木を表示（Maven）
./gradlew dependencies --configuration runtimeClasspath   # Gradle
```

## バージョンについて

このシリーズのコード例は、次のバージョンで、実際に動作確認しています。**最新のバージョンでは、APIが変わっている場合があります**。公式のドキュメントで確認してください。

| ライブラリ | 確認したバージョン |
| --- | --- |
| Guava | 33.8.0-jre |
| Apache Commons Lang3 / IO / CSV / Collections4 / Codec | 3.22.0 / 2.22.0 / 1.14.1 / 4.6.0 / 1.23.0 |
| Jackson | 2.23.0 |
| Lombok | 1.18.48 |
| SLF4J / Logback | 2.0.17 / 1.5.18 |
| JUnit 5 / AssertJ / Mockito | 5.12.2 / 3.27.3 / 5.17.0 |
| H2 / HikariCP | 2.5.252 / 6.3.0 |
| Caffeine | 3.3.1 |
| picocli | 4.7.7 |
| Resilience4j | 2.4.0 |
| JDK | 21 |
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
