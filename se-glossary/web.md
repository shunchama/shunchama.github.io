---
layout: default
title: Web・HTTP・API
parent: SE用語集
nav_order: 2
date: 2026-11-30
---

# Web・HTTP・API

> 一般的な技術解説の整理で**一次資料（RFC・各製品の公式ドキュメント）での照合はしていません**。仕様や既定値は**製品・バージョンで異なる**ことがあります。実務では、使用する製品の公式ドキュメントで確認してください。

HTTP、REST API、認証・認可、TLS、ブラウザの仕組みなど、Webサービス開発の用語。（21項目）

| 用語 | 一言で | 詳しい解説 |
| --- | --- | --- |
| **HTTPメソッド**<br><small>GET / POST / PUT / PATCH / DELETE</small> | リクエストの種類 | **GET**（取得）、**POST**（作成・処理）、**PUT**（全体の置換）、**PATCH**（部分更新）、**DELETE**（削除）。GET・PUT・DELETEは**冪等**（何回送っても結果が同じ）で、POSTは冪等とは限らない。 |
| **冪等性**<br><small>idempotency</small> | 同じ操作を何回行っても結果が同じ | 通信の失敗でリトライしても、二重に処理されないための性質。POSTで注文を作るAPIでは、**冪等キー**（Idempotency-Key）を使って重複登録を防ぐ。 |
| **HTTPステータスコード**<br><small>status code</small> | 応答の結果を表す3桁の数字 | **2xx**成功（200 OK、201 Created、204 No Content）／**3xx**リダイレクト（301恒久、302一時、304 Not Modified）／**4xx**クライアント側の問題（400不正な要求、401未認証、403権限なし、404未発見、409競合、429リクエスト過多）／**5xx**サーバー側の問題（500、502、503、504）。 |
| **HTTPヘッダー**<br><small>HTTP header</small> | リクエスト・レスポンスの付帯情報 | **Content-Type**（データ形式）、**Authorization**（認証情報）、**Cache-Control**（キャッシュの指示）、**User-Agent**、**Cookie / Set-Cookie**、**Location**（リダイレクト先）など。 |
| **REST / RESTful API**<br><small>Representational State Transfer</small> | リソースをURLで表し、HTTPメソッドで操作する設計 | 例：`GET /users/123`、`POST /users`。**ステートレス**（サーバーがクライアントの状態を持たない）が原則。成熟度や設計の細かさは、チームごとの流儀に違いがある。 |
| **OpenAPI / Swagger**<br><small>OpenAPI Specification</small> | REST APIの仕様を記述する標準形式 | YAMLやJSONでエンドポイント・パラメーター・レスポンスを定義し、**ドキュメントの自動生成**や、クライアント・サーバーのコード生成、モックサーバーに使える。 |
| **JSON / XML / YAML**<br><small>data formats</small> | データのやり取りに使うテキスト形式 | **JSON**：軽量でWeb APIの標準。**XML**：タグ形式で、企業システムや設定に残る。**YAML**：インデントで構造を表し、設定ファイル（Kubernetes、CI）で多用。YAMLは**インデントの誤り**や型の暗黙変換（noがfalseになる等）に注意。 |
| **GraphQL / gRPC / WebSocket**<br><small>API・通信方式</small> | REST以外の通信方式 | **GraphQL**：必要なフィールドだけをクライアントが指定して取得する。**gRPC**：Protocol Buffersを使う高速なRPC（サービス間通信）。**WebSocket**：サーバーとクライアントの双方向の常時接続（チャット、リアルタイム更新）。 |
| **セッションとCookie**<br><small>session / cookie</small> | ログイン状態の保持 | サーバー側が状態を持つ**セッション**と、ブラウザが送る**Cookie**（セッションIDなど）の組み合わせが基本。詳しくは[Cookieとキャッシュの違い](../terms/cookie_cache.html)を参照。 |
| **認証と認可**<br><small>authentication / authorization</small> | 「誰か」の確認と、「何ができるか」の判定 | **認証**（AuthN）はユーザーが本人であることの確認、**認可**（AuthZ）はそのユーザーに操作の権限があるかの判定。両者の混同は、設計ミスや脆弱性の原因になる。401は未認証、403は認可の拒否。 |
| **OAuth 2.0 / OpenID Connect**<br><small>OAuth 2.0 / OIDC</small> | 権限委譲の標準／認証の標準 | **OAuth 2.0**は、パスワードを渡さずに第三者アプリへ**アクセス権限を委譲**する仕組み（認可）。**OIDC**はその上に認証（IDトークン）を載せたもの（「Googleでログイン」など）。 |
| **JWT**<br><small>JSON Web Token</small> | 署名付きのJSONトークン | ヘッダー・ペイロード・署名の3部分をBase64URLで連結する。サーバーが状態を持たずに検証できるが、**発行後の失効が難しい**。ペイロードは暗号化されていない（誰でも読める）ので、**機密情報を入れない**。 |
| **SSO / SAML**<br><small>Single Sign-On / Security Assertion Markup Language</small> | 1回のログインで複数のサービスを使う | 企業のID基盤（Entra ID、Okta など）にログインして、各SaaSに入れる。SAMLはXMLベースのOIDCはJSONベースの代表的な方式。 |
| **CORS / 同一オリジンポリシー**<br><small>Cross-Origin Resource Sharing</small> | ブラウザが他のオリジンへの通信を制限する仕組み | **オリジン**は「スキーム＋ホスト＋ポート」の組。別オリジンのAPIをブラウザのJavaScriptから呼ぶには、サーバーが `Access-Control-Allow-Origin` などで許可する必要がある。CORSは**ブラウザ側の制限**で、curlなどには効かない。 |
| **TLS / SSL証明書**<br><small>Transport Layer Security</small> | 通信の暗号化とサーバーの身元確認 | HTTPSの土台。サーバー証明書は**認証局（CA）**が署名し、ブラウザが信頼する。**中間証明書**の設定漏れは、「一部の端末だけエラーになる」原因になる。有効期限切れは典型的な障害。SSLは旧称で、現在はTLS 1.2/1.3が主流。 |
| **HSTS**<br><small>HTTP Strict Transport Security</small> | 常にHTTPSでアクセスさせる指示 | `Strict-Transport-Security` ヘッダーで、一定期間はHTTP接続を拒否させる。**中間者攻撃（ダウングレード攻撃）**への対策。 |
| **HTTP/2・HTTP/3** | HTTPの高速化版 | **HTTP/2**は、1接続で多重化（複数のやり取りを並行）、ヘッダー圧縮。**HTTP/3**は、TCPではなくUDPベースの**QUIC**を使い、接続の確立が速く、パケットロスに強い。 |
| **SPA / SSR / CSR / SSG**<br><small>rendering methods</small> | 画面の生成場所の違い | **SPA**：1ページ内でJavaScriptが画面を切り替える。**CSR**：ブラウザで描画、**SSR**：サーバーで描画してHTMLを返す（初回表示とSEOに有利）、**SSG**：ビルド時にHTMLを生成する。 |
| **Webhook / ポーリング** | イベントの通知方式 | **ポーリング**は、クライアントが定期的に問い合わせる。**Webhook**は、イベント発生時にサーバーが指定のURLへ通知する。受け側は、**署名の検証**と**重複・順序入れ替わりへの対応**が必要。 |
| **レート制限**<br><small>rate limiting</small> | 一定時間あたりのリクエスト数を制限 | 過負荷や悪用を防ぐ。超えると**429 Too Many Requests**を返し、`Retry-After`で待ち時間を伝えることが多い。クライアント側は、**指数バックオフ**でリトライするのが定石。 |
| **ページネーション**<br><small>pagination</small> | 大量のデータを分割して返す | **オフセット方式**（`?page=2`）は単純だが、大きいオフセットで遅くなる。**カーソル方式**（前回の最後の位置を指定）はデータの追加・削除に強く、大規模データ向き。 |

[← SE用語集に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
