---
layout: default
title: 1. KaliまたはParrotの用意
parent: KaliとParrotで学ぶサイバーセキュリティ入門
nav_order: 1
date: 2026-12-15
---

# 1. KaliまたはParrotの用意（仮想マシンで安全に始める）

## どちらを選ぶか

- 迷ったら、情報が多く、資格試験（OSCPなど）でも標準的に使われる**Kali**で問題ありません。
- **デスクトップの見た目や軽さで選びたい・かわいい方がいい**なら、**Parrot OS（Security Edition）**も、ツールの中身はほぼ同じです。見た目は紫系で、オウムのロゴが入っています。
- 以下の手順は**ダウンロード元以外、ほぼ共通**です。異なる箇所はその都度書きます。

## 入れ方の選択肢

| 方法 | 特徴 |
| --- | --- |
| **仮想マシン（VirtualBox・VMware・UTM など）** | **最初のおすすめ**。公式サイトに、仮想マシン用のイメージが公開されており、取り込むだけで使えます。失敗しても、元に戻せます。 |
| WSL2（Windows） | 手軽ですが、ネットワーク周りの制約があり、練習用の標的と同じネットワークに置きにくい場面があります。 |
| USBから起動（Live） | 本体に何も残さずに使えます。ただし、設定の保存や性能に注意が必要です。 |
| 本体に直接インストール | 普段使いと混ざるため、入門には勧めません。 |

- ダウンロードは**公式サイトから**行います（Kaliは`kali.org`、Parrotは`parrotsec.org`）。**ハッシュ値（SHA-256）を確認**します。非公式サイトの改変版には、注意が必要です。
- Parrotは、ダウンロードページで**Security Edition**（検査ツール入り）を選びます。**Home Edition**は、日常使い向けで、検査ツールが入っていません。
- 最近の公式イメージの初期ユーザー・パスワードは、`kali`/`kali`や`parrot`/`parrot`など、バージョンにより異なります。公式の案内で確認し、**初回に、パスワードを変更**します。

## ネットワークの設定（重要）

練習用の標的は**わざと脆弱**です。インターネットや家庭内のネットワークにさらしてはいけません。

- VirtualBoxなら、**ホストオンリーアダプター**または**内部ネットワーク**を使い、KaliまたはParrotと標的を**同じ閉じたネットワーク**に置きます。
- 更新などで外に出たいときだけ、KaliまたはParrotに、別に**NAT**のアダプターを足します。
- 標的の側には、外に出るアダプター（ブリッジなど）を**付けません**。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 580 270" style="width:100%;max-width:580px;height:auto" role="img" aria-label="検査環境のネットワーク構成">
<rect x="10" y="70" width="560" height="190" rx="8" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 4"/><text x="24" y="92" text-anchor="start" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ホストPC（VirtualBoxなど）</text><rect x="100" y="8" width="160" height="30" rx="15" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="180" y="28" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">インターネット</text><rect x="40" y="110" width="180" height="64" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.1"/><text x="130" y="138" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Kali／Parrot</text><text x="130" y="158" text-anchor="middle" font-size="12" font-family="sans-serif" fill="currentColor" stroke="none">（検査する側）</text><rect x="370" y="110" width="180" height="64" rx="4" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" fill="currentColor" fill-opacity="0.1"/><text x="460" y="134" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">標的（練習用）</text><text x="460" y="152" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">DVWA・Metasploitable</text><text x="460" y="166" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">Juice Shopなど</text><polyline points="150,110 150,38" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><polygon points="150,38 153.5,45.2 146.5,45.2" fill="currentColor" stroke="none"/><text x="160" y="60" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">アダプター2（NAT）：更新のときだけ</text><polyline points="460,110 460,24 262,24" fill="none" stroke="#e5484d" stroke-width="2" stroke-dasharray="6 4" stroke-linecap="round"/><text x="460" y="74" text-anchor="middle" font-size="26" font-weight="bold" font-family="sans-serif" fill="#e5484d">✕</text><text x="472" y="44" text-anchor="start" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">外には出さない</text><rect x="190" y="214" width="200" height="32" rx="16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="290" y="235" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ホストオンリー網（閉じた網）</text><polyline points="130,174 130,230 190,230" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="122" y="200" text-anchor="end" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">アダプター1</text><polyline points="460,174 460,230 390,230" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="468" y="200" text-anchor="start" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">アダプター1</text>
</svg>
</figure>

## 最初にやる設定

```bash
sudo apt update
sudo apt full-upgrade -y
```

- 作業前に、**スナップショット**を取ります。壊したら、戻せます。
- 共有フォルダやクリップボード共有は必要なとき以外は、**切っておく**と安全です。
- ツールの使い方は、`man ツール名`、または`ツール名 --help`で確認します。

## 辞書ファイルの場所

KaliにもParrotにも、パスワードの辞書が入っています（`/usr/share/wordlists/`）。`rockyou.txt`は、圧縮されている場合があります。

```bash
ls /usr/share/wordlists/
sudo gunzip /usr/share/wordlists/rockyou.txt.gz   # 圧縮されている場合
```

---

© 2026 shunchama. Built with GitHub Pages.
