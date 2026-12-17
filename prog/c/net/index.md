---
layout: default
title: C言語：ネットワークプログラミング
parent: C言語
nav_order: 3
has_children: true
date: 2026-12-17
---

# C言語：ネットワークプログラミング

**ソケットAPI**を使って、**TCP・UDPの通信、複数クライアントの処理、簡単なHTTPサーバー**をC言語で書きます。**すべてのコードは、`gcc -std=gnu11 -Wall -Wextra -Werror`で、警告なしにコンパイルし、同じPCの中（ループバック）で、実際に動かして結果を確認**したものです（Linux、gcc 13）。

> **自分のPCの中だけで試してください**。他人のコンピュータへの接続・スキャンは許可がない限り行いません（[法律とルール](../../../security/legal.html)）。この検証環境では**IPv6が無効**だったため、**IPv6での実際の通信は確認していません**。

## ツリー（全体の構成）

```
C言語：ネットワークプログラミング
├─ 1. ソケットの基本（TCPのサーバーとクライアント）
├─ 2. 名前解決とIPv6（getaddrinfo）
├─ 3. UDP（データグラム通信）
├─ 4. 複数のクライアントを扱う（poll）
├─ 5. メッセージの区切りと、部分的な送受信
├─ 6. HTTPサーバーを手書きする
└─ 7. 堅牢にするために（エラー・タイムアウト・シグナル）
```

| ページ | 内容 |
| --- | --- |
| [1. ソケットの基本](./basics.html) | `socket`・`bind`・`listen`・`accept`・`connect`、バイトオーダー、TCPのエコーサーバー |
| [2. 名前解決とIPv6](./resolve.html) | `getaddrinfo`、候補を順に試して接続する |
| [3. UDP](./udp.html) | `sendto`・`recvfrom`、TCPとの違い、タイムアウト |
| [4. 複数のクライアント](./multi.html) | `fork`・スレッド・`poll`の比較、`poll`サーバー |
| [5. メッセージの区切り](./framing.html) | **TCPはストリーム**、`send_all`・`recv_all`、長さ付き形式 |
| [6. HTTPサーバー](./http.html) | HTTPの形式、`curl`・`nc`での確認、パストラバーサル |
| [7. 堅牢にするために](./robust.html) | `SIGPIPE`、タイムアウト、`SO_REUSEADDR`、エラー一覧、セキュリティのチェックリスト |

## 前提知識

- [C言語：基礎](../group-basic.html)：特に[ポインタ](../pointers.html)・[構造体](../structs.html)。
- [POSIXのシステムプログラミング](../advanced/posix-io.html)：ファイルディスクリプタ、`fork`、`poll`の簡単な説明。
- **ネットワークの基礎**：IPアドレス、ポート、TCP／UDP（[SE用語集：ネットワーク](../../../se-glossary/network.html)）。

---

© 2026 shunchama. Built with GitHub Pages.
