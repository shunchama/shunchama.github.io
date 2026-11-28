---
layout: default
title: C言語：中上級テクニック
parent: C言語
nav_order: 2
has_children: true
date: 2026-11-28
---

{% raw %}
# C言語：中上級テクニック

基礎（[C言語：基礎](../group-basic.html)）を終えた人向けに、**実務や、他人のコードを読むときに必要な、設計と技法**をまとめます。すべてのコード例は、実際にコンパイル・実行して確認しています（性能の測定値は、一例です）。

1. [ポインタの応用技法](./pointer-techniques.html)：コールバックとコンテキスト、擬似オブジェクト指向、不透明ポインタ、`container_of`、`restrict`、厳密なエイリアシング
2. [メモリ管理のテクニック](./memory-techniques.html)：アリーナ、メモリプール、アライメント、参照カウント、所有権の設計
3. [ジェネリックなデータ構造](./generic-containers.html)：`void *`、マクロ、`_Generic`、ハッシュテーブルの実装
4. [マクロと言語機能の活用](./macros.html)：X-マクロ、可変長引数マクロ、`static_assert`、複合リテラル
5. [ビット操作とデータ表現](./bit-tricks.html)：ビットフラグ、組み込み関数、エンディアン、固定小数点数
6. [エラー処理の設計](./error-handling.html)：`goto cleanup`、`errno`、`setjmp`／`longjmp`
7. [マルチスレッド（pthreadとatomic）](./concurrency-pthread.html)：ミューテックス、アトミック、条件変数、ThreadSanitizer
8. [性能の考え方と最適化](./performance.html)：キャッシュ局所性、分岐予測、プロファイラ、コンパイラオプション
9. [POSIXのシステムプログラミング](./posix-io.html)：`fork`、パイプ、シグナル、`mmap`、`poll`、ソケット
10. [ビルドと開発ツール](./tooling.html)：CMake、静的解析、sanitizer、ファジング、gdb
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
