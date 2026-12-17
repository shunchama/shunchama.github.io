---
layout: default
title: 5. パスワードの守り方
parent: KaliとParrotで学ぶサイバーセキュリティ入門
nav_order: 5
date: 2026-12-15
---

# 5. パスワードの守り方（保存方法と認証）

## サービス側：パスワードの保存

- パスワードは**そのまま保存せず**、**ハッシュ値**（元に戻せない一方向の変換結果）で保存します。
- ただし、**MD5やSHA-1などの高速なハッシュをそのまま使うのは不適切**です。
- 推奨されるのは、**bcrypt・scrypt・Argon2**など、**わざと計算を重くした**、パスワード用の方式です。
- ユーザーごとに**ランダムな塩（ソルト）**を付けて、同じパスワードでも、別のハッシュ値にします。
- **漏えいに備える**考え方です。データベースが盗まれても、元のパスワードが、すぐには分からないようにします。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 640 262" style="width:100%;max-width:640px;height:auto" role="img" aria-label="パスワードのハッシュ保存と照合の流れ">
<text x="14" y="24" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">登録時</text><rect x="20" y="36" width="120" height="44" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="80" y="56" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">パスワード</text><text x="80" y="72" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">pass123</text><rect x="20" y="88" width="120" height="34" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="80" y="110" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">＋ ソルト（ランダム）</text><polyline points="140,70 200,78" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="200,78 192.4,80.5 193.3,73.6" fill="currentColor" stroke="none"/><polyline points="140,105 200,92" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="200,92 193.7,96.9 192.2,90.1" fill="currentColor" stroke="none"/><rect x="200" y="52" width="170" height="64" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.14"/><text x="285" y="78" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ハッシュ関数</text><text x="285" y="98" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">bcrypt・Argon2など</text><polyline points="370,84 430,84" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="430,84 422.8,87.5 422.8,80.5" fill="currentColor" stroke="none"/><rect x="430" y="52" width="170" height="64" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="515" y="78" text-anchor="middle" font-size="13" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ハッシュ値</text><text x="515" y="98" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">（DBには、これを保存）</text><line x1="430" y1="130" x2="200" y2="130" stroke="#e5484d" stroke-width="2" stroke-dasharray="6 4"/><text x="315" y="150" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">元に戻せない（一方向）</text><text x="315" y="128" text-anchor="middle" font-size="20" font-weight="bold" font-family="sans-serif" fill="#e5484d">✕</text><text x="14" y="196" text-anchor="start" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ログイン時</text><rect x="20" y="206" width="150" height="44" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="95" y="226" text-anchor="middle" font-size="11" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">入力されたパスワード</text><text x="95" y="242" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">＋ 保存済みのソルト</text><polyline points="170,228 220,228" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="220,228 212.8,231.5 212.8,224.5" fill="currentColor" stroke="none"/><rect x="220" y="206" width="120" height="44" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.14"/><text x="280" y="232" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">同じ方法で計算</text><polyline points="340,228 390,228" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="390,228 382.8,231.5 382.8,224.5" fill="currentColor" stroke="none"/><rect x="390" y="206" width="100" height="44" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="440" y="232" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">一致するか比較</text><text x="560" y="222" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">保存されたハッシュ値と</text><text x="560" y="238" text-anchor="middle" font-size="11" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">同じなら、ログイン成功</text>
</svg>
</figure>

## サービス側：認証の強化

- **多要素認証（MFA）**を用意する（パスキー・認証アプリなど）。
- **ログイン試行の回数制限**・一時ロック・通知を入れる。
- 他サイトで漏れたパスワードの**使い回し**（リスト型攻撃）を検知・防止する。
- 初期パスワードや、機器の既定の認証情報は**必ず変更**させる。

## 利用者側

| 対策 | 理由 |
| --- | --- |
| **長くする**（12文字以上が目安） | 長さが、推測のされにくさに最も効く |
| **使い回さない** | 1か所の漏えいが、他に波及する |
| **パスワードマネージャを使う** | 長くランダムな文字列を覚えずに使える |
| **多要素認証を有効にする** | パスワードが漏れても、突破されにくい |
| **漏えい確認サイトを使う**（Have I Been Pwned など） | 自分のアドレスが漏えいに含まれたかを確認できる |

## 練習環境で見られること

- DVWAなどの練習環境は、**パスワードの扱いが脆弱な例**（弱いハッシュ、既定のパスワード）を含んでいます。
- **コードを読み、なぜ危険なのか、どう直すか**を確認します。

## ハッシュを「割る」側を体験する（John the Ripper・hashcat）

> 対象にするのは、**自分で作ったハッシュ**（下の例のように、自分でわざと生成したもの）、または**自分の練習環境のデータ**だけです。他人のアカウントのハッシュや、漏えいしたとされるデータは使いません。目的は**守る側として、弱いパスワードやハッシュがどれだけ早く割れるかを数字で体感する**ことです。

**John the Ripper**と**hashcat**は、パスワードのハッシュに対して、辞書攻撃や総当たりを行うツールです。KaliにもParrotにも入っています。

1. 自分で、練習用のハッシュを作ります。

```bash
# 自分で決めた文字列のMD5ハッシュを作る（練習用）
echo -n "password123" | md5sum
```

2. 作ったハッシュをファイルに保存します（`hash.txt`）。

```bash
echo '482c811da5d5b4bc6d497ffa98491e38' > hash.txt
```

3. **辞書攻撃**（Kali付属の辞書を使う）：

```bash
# John the Ripperの例（形式はハッシュの種類に合わせて指定）
john --format=raw-md5 --wordlist=/usr/share/wordlists/rockyou.txt hash.txt
john --show hash.txt
```

```bash
# hashcatの例（-m 0 はMD5、-a 0 は辞書攻撃）
hashcat -m 0 -a 0 hash.txt /usr/share/wordlists/rockyou.txt
```

4. **総当たり**（短い・単純なパスワードでのみ、現実的な時間で終わる）：

```bash
# hashcatの例（-a 3 は総当たり、?l?l?l?l は小文字4文字）
hashcat -m 0 -a 3 hash.txt ?l?l?l?l
```

### 分かること

- 辞書に載っている単語やよくあるパスワード（`password123`など）は、**数秒〜数分で割れます**。
- 短い（6〜8文字程度までの）パスワードは文字種が少なければ、**総当たりでも現実的な時間で割れます**。
- **MD5やSHA-1は計算が速いため、1秒間に大量の候補を試せます**。これが、[サービス側の保存](#サービス側パスワードの保存)で、bcrypt・Argon2のような**わざと遅いハッシュ**を使う理由です。同じ辞書・同じGPUでも、Argon2などに対する総当たりは、桁違いに時間がかかります。
- **塩（ソルト）がないと、同じパスワードの利用者をまとめて割る、事前計算（レインボーテーブル）が効きやすくなります。**

### 守る側としての使い道

- 自社・自分のシステムで使っているハッシュ方式が、**どれだけ脆弱か**を許可された範囲内の監査で確認する（パスワード監査）。
- 利用者に求める**パスワードの条件**（長さ・複雑さ）が、実際にどれだけ効くかを数字で示す。
- この体験をもとに[利用者側の対策](#利用者側)（長く・使い回さない・多要素認証）の必要性を説明できるようにする。

---

© 2026 shunchama. Built with GitHub Pages.
