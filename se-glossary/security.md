---
layout: default
title: セキュリティ
parent: SE用語集
nav_order: 5
date: 2026-11-30
---

# セキュリティ

> 一般的な技術解説の整理で**一次資料（RFC・各製品の公式ドキュメント）での照合はしていません**。仕様や既定値は**製品・バージョンで異なる**ことがあります。実務では、使用する製品の公式ドキュメントで確認してください。

脆弱性、攻撃手法、認証、暗号、運用対策など、SEが押さえるべき用語。（24項目）

| 用語 | 一言で | 詳しい解説 |
| --- | --- | --- |
| **CIA（情報セキュリティの3要素）**<br><small>Confidentiality / Integrity / Availability</small> | 守るべき3つの性質 | **機密性**（許可された人だけが見られる）、**完全性**（改ざんされない）、**可用性**（必要なときに使える）。ほかに真正性、責任追跡性、信頼性などを加える場合もある。 |
| **脆弱性 / CVE / CVSS**<br><small>vulnerability / Common Vulnerabilities and Exposures</small> | 弱点の識別と評価 | **CVE**は脆弱性に付く識別番号（CVE-2024-xxxx）。**CVSS**は深刻度のスコア（0〜10）。スコアだけでなく、**自社の環境で悪用されうるか**で優先度を決める。 |
| **ゼロデイ**<br><small>zero-day</small> | 対策が出る前に悪用される脆弱性 | 修正パッチが存在しない状態での攻撃。**WAFやIPS、権限の絞り込み、監視**などの多層防御で被害を減らす。 |
| **SQLインジェクション**<br><small>SQL injection</small> | 入力でSQLを書き換える攻撃 | 入力値をSQL文字列に直接連結すると、`' OR '1'='1`のような入力で意図しないSQLが実行される。**プリペアドステートメント（バインド変数）**を使うのが基本の対策。 |
| **XSS**<br><small>Cross-Site Scripting</small> | ページに悪意あるスクリプトを埋め込む | 入力値をそのまま画面に出力すると、閲覧者のブラウザで実行される。対策：**出力時のエスケープ**、`Content-Security-Policy`、Cookieの`HttpOnly`。 |
| **CSRF**<br><small>Cross-Site Request Forgery</small> | ログイン中の利用者に、意図しない操作をさせる | 悪意あるサイトから、ログイン済みのサイトへリクエストを送らせる。対策：**CSRFトークン**、Cookieの**SameSite**属性。 |
| **SSRF**<br><small>Server-Side Request Forgery</small> | サーバーに、内部へのリクエストを送らせる | 外部から与えたURLをサーバーが取得する機能で、**内部ネットワークやクラウドのメタデータ（169.254.169.254）**にアクセスさせる。URLの許可リスト、内部アドレスの拒否で対策する。 |
| **OSコマンドインジェクション / パストラバーサル**<br><small>command injection / path traversal</small> | 外部入力でコマンドやパスを操作 | シェル経由のコマンドに入力を連結すると、任意のコマンドが実行される。`../`でディレクトリを遡る攻撃もある。**シェルを使わないAPI**を使い、パスを正規化・検証する。 |
| **DoS / DDoS**<br><small>(Distributed) Denial of Service</small> | サービスを使えなくする攻撃 | 大量のリクエストでリソースを枯渇させる。**DDoS**は多数の端末から行う。対策：CDN・WAF・DDoS対策サービス、レート制限、スケールアウト。 |
| **ブルートフォース / パスワードスプレー / クレデンシャルスタッフィング** | 認証への総当たり攻撃 | **ブルートフォース**：1つのIDに多数のパスワードを試す。**パスワードスプレー**：多数のIDに少数の一般的なパスワードを試す。**クレデンシャルスタッフィング**：流出したID/パスワードの使い回しを試す。対策：多要素認証、ロック・遅延、漏えいパスワードの拒否。 |
| **多要素認証**<br><small>MFA / 2FA</small> | 複数の要素を組み合わせる認証 | 知識（パスワード）、所持（スマホ・セキュリティキー）、生体（指紋）のうち2つ以上。**FIDO2/パスキー**は、フィッシングに強い。SMSの認証コードは、SIMスワップ等のリスクがある。 |
| **ハッシュ / ソルト / ストレッチング**<br><small>hash / salt</small> | パスワードの安全な保存 | パスワードは平文で保存せず、**ソルト付きで遅いハッシュ関数**（bcrypt、scrypt、Argon2）で保存する。MD5やSHA-1の単純なハッシュは不十分。**ハッシュは暗号化と違い、元に戻せない**。 |
| **共通鍵暗号 / 公開鍵暗号**<br><small>symmetric / asymmetric encryption</small> | 暗号の2方式 | **共通鍵**（AES）は同じ鍵で暗号化・復号する（高速）。**公開鍵**（RSA、楕円曲線）は鍵のペアを使う（鍵配送が楽、遅い）。TLSでは、公開鍵で鍵を交換して、共通鍵で通信を暗号化する。 |
| **電子署名 / PKI**<br><small>digital signature / Public Key Infrastructure</small> | 改ざんと本人性の検証 | 秘密鍵で署名し、公開鍵で検証する。**PKI**は、認証局（CA）が公開鍵の持ち主を保証する仕組み（サーバー証明書、コード署名）。 |
| **最小権限の原則**<br><small>principle of least privilege</small> | 必要最小限の権限だけを与える | ユーザー、アプリ、IAMロールのすべてに適用する。侵害されたときの影響範囲（**ブラスト半径**）を小さくする。 |
| **ゼロトラスト**<br><small>zero trust</small> | 「社内だから安全」と考えない | ネットワークの内外を問わず、**常に認証・認可・検証**する。ID、端末の状態、アクセスのコンテキストで判断する。 |
| **WAF / IDS / IPS**<br><small>Web Application Firewall / Intrusion Detection (Prevention) System</small> | 攻撃の検知・防御 | **WAF**：Webアプリへの攻撃（SQLi、XSS）をHTTPレベルで遮断。**IDS**：不正な通信を検知して通知。**IPS**：検知して自動遮断。誤検知の調整（チューニング）が運用の鍵。 |
| **SIEM / SOC**<br><small>Security Information and Event Management / Security Operation Center</small> | ログを集めて脅威を検知する | 各種ログを集約・相関分析する基盤が**SIEM**、24時間監視する組織が**SOC**。 |
| **OWASP Top 10** | Webアプリの代表的な脆弱性リスト | OWASPが公開する、重要なリスクの一覧（アクセス制御の不備、暗号化の失敗、インジェクション、安全でない設計、設定ミスなど）。**脆弱性診断やコードレビューの観点**として使う。 |
| **サプライチェーン攻撃 / SBOM**<br><small>supply chain attack / Software Bill of Materials</small> | 部品（依存ライブラリ）経由の攻撃 | 悪意のあるパッケージや、乗っ取られたライブラリが混入する。**SBOM**は、ソフトウェアの構成部品の一覧で、脆弱性が出たときの影響調査に使う。依存関係のバージョン固定と定期的な更新が必要。 |
| **ペネトレーションテスト / 脆弱性診断**<br><small>penetration test / vulnerability assessment</small> | 実際に攻撃を試して弱点を探す | **脆弱性診断**は、網羅的に脆弱性を探す。**ペネトレーションテスト**は、侵入して到達できる範囲を示す。事前に**許可を得て**実施する。 |
| **暗号化（保存時・通信時）**<br><small>at rest / in transit</small> | データの守り方 | **通信時**はTLS、**保存時**はディスク・DB・ストレージの暗号化。**鍵の管理（KMS）**と、アクセス権限の分離が重要。 |
| **インシデントレスポンス**<br><small>incident response</small> | 事故への対応 | 検知→初動（封じ込め）→調査→復旧→再発防止、の流れ。**連絡体制、手順、ログの保全**をあらかじめ決めておく。**CSIRT**は、そのための組織。 |
| **ISMS / ISO 27001**<br><small>Information Security Management System</small> | 情報セキュリティの管理体制の認証 | 組織としてリスクを管理する仕組み。日本では**プライバシーマーク**（個人情報の取り扱い）もある。 |

[← SE用語集に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
