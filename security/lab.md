---
layout: default
title: 2. 練習環境
parent: KaliとParrotで学ぶサイバーセキュリティ入門
nav_order: 2
date: 2026-12-15
---

# 2. 練習環境（壊してよい標的を用意する）

学習には、**合法的に攻撃してよい標的**が必要です。主な選択肢は次のとおりです。

## 自分で立てる標的（ローカル）

| 名前 | 内容 | 向いている学習 |
| --- | --- | --- |
| **Metasploitable 2 / 3** | わざと脆弱にした、Linuxの仮想マシン | ポートスキャン、サービスの脆弱性、Metasploitの基本 |
| **DVWA**（Damn Vulnerable Web Application） | わざと脆弱にした、PHP製のWebアプリ | SQLインジェクション、XSS、コマンドインジェクションなど |
| **OWASP Juice Shop** | 現代的な、脆弱なWebアプリ（ゲーム形式） | Webの脆弱性全般、OWASP Top 10 |
| **OWASP WebGoat** | 手順を追って学べる、脆弱なJavaアプリ | 脆弱性の仕組みの理解 |

- 多くが、**Docker**で起動できます。例：

```bash
docker run --rm -p 3000:3000 bkimminich/juice-shop
# ブラウザで http://localhost:3000
```

- **ホストオンリーのネットワーク**に置き、外に公開しません（[1. KaliまたはParrotの用意](./setup.html)）。

## オンラインの学習・CTFサイト

| 名前 | 特徴 |
| --- | --- |
| **TryHackMe** | 手順つきのルーム形式。初心者向け。ブラウザ上でも動かせます。 |
| **Hack The Box** | 実践的な標的が多く、中級者以上にも向きます。 |
| **picoCTF** | カーネギーメロン大学の初心者向けCTF。 |
| **OverTheWire（Bandit）** | Linuxの基本をゲーム形式で学べます。 |
| **SECCON**・各種CTF | 日本国内のCTFや、初心者向けの勉強会もあります。 |

- 利用規約と料金は、各サイトで確認してください。
- **CTF**（Capture The Flag）は問題を解いて、隠された文字列（フラグ）を見つける競技です。

## やってはいけないこと

- 練習用の標的を**インターネットに公開**する（実際に攻撃されます）。
- 「練習できそうだから」と、**公開されている他人のサイト**に試す。

---

© 2026 shunchama. Built with GitHub Pages.
