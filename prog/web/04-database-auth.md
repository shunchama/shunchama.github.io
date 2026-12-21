---
layout: default
title: 4. データベースと認証
parent: ウェブアプリ開発入門
grand_parent: プログラミング
nav_order: 4
date: 2026-12-21
---

# 4. データベースと認証

## 4-1. なぜ、データベースか

前章のサンプルはデータをメモリに持つため再起動で消えます。永続的に保存し、複数のリクエストから、安全に読み書きするため、データベース（DB）を使います。

## 4-2. リレーショナルDB（RDB）とSQL

| 項目 | 内容 |
| --- | --- |
| 構造 | 表（テーブル）と行・列。表どうしをIDで関連づける |
| 例 | PostgreSQL、MySQL、SQLite |
| 言語 | SQL |
| 強み | 整合性（制約・トランザクション）、複雑な検索・集計 |

```sql
CREATE TABLE todos (
  id    INTEGER PRIMARY KEY,
  title TEXT NOT NULL,
  done  BOOLEAN NOT NULL DEFAULT FALSE
);

INSERT INTO todos (title) VALUES ('牛乳を買う');
SELECT id, title FROM todos WHERE done = FALSE ORDER BY id;
UPDATE todos SET done = TRUE WHERE id = 1;
DELETE FROM todos WHERE id = 1;
```

- SQLの文字列に、ユーザー入力をそのまま、連結しない（**SQLインジェクション**。[5章](./05-security.html)）。プレースホルダー（`?`や`$1`）を使う。
- **トランザクション**：複数の更新を「全部成功」か「全部取り消し」にする（振込の例：引き落としと入金をまとめる）。
- **インデックス**：検索を速くする、仕組み（更新は遅くなる）。

## 4-3. NoSQL

| 種類 | 例 | 向く場面 |
| --- | --- | --- |
| ドキュメント型 | MongoDB | 構造が変わりやすい、データ |
| キーバリュー型 | Redis | キャッシュ、セッション、順位表 |

**迷ったら、まず、RDB**（多くの用途で足りる）。NoSQLは特定の必要があるときに足す。

## 4-4. 認証と認可

| 用語 | 意味 |
| --- | --- |
| 認証（Authentication） | 「誰か」を確かめる（ログイン） |
| 認可（Authorization） | 「何をしてよいか」を判断する（権限） |

### パスワードの保存

- **パスワードはそのまま、保存しない**。ハッシュ化して保存（bcrypt、scrypt、Argon2 などの専用の遅い、ハッシュ関数）。
- ソルト（ランダムな付加データ）を付ける（**主要なライブラリは自動で付ける**）。
- MD5・SHA-1・単純なSHA-256をそのまま、パスワードに使わない（**高速すぎ、総当たりに弱い**）。

### セッションとCookie

```text
ログイン成功 → サーバーが、セッションIDを、発行
            → Cookie（Set-Cookie）で、ブラウザに、渡す
以降のリクエスト → ブラウザが、Cookieを、自動で、送る → サーバーが、IDから、ユーザーを、特定
```

| Cookieの属性 | 意味 |
| --- | --- |
| HttpOnly | JSから、読めない（XSSでの盗難を減らす） |
| Secure | HTTPSの通信のみ |
| SameSite | 他サイトからの送信を制限（CSRFの対策） |

### トークン（JWTなど）

- 署名つきのトークンを発行し、リクエストごとに送る方式。
- 便利だが無効化（ログアウト・失効）が難しいなど、**設計上の注意がある**。初心者はまず、セッション方式が分かりやすい。

### 外部認証

- 「Googleでログイン」など（OAuth 2.0・OpenID Connect）：**自前でパスワードを持たずに済む**。実装にはライブラリやサービスの利用を推奨。
- **自前で認証を一から、作ることは避ける**（間違えやすい）。

## 4-5. まとめ

- **永続化にはDB**。まずはRDB（SQL）。
- **SQLはプレースホルダー**。トランザクションで整合性を守る。
- **パスワードは専用のハッシュ関数で**。CookieはHttpOnly・Secure・SameSite。
- **認証は実績のある、仕組みを使う**。

## 関連ページ
- [前：API](./03-api.html)
- [次：セキュリティ](./05-security.html)
- [セキュリティ入門](../../security/)

[← 講座の目次に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
