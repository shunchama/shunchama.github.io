---
layout: default
title: Dockerとは
parent: 仮想化・コンテナ入門
nav_order: 2
date: 2026-12-15
---

# Dockerとは

**Docker**は、アプリケーションを**コンテナ**という単位で動かすための技術です。2013年にdotCloud社（後のDocker社）が公開しました。

## コンテナとは何か

- アプリケーションと、それが必要とする**ライブラリ・設定・依存関係一式**を**1つのパッケージ（イメージ）**にまとめ、どこでも同じように動かす仕組みです。
- 「自分のPCでは動いたのに、本番サーバでは動かない」という、**環境差による不具合**を減らすのが、主な目的です。

## [VM(仮想マシン)](./vm.html)との違い

<figure style="margin:1em 0;text-align:center">
<svg viewBox="-5 0 720 306" style="width:100%;max-width:720px;height:auto" role="img" aria-label="仮想マシンとコンテナの構造の違い">
<text x="165" y="20" text-anchor="middle" font-size="15" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">仮想マシン（VM）</text><rect x="0" y="260" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="165" y="282" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ハードウェア（CPU・メモリ・ストレージ）</text><rect x="0" y="224" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="165" y="246" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ホストOS（ホスト型の場合）</text><rect x="0" y="188" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="165" y="210" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ハイパーバイザー（VirtualBox・KVMなど）</text><rect x="0" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.16"/><text x="52.3333" y="173" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ゲストOS</text><rect x="0" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="52.3333" y="135" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="0" y="74" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="52.3333" y="97" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><rect x="112.667" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.16"/><text x="165" y="173" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ゲストOS</text><rect x="112.667" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="165" y="135" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="112.667" y="74" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="165" y="97" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><rect x="225.333" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.16"/><text x="277.667" y="173" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ゲストOS</text><rect x="225.333" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="277.667" y="135" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="225.333" y="74" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="277.667" y="97" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><text x="545" y="20" text-anchor="middle" font-size="15" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">コンテナ（Docker）</text><rect x="380" y="260" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="545" y="282" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ハードウェア（CPU・メモリ・ストレージ）</text><rect x="380" y="224" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="545" y="246" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ホストOS（カーネル）</text><rect x="380" y="188" width="330" height="34" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="545" y="210" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">コンテナエンジン（Docker）</text><rect x="380" y="112" width="104.667" height="74" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.0"/><rect x="380" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="432.333" y="173" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="380" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="432.333" y="135" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><rect x="492.667" y="112" width="104.667" height="74" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.0"/><rect x="492.667" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="545" y="173" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="492.667" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="545" y="135" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><rect x="605.333" y="112" width="104.667" height="74" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.0"/><rect x="605.333" y="150" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.05"/><text x="657.667" y="173" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">ライブラリ</text><rect x="605.333" y="112" width="104.667" height="36" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="657.667" y="135" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">アプリ</text><text x="165" y="60" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">OSごと複数動かす（重い・隔離が強い）</text><text x="545" y="60" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">カーネルは共有（軽い・隔離は弱め）</text>
</svg>
</figure>


| | 仮想マシン(VM) | コンテナ(Docker) |
| --- | --- | --- |
| 仕組み | **ハードウェアごと仮想化**し、その上で**OS（ゲストOS）をまるごと動かす** | **OSのカーネルを共有**し、プロセスを**隔離**して動かす |
| 起動の速さ | 数十秒〜数分 | **数秒程度**のことが多い |
| 1台あたりの数 | 比較的少ない（OSの分だけ重い） | **多数を同時に動かしやすい**（軽量） |
| 隔離の強さ | **強い**（OSごと別） | VMより**弱い**（カーネルを共有するため） |

- Dockerは、Linuxの**namespaces**（プロセス・ネットワークなどの隔離）と**cgroups**（CPU・メモリなどの資源制限）という、Linuxカーネルの機能を使っています。
- Windows・Macでも使えますが、内部的には**Linux仮想マシンを介して**動いています（Docker Desktopなど）。

## 主な用語

| 用語 | 意味 |
| --- | --- |
| **イメージ（Image）** | アプリケーションと環境を固めた、**雛形**。変更できない。 |
| **コンテナ（Container）** | イメージを元に、**実際に起動した実体**。 |
| **Dockerfile** | イメージの**作り方**を書いた設定ファイル（手順書）。 |
| **レジストリ（Registry）** | イメージを保存・共有する場所。**Docker Hub**が代表例。 |
| **ボリューム（Volume）** | コンテナが消えても残したい**データの保存場所**。 |

## 基本的な使い方（例）

```bash
# イメージを取得する
docker pull nginx

# コンテナとして起動する（ホストの8080番をコンテナの80番につなぐ）
docker run -d -p 8080:80 nginx

# 動いているコンテナを確認する
docker ps

# コンテナを止める
docker stop <コンテナID>
```

`Dockerfile`を書いて`docker build`すると、**自分だけのイメージ**を作れます。

```dockerfile
FROM python:3.12
COPY . /app
WORKDIR /app
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
```

## なぜ普及したか

- **開発環境と本番環境を揃えられる**（「動く環境」ごと配れる）。
- **軽量で起動が速い**ため、1台のサーバで、多数のアプリを動かせる。
- **マイクロサービス**（アプリを小さな部品に分けて作る設計）と相性がよく、各部品を別々のコンテナで動かせる。
- **Kubernetes**などと組み合わせ、多数のコンテナを自動で管理（増減・再起動）する運用が広がりました。

## 注意点・限界

- コンテナは、VMほど強く隔離されていないため、**ホストのカーネルの脆弱性**が、コンテナの隔離を破る経路になることがあります。
- Windows用のアプリをLinuxベースのコンテナでそのまま動かすことはできません（カーネルを共有するため）。
- 「軽い」とはいえ、**イメージの中身が肥大化**すると、起動や配布が遅くなります。

[Kaliで学ぶサイバーセキュリティ入門](../security/lab.html)の記事でも、練習環境（Juice Shopなど）の起動に、Dockerを使う例を紹介しています。

---

© 2026 shunchama. Built with GitHub Pages.
