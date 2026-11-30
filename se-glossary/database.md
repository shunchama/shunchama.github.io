---
layout: default
title: データベース
parent: SE用語集
nav_order: 4
date: 2026-11-30
---

# データベース

> 一般的な技術解説の整理で**一次資料（RFC・各製品の公式ドキュメント）での照合はしていません**。仕様や既定値は**製品・バージョンで異なる**ことがあります。実務では、使用する製品の公式ドキュメントで確認してください。

RDB・SQL・トランザクション・インデックス・レプリケーションなど、DB設計と運用の用語。（24項目）

| 用語 | 一言で | 詳しい解説 |
| --- | --- | --- |
| **RDB / NoSQL**<br><small>Relational Database / Not only SQL</small> | 表形式のDBとそれ以外のDB | **RDB**（MySQL、PostgreSQL、Oracleなど）は表と関係（JOIN）、SQL、トランザクションに強い。**NoSQL**は、KVS（Redis）、ドキュメント（MongoDB）、カラム指向（Cassandra）、グラフ（Neo4j）など。スケールや柔軟なスキーマに強い一方、トランザクションや結合には制約があることが多い。 |
| **SQLの分類**<br><small>DDL / DML / DCL / TCL</small> | SQL文の種類 | **DDL**（CREATE、ALTER、DROP：構造の定義）、**DML**（SELECT、INSERT、UPDATE、DELETE：データ操作）、**DCL**（GRANT、REVOKE：権限）、**TCL**（COMMIT、ROLLBACK：トランザクション制御）。 |
| **主キー / 外部キー**<br><small>primary key / foreign key</small> | 行の識別と表どうしの関連 | **主キー**は行を一意に識別する（NULL不可、重複不可）。**外部キー**は他の表の主キーを参照し、**参照整合性**（存在しない親を指さない）を保つ。 |
| **正規化**<br><small>normalization</small> | データの重複をなくす表設計 | **第1正規形**（繰り返し項目の排除）→**第2正規形**（部分関数従属の排除）→**第3正規形**（推移的関数従属の排除）。更新時の不整合を防ぐ。性能のためにあえて崩す（**非正規化**）こともある。 |
| **インデックス**<br><small>index</small> | 検索を速くする索引 | 多くは**B-tree**。検索・結合・並べ替えに効く一方、**更新時のコストと容量**が増える。複合インデックスは、**先頭の列から順に**使われる（左端一致）。関数をかけた列や前方が不定の`LIKE '%abc'`では効かない。 |
| **実行計画**<br><small>execution plan / EXPLAIN</small> | SQLの実行手順 | DBがどのインデックスを使い、どの順序で結合するかを表示する（`EXPLAIN`）。**フルスキャン**（全件走査）になっていないか、見積もり行数が大きく外れていないかを確認する。遅いSQLの調査の出発点。 |
| **JOIN**<br><small>INNER / LEFT / RIGHT / FULL JOIN</small> | 表を結合する | **INNER JOIN**は、両方に存在する行。**LEFT JOIN**は、左の表をすべて残し、右がなければNULL。結合条件を書き忘れると**直積（CROSS JOIN）**になり、行数が爆発する。 |
| **トランザクション / ACID**<br><small>transaction / ACID</small> | 一連の処理をまとめて扱う | **原子性（Atomicity）**：全部成功か全部取り消し。**一貫性（Consistency）**：制約を守る。**独立性（Isolation）**：同時実行が互いに影響しない。**永続性（Durability）**：コミット後は失われない。 |
| **分離レベル**<br><small>isolation level</small> | 同時実行の独立性の度合い | **READ UNCOMMITTED**（ダーティリード可）→**READ COMMITTED**→**REPEATABLE READ**→**SERIALIZABLE**（最も厳密、遅い）。ノンリピータブルリード、ファントムリードなどの**異常**をどこまで許すかの違い。既定値はDBによって異なる。 |
| **ロック / デッドロック**<br><small>lock / deadlock</small> | 更新の競合を制御する | **共有ロック**（読み）と**排他ロック**（書き）。複数トランザクションが互いのロックを待ち合うと**デッドロック**になり、DBがどちらかを強制ロールバックする。**更新順序を統一**し、トランザクションを短くして防ぐ。 |
| **悲観ロック / 楽観ロック**<br><small>pessimistic / optimistic lock</small> | 競合への備え方 | **悲観ロック**は、先にロックしてから更新する（`SELECT ... FOR UPDATE`）。**楽観ロック**は、バージョン番号などで、更新時に競合を検出して失敗させる。競合が少なければ楽観ロックが有利。 |
| **MVCC**<br><small>Multi-Version Concurrency Control</small> | 複数世代のデータで読み書きを両立 | 読み取りは古い版、書き込みは新しい版を使い、**読みが書きをブロックしない**。PostgreSQL、MySQL（InnoDB）などが採用している。古い版の掃除（VACUUMなど）が運用上の課題になる。 |
| **N+1問題**<br><small>N+1 problem</small> | 1回のはずが、N+1回のSQLを発行してしまう | 一覧を取得（1回）し、各行の関連データを個別に取得（N回）するコード。**ORMで起きやすい**。JOINや`IN`でのまとめ取得（Eager Loading）で解消する。 |
| **コネクションプール**<br><small>connection pool</small> | DB接続を使い回す | 接続の確立は重い。あらかじめ接続を持っておき、貸し借りする。**プールサイズ**が小さいと待ちが発生し、大きすぎるとDBの接続上限を超える。 |
| **レプリケーション**<br><small>replication</small> | データを別のDBへ複製する | **プライマリ（マスター）**が書き込み、**レプリカ（スレーブ）**が読み取りを担う。読み取りの分散と障害時の切り替え（フェイルオーバー）に使う。**レプリケーション遅延**により、書いた直後に読むと古い値が返ることがある。 |
| **シャーディング / パーティション**<br><small>sharding / partitioning</small> | データを分割して持つ | **パーティション**は、1つのDB内で表を分割する（日付ごとなど）。**シャーディング**は、複数のDBサーバーにデータを分散する。分散により、**JOINやトランザクションが難しくなる**。 |
| **バックアップとPITR**<br><small>backup / Point In Time Recovery</small> | データの保全と復元 | **フルバックアップ**、**差分／増分**。**PITR**は、バックアップ＋ログ（WAL、バイナリログ）で任意の時点に戻す。**「リストアできること」を定期的に検証**しないと、バックアップは意味がない。 |
| **CAP定理 / 結果整合性**<br><small>CAP theorem / eventual consistency</small> | 分散DBのトレードオフ | 分散システムでは、**一貫性（C）、可用性（A）、分断耐性（P）**のうち、ネットワーク分断時にCとAを両立できない。**結果整合性**は、「しばらくすると全ノードが同じ値になる」という緩い保証。 |
| **ORM**<br><small>Object-Relational Mapping</small> | オブジェクトとテーブルの対応付け | Hibernate、JPA、SQLAlchemy、ActiveRecordなど。SQLを書かずに操作できるが、**発行されるSQLを確認**しないと、N+1や非効率なクエリになる。 |
| **スロークエリ**<br><small>slow query</small> | 実行に時間のかかるSQL | **スロークエリログ**で一定時間以上かかったSQLを記録する。インデックス不足、全件走査、結合の順序、取得件数の過多などが原因。 |
| **NULL**<br><small>NULL</small> | 値がないことを表す | **`= NULL`では比較できず、`IS NULL`を使う**。NULLを含む計算結果はNULLになり、`NOT IN`にNULLが含まれると意図しない結果になる。**3値論理**（真・偽・不明）に注意。 |
| **マイグレーション**<br><small>migration</small> | DBのスキーマ変更を管理する | 変更をスクリプト（バージョン付き）で管理し、環境間で同期する（Flyway、Liquibaseなど）。**大きいテーブルのALTER**は、ロックでサービスが止まる恐れがあり、手順を工夫する。 |
| **Redis（KVS）**<br><small>Redis / key-value store</small> | 高速なメモリ上のKVS | キャッシュ、セッション、ランキング、キュー、分散ロックなど。データはメモリ上にあり高速だが、**永続化の設定**と**メモリ上限と追い出し（eviction）**の設計が必要。 |
| **データウェアハウス / ETL**<br><small>DWH / ETL</small> | 分析用のデータ基盤と加工処理 | **DWH**は、業務データを集めて分析する（BigQuery、Redshift、Snowflake）。**ETL**は抽出→変換→格納、**ELT**は先に格納してから変換する。 |

[← SE用語集に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
