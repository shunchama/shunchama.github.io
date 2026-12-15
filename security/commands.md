---
layout: default
title: 9. コマンド一覧（早見表）
parent: KaliとParrotで学ぶサイバーセキュリティ入門
nav_order: 9
date: 2026-12-15
---

# 9. コマンド一覧（早見表）

> このページは、[1. KaliまたはParrotの用意](./setup.html)〜[7. 守る側の視点](./defense.html)で出てきたコマンドを**参照用に一箇所にまとめたもの**です。**自分の練習環境（[2. 練習環境](./lab.html)）以外では使いません**。

## Kali / Parrotの基本操作

```bash
# 更新
sudo apt update && sudo apt full-upgrade -y

# 辞書ファイルの場所を確認し、圧縮されていれば展開する
ls /usr/share/wordlists/
sudo gunzip /usr/share/wordlists/rockyou.txt.gz

# 自分のIPアドレスを確認する（相手が、同じネットワークにいるか確認するときにも使う）
ip a
```

## 練習環境を立てる（Docker）

```bash
# OWASP Juice Shop（わざと脆弱にしたWebアプリ）を起動する
docker run --rm -p 3000:3000 bkimminich/juice-shop
# ブラウザで http://localhost:3000 を開く

# 起動中のコンテナを確認する／止める
docker ps
docker stop <コンテナID>
```

## 偵察・スキャン（nmap）

```bash
# 同じネットワークの機器を探す（ポートは調べない）
nmap -sn 192.168.56.0/24

# 開いているポートを調べる（上位1000ポート）
nmap 192.168.56.101

# サービスとバージョンも調べる
nmap -sV 192.168.56.101

# 全ポート（1〜65535）を調べる
nmap -p- 192.168.56.101

# 標準スクリプトとOS推定も行う（管理者権限が必要）
sudo nmap -sC -sV -O 192.168.56.101
```

## Webの通信を見る（Burp Suite）

- Burpを起動し、プロキシ（既定は`127.0.0.1:8080`）を有効にする。
- ブラウザのプロキシ設定をそれに向ける（Burp付属のブラウザが簡単）。
- **Repeater**で、同じリクエストを値を変えて再送する。

詳しい手順は[4. Webの脆弱性](./web.html)を参照してください。

## パスワードの監査（John the Ripper・hashcat）

> 対象は、**自分で作ったハッシュ**、または自分の練習環境のデータだけです。詳しくは、[5. パスワードの守り方](./password.html)を参照してください。

```bash
# 練習用のハッシュを、自分で作る
echo -n "password123" | md5sum
echo '482c811da5d5b4bc6d497ffa98491e38' > hash.txt

# 辞書攻撃（John the Ripper）
john --format=raw-md5 --wordlist=/usr/share/wordlists/rockyou.txt hash.txt
john --show hash.txt

# 辞書攻撃（hashcat、-m 0 はMD5、-a 0 は辞書攻撃）
hashcat -m 0 -a 0 hash.txt /usr/share/wordlists/rockyou.txt

# 総当たり（hashcat、-a 3 は総当たり、?l?l?l?l は小文字4文字）
hashcat -m 0 -a 3 hash.txt ?l?l?l?l
```

## 通信を見る（Wireshark）

| フィルタ | 内容 |
| --- | --- |
| `http` | HTTP通信 |
| `dns` | 名前解決 |
| `ip.addr == 192.168.56.101` | そのIPアドレスの通信 |
| `tcp.port == 443` | ポート443のTCP通信 |
| `tcp.flags.syn == 1` | 接続開始のパケット |

詳しくは、[6. 通信を見る](./network.html)を参照してください。

## 関連ページ

- [1. KaliまたはParrotの用意](./setup.html)
- [2. 練習環境](./lab.html)
- [3. 偵察とスキャン](./recon.html)
- [4. Webの脆弱性](./web.html)
- [5. パスワードの守り方](./password.html)
- [6. 通信を見る](./network.html)
- [7. 守る側の視点](./defense.html)
- [8. 法律とルール](./legal.html)

[← KaliとParrotで学ぶサイバーセキュリティ入門に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
