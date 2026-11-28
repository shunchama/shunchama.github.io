---
layout: default
title: はじめに（環境とHello World）
parent: C言語：基礎
grand_parent: C言語
nav_order: 1
date: 2026-11-28
---

{% raw %}
# C言語のはじめに

C言語は、1970年代に作られた、**ハードウェアに近い低水準の操作ができる**プログラミング言語です。OS、組み込み機器、ゲームエンジン、他の言語の処理系など、速度とメモリの制御が必要な場面で、今も広く使われています。

- **メリット**：実行が速い。メモリの使い方を細かく制御できる。仕組みを理解しやすい。
- **注意点**：メモリの管理を自分で行う。範囲外アクセスなどのバグが、すぐにエラーにならない（未定義動作）。

## 環境

| OS | コンパイラの入手方法 |
| --- | --- |
| Linux | `gcc` または `clang`をパッケージマネージャで導入（例：`sudo apt install build-essential`） |
| macOS | `xcode-select --install`（clang） |
| Windows | WSL（Ubuntu）の利用が最も簡単。または MinGW-w64 / MSYS2 |

## Hello World

```c
#include <stdio.h>

int main(void)
{
    printf("Hello, World!\n");
    return 0;
}
```

**実行結果**

```
Hello, World!
```

- `#include <stdio.h>`：標準入出力（`printf`など）を使うための宣言を取り込む。
- `int main(void)`：プログラムの開始点。戻り値の`0`は**正常終了**を表す。
- `printf`：書式付きで標準出力に表示する。`\n`は改行。

## コンパイルと実行

```bash
gcc -std=c11 -Wall -Wextra -o hello hello.c
./hello
```

| オプション | 意味 |
| --- | --- |
| `-std=c11` | C11の規格に従う |
| `-Wall -Wextra` | 警告を多く出す（**必ず付ける**。バグの早期発見に役立つ） |
| `-o hello` | 出力ファイル名を`hello`にする |
| `-g` | デバッグ情報を付ける（gdbで使う） |
| `-O2` | 最適化する |
| `-lm` | 数学ライブラリ（`math.h`の`sqrt`など）をリンクする |

### コンパイルの流れ

1. **プリプロセス**：`#include`や`#define`を展開する。
2. **コンパイル**：Cのソースをアセンブリ言語に変換する。
3. **アセンブル**：機械語のオブジェクトファイル（`.o`）にする。
4. **リンク**：必要なライブラリと結合して、実行ファイルにする。

## 基本のルール

- 文の最後は`;`で終わる。
- 大文字と小文字は区別される。
- `//`は1行コメント、`/* ... */`は複数行コメント。
- 変数は**使う前に宣言**する。
- `main`関数が、実行の開始点になる。

## 変数を使った例

```c
#include <stdio.h>

int main(void)
{
    int a = 3, b = 4;
    printf("%d + %d = %d\n", a, b, a + b);
    return 0;
}
```

**実行結果**

```
3 + 4 = 7
```

入力を受け取る`scanf`や`fgets`は、[文字列](./strings.html)のページで説明します。

## 学習の進め方

1. [変数とデータ型](./types.html)
2. [演算子と制御構文](./control.html)
3. [関数](./functions.html)
4. [配列](./arrays.html)・[文字列](./strings.html)
5. [ポインタ](./pointers.html)（C言語の山場）
6. [構造体](./structs.html)・[動的メモリ確保](./memory.html)
7. [ファイル操作](./file.html)

間違えやすい点は、[よくあるバグとデバッグ](./debug.html)にまとめています。
{% endraw %}

---

© 2026 shunchama. Built with GitHub Pages.
