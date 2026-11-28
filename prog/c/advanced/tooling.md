---
layout: default
title: ビルドと開発ツール
parent: C言語：中上級テクニック
grand_parent: C言語
nav_order: 10
date: 2026-11-28
---

{% raw %}
# ビルドと開発ツール

## 1. ビルドの自動化

| ツール | 特徴 |
| --- | --- |
| **make** | 古典的。`Makefile`に、依存関係とコマンドを書く（[プリプロセッサ](../preprocessor.html)に基本の例） |
| **CMake** | **クロスプラットフォーム**のビルド定義。`make`、Ninja、Visual Studioなどのファイルを生成する。**C/C++の事実上の標準** |
| **Meson** / **Ninja** | 高速で、記述が簡潔 |

### CMakeの例

**CMakeLists.txt**

```cmake
cmake_minimum_required(VERSION 3.16)
project(myapp C)

set(CMAKE_C_STANDARD 11)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)      # clang-tidy などが使う compile_commands.json を出力

add_library(mathutil STATIC src/mathutil.c)
target_include_directories(mathutil PUBLIC include)
target_compile_options(mathutil PRIVATE -Wall -Wextra -Wpedantic)

add_executable(app src/main.c)
target_link_libraries(app PRIVATE mathutil m)

# テスト
enable_testing()
add_executable(test_mathutil tests/test_mathutil.c)
target_link_libraries(test_mathutil PRIVATE mathutil)
add_test(NAME mathutil COMMAND test_mathutil)
```

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug     # 設定（build/ に生成する：ソースを汚さない）
cmake --build build                               # ビルド
ctest --test-dir build --output-on-failure        # テストの実行
```

**ビルドの種類**：`Debug`（`-g`、最適化なし）、`Release`（`-O3 -DNDEBUG`）、`RelWithDebInfo`（`-O2 -g`）。

## 2. 静的解析

**実行せずに、ソースを解析**して、バグを見つけます。

| ツール | 内容 |
| --- | --- |
| **コンパイラの警告** | `-Wall -Wextra -Wpedantic -Wshadow -Wconversion -Wformat=2`。**まず、これ** |
| `gcc -fanalyzer` | GCCの静的解析（二重解放、メモリリク、NULL参照などを検出） |
| **clang-tidy** | 多数のチェック。`compile_commands.json`を使う |
| **cppcheck** | 軽量で、設定が簡単 |
| **scan-build** | Clangの静的アナライザ |

```bash
gcc -std=c11 -Wall -Wextra -Wpedantic -Wshadow -Wconversion -fanalyzer -c app.c
clang-tidy src/*.c -- -std=c11 -Iinclude
cppcheck --enable=all --inconclusive src/
```

## 3. 動的解析

**実行しながら**、問題を検出します。

| ツール | 検出するもの | 使い方 |
| --- | --- | --- |
| **AddressSanitizer（ASan）** | 範囲外アクセス、use-after-free、メモリリーク | `-fsanitize=address` |
| **UndefinedBehaviorSanitizer（UBSan）** | 符号付き整数の溢れ、不正なシフト、NULL参照など | `-fsanitize=undefined` |
| **ThreadSanitizer（TSan）** | データ競合 | `-fsanitize=thread`（ASanと併用不可） |
| **MemorySanitizer（MSan）** | 未初期化メモリの使用（Clangのみ） | `-fsanitize=memory` |
| **Valgrind** | メモリエラー、リーク（再コンパイル不要） | `valgrind --leak-check=full ./app` |

**CIでは、ASan + UBSanを有効にしたビルドで、テストを実行する**のが、効果的です。

```bash
gcc -std=c11 -g -O1 -fno-omit-frame-pointer -fsanitize=address,undefined -o app_asan app.c
ASAN_OPTIONS=detect_leaks=1 ./app_asan
```

## 4. ファジング

**ランダムな（または、工夫して生成した）入力を、大量に与えて、クラッシュを探す**手法です。パーサや、バイナリ形式の読み込み処理で、**脆弱性を見つける**のに、非常に有効です。

- **libFuzzer**（Clang）：関数を直接、呼び出して試す。
- **AFL++**：実行ファイルに対して、カバレッジを見ながら、入力を進化させる。

```c
// libFuzzer のエントリポイント
#include <stdint.h>
#include <stddef.h>

int parse(const uint8_t *data, size_t size);       // 調べたい関数

int LLVMFuzzerTestOneInput(const uint8_t *data, size_t size)
{
    parse(data, size);
    return 0;
}
// clang -g -fsanitize=fuzzer,address fuzz.c parse.c -o fuzz && ./fuzz
```

## 5. デバッガ（gdb、lldb）の応用

| コマンド | 内容 |
| --- | --- |
| `break file.c:42 if i == 100` | **条件付き**ブレークポイント |
| `watch var` / `watch *ptr` | **値が変わった時に停止**（ウォッチポイント） |
| `display var` | 停止するたびに、値を表示 |
| `x/16xb ptr` | メモリの内容を、16バイト、16進数で表示 |
| `p arr[0]@10` | 配列の、先頭10要素を表示 |
| `info locals` / `info args` | ローカル変数／引数の一覧 |
| `frame 2` / `up` / `down` | スタックフレームの移動 |
| `finish` | 現在の関数を、抜けるまで実行 |
| `core dump` | クラッシュ時のメモリを保存して、**後から解析**：`ulimit -c unlimited`、`gdb ./app core` |
| `rr` | **実行を記録して、逆方向に実行**（reverse-continue）できる（Linux） |

## 6. 開発の質を保つ道具

| 道具 | 用途 |
| --- | --- |
| **clang-format** | コードの整形を自動化（`.clang-format`で規約を決める） |
| **単体テスト** | **Unity**、**CMocka**、**Check**など。Cの小さなテストフレームワーク |
| **カバレッジ** | `gcc --coverage`と`gcov`／`lcov`。**テストが、どこを通ったか** |
| **ccache** | コンパイル結果をキャッシュして、再ビルドを高速化 |
| **pre-commitフック** | コミット前に、整形や静的解析を実行 |
| **CI（GitHub Actionsなど）** | プッシュのたびに、ビルド・テスト・sanitizerを実行 |

## 7. 依存ライブラリの管理

C言語には、標準のパッケージマネージャがありません。

| 方法 | 内容 |
| --- | --- |
| **システムのパッケージ**（`apt`、`brew`） | 手軽。バージョンが、環境で異なる |
| **`pkg-config`** | インストール済みのライブラリの、コンパイルオプションを取得：`pkg-config --cflags --libs libcurl` |
| **vcpkg**、**Conan** | クロスプラットフォームのパッケージマネージャ |
| **サブモジュール／ソースの同梱** | 小さなライブラリ（1ファイルのヘッダなど）に、現実的 |

## 8. 学習の次のステップ

- **OS、ネットワーク、データベース**の実装を読む（SQLite、Redis、Linuxカーネルなど。**読みやすい**Cのコードの宝庫）。
- 書籍：*The C Programming Language*（K&R）、*Expert C Programming*、*21st Century C*。
- **CERT C Coding Standard**（安全なコーディングの規約）。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
