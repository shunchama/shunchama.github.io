---
layout: default
title: venvとは（Pythonの仮想環境）
parent: 仮想化・コンテナ入門
nav_order: 3
date: 2026-12-15
---

# venvとは（Pythonの仮想環境）

**venv**は、Pythonに標準で入っている、**仮想環境**を作る機能です（`python -m venv`）。**プロジェクトごとに、独立したPythonのパッケージ置き場を作る**ために使います。標準ライブラリとして入ったのは、Python 3.3からです。

## なぜ必要か

- PCに入っているPythonに、`pip install`でライブラリを入れ続けると、**すべてのプロジェクトが、同じ置き場を共有**します。
- プロジェクトAは、あるライブラリのバージョン2をプロジェクトBはバージョン3を必要とする場合、**どちらかが動かなくなります**。
- 最近のLinux（Debian 12、Ubuntu 23.04以降など）では、OSが管理するPythonに直接`pip install`すると**`externally-managed-environment`というエラー**が出ます。**OSのツールを壊さないための保護**で対処として、venvの利用が案内されます。

## 仕組み

- `python -m venv .venv`を実行すると**`.venv`フォルダ**ができます。
- 中には、**Python本体へのリンク（またはコピー）と、`pip`、そして、パッケージを入れる`lib/.../site-packages`**があります。
- 有効化するとそのターミナルでの`python`・`pip`が、**この`.venv`の中のもの**に切り替わります。
- Pythonのパッケージだけを分けます。**OSやシステムのライブラリまでは、分けません**。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 600 246" style="width:100%;max-width:600px;height:auto" role="img" aria-label="venvによる環境の分離">
<rect x="150" y="10" width="300" height="56" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.08"/><text x="300" y="34" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">システムのPython</text><text x="300" y="54" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">（OSやツールが使う。汚さない）</text><rect x="20" y="110" width="260" height="100" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="150" y="132" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">プロジェクトA／.venv</text><rect x="40" y="144" width="220" height="26" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.12"/><text x="150" y="162" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリX バージョン1</text><rect x="40" y="174" width="220" height="26" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.06"/><text x="150" y="192" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">そのプロジェクト専用のpip・パッケージ</text><rect x="320" y="110" width="260" height="100" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="450" y="132" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">プロジェクトB／.venv</text><rect x="340" y="144" width="220" height="26" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.12"/><text x="450" y="162" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリX バージョン2</text><rect x="340" y="174" width="220" height="26" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.06"/><text x="450" y="192" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">そのプロジェクト専用のpip・パッケージ</text><polyline points="240,66 150,110" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="150,110 154.9,103.7 158.0,110.0" fill="currentColor" stroke="none"/><polyline points="360,66 450,110" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="450,110 442.0,110.0 445.1,103.7" fill="currentColor" stroke="none"/><text x="300" y="100" text-anchor="middle" font-size="11" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">python -m venv .venv</text><text x="300" y="232" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">プロジェクトごとに、独立した置き場 → 互いに干渉しない</text>
</svg>
</figure>

## 基本の使い方

```bash
# 仮想環境を作る（.venvというフォルダができる）
python3 -m venv .venv

# 有効化する（Linux・Mac）
source .venv/bin/activate

# 有効化する（Windows PowerShell）
.venv\Scripts\Activate.ps1

# 有効化する（Windows コマンドプロンプト）
.venv\Scripts\activate.bat

# どのPythonが使われているか確認する
which python        # Windowsは where python

# ライブラリを入れる（.venvの中だけに入る）
pip install requests

# 入っているものを一覧にして、記録する
pip freeze > requirements.txt

# 終わるとき
deactivate
```

- 有効化するとプロンプトの先頭に`(.venv)`と表示されます。
- Windows PowerShellで、スクリプトの実行が拒否される場合は、実行ポリシーの設定が必要です（`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`など）。

## 他の人・別のPCで同じ環境を作る

```bash
git clone <リポジトリ>
cd <リポジトリ>
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

- **`requirements.txt`を共有**すれば、同じバージョンのライブラリを再現できます。
- **`.venv`フォルダ自体はGitに入れません**（`.gitignore`に`.venv/`を書きます）。OSやPCごとに違い、サイズも大きいためです。

## よくある注意点

| 注意 | 理由 |
| --- | --- |
| **`.venv`をコピー・移動しない** | 中のスクリプトに、**作った場所の絶対パス**が書き込まれているため、壊れる。作り直す方が早い |
| **有効化を忘れて`pip install`する** | **システム側のPython**に入ってしまう（またはエラーになる）。`which python`で確認する |
| **Pythonのバージョンは後から変えられない** | 作ったときのPythonのバージョンに固定される。変えるときは、作り直す |
| **Debian・Ubuntuで作れない** | `python3-venv`のパッケージが別になっていることがある（`sudo apt install python3-venv`） |

## 関連するツール

| ツール | 特徴 |
| --- | --- |
| **venv** | 標準で入っている。最小限の機能 |
| **virtualenv** | venvの元になったサードパーティ製。機能が多く、古いPythonにも対応 |
| **conda** | Anaconda・Minicondaのツール。**Python以外のパッケージ**（C言語のライブラリなど）も管理できる |
| **pipx** | **コマンドラインのアプリ**をそれぞれ独立した仮想環境に入れて使う |
| **Poetry・uv** | 仮想環境の作成、依存関係の管理、ロックファイルをまとめて扱う。uvは高速さが特徴 |

## 仮想マシン・Dockerとの違い

- venvは、**Pythonのパッケージだけを分離する、軽い仕組み**です。
- [Docker](./docker.html)は、**OSのファイルやライブラリを含む、アプリの動く環境ごと**を分けます。
- [VM（仮想マシン）](./vm.html)は、**OSごと**を分けます。
- 「環境を分ける」という考え方は共通ですが、**分ける範囲が違います**。

| | venv | Docker | VM |
| --- | --- | --- | --- |
| 分ける範囲 | Pythonのパッケージ | アプリの実行環境（OSのカーネルは共有） | OSごと |
| 軽さ | 非常に軽い | 軽い | 重い |
| 他言語・OSのライブラリも分けられるか | 分けられない | 分けられる | 分けられる |

[Kaliで学ぶサイバーセキュリティ入門](../security/setup.html)で使うKaliやParrotでも、Pythonのツールを入れるときは、venvまたはpipxを使うのが、一般的です。

---

© 2026 shunchama. Built with GitHub Pages.
