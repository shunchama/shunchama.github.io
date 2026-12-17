---
layout: default
title: 4. Webの脆弱性
parent: KaliとParrotで学ぶサイバーセキュリティ入門
nav_order: 4
date: 2026-12-15
---

# 4. Webの脆弱性（Burp Suite・DVWA）

> 試すのは、**自分で立てたDVWAやJuice Shop**だけです。

## 全体像：OWASP Top 10

**OWASP**は、Webセキュリティの非営利団体です。**OWASP Top 10**は、Webアプリの重大なリスクをまとめたもので、数年ごとに改訂されます（アクセス制御の不備、暗号化の失敗、インジェクション、設定ミスなど）。

## 代表的な2つ：仕組みと対策

### SQLインジェクション

- **仕組み**：入力値がSQL文に**そのまま埋め込まれる**と、入力内容がSQLの命令として解釈されます。
- 脆弱なコードの例：

```python
sql = "SELECT * FROM users WHERE name = '" + name + "'"
```

- **対策**：**プレースホルダ（プリペアドステートメント）**で、値とSQL文を分けます。

```python
cur.execute("SELECT * FROM users WHERE name = %s", (name,))
```

  加えて、DBユーザーの権限を最小にし、エラーの詳細を画面に出さないようにします。

### クロスサイトスクリプティング（XSS）

- **仕組み**：入力値がHTMLに**エスケープされず出力**されると入力された`<script>`が、閲覧者のブラウザで実行されます。
- **対策**：**出力時にエスケープ**する（`<` → `&lt;`）。**CSP**を設定する。Cookieに`HttpOnly`を付ける。

## Burp Suiteでリクエストを見る

**Burp Suite**（Community版が、KaliにもParrotにも入っています）は、ブラウザとサーバの間に入り、**通信を見る・書き換える**プロキシです。

1. Burpのプロキシ（既定は`127.0.0.1:8080`）を有効にします。
2. ブラウザをそのプロキシに向けます（Burp付属のブラウザが簡単です）。
3. 練習用アプリを操作すると、**リクエストとレスポンス**が見えます。
4. **Repeater**で値を変えて再送し、反応の違いを見ます。

- 分かること：**画面で制限していても、サーバ側で検証していなければ、通信を直接書き換えられる**。
- つまり、**入力の検証は、サーバ側で必ず行う**必要があります。

<figure style="margin:1em 0;text-align:center">
<svg viewBox="0 0 660 200" style="width:100%;max-width:660px;height:auto" role="img" aria-label="Burp Suiteが通信の間に入る仕組み">
<rect x="10" y="60" width="120" height="70" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="70" y="90" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">ブラウザ</text><text x="70" y="110" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">プロキシ設定</text><rect x="230" y="40" width="180" height="110" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="currentColor" fill-opacity="0.14"/><text x="320" y="66" text-anchor="middle" font-size="15" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">Burp Suite</text><text x="320" y="86" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">127.0.0.1:8080</text><text x="320" y="108" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">・通信を見る・止める</text><text x="320" y="124" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">・書き換える</text><text x="320" y="140" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">・Repeaterで再送</text><rect x="510" y="60" width="130" height="70" rx="4" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><text x="575" y="90" text-anchor="middle" font-size="14" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">サーバー</text><text x="575" y="110" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">（練習用アプリ）</text><polyline points="130,80 230,80" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="230,80 222.8,83.5 222.8,76.5" fill="currentColor" stroke="none"/><text x="180" y="70" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">リクエスト</text><polyline points="230,112 130,112" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="130,112 137.2,108.5 137.2,115.5" fill="currentColor" stroke="none"/><text x="180" y="132" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">レスポンス</text><polyline points="410,80 510,80" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="510,80 502.8,83.5 502.8,76.5" fill="currentColor" stroke="none"/><text x="460" y="70" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">リクエスト</text><polyline points="510,112 410,112" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" fill="none"/><polygon points="410,112 417.2,108.5 417.2,115.5" fill="currentColor" stroke="none"/><text x="460" y="132" text-anchor="middle" font-size="11" font-family="sans-serif" fill="currentColor" stroke="none">レスポンス</text><text x="320" y="184" text-anchor="middle" font-size="12" font-weight="bold" font-family="sans-serif" fill="currentColor" stroke="none">通信の途中に入り、中身を確認する（自分の練習環境だけで使う）</text>
</svg>
</figure>

## DVWAで学ぶ流れ

1. セキュリティレベルを`Low`にして、脆弱なコードを画面で確認します（View Source）。
2. **なぜ問題になるのか**をコードで理解します。
3. `Medium`・`High`に上げ、**何がどう防がれているか**をコードで比べます。

## 守る側のチェック

- 入力は**サーバ側で検証**（型・長さ・形式）する。
- SQLは**プレースホルダ**、出力は**エスケープ**。
- **認可**の確認（他人のデータの番号をURLで指定しても、見られないか）。
- ライブラリを**更新**する。
- エラーメッセージに内部情報を出さない。

---

© 2026 shunchama. Built with GitHub Pages.
