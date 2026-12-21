---
layout: default
title: 3. API（HTTP・REST・JSON）
parent: ウェブアプリ開発入門
grand_parent: プログラミング
nav_order: 3
date: 2026-12-21
---

# 3. API（HTTP・REST・JSON）と動くサンプル

**API（Web API）**は、**フロントエンドが、データを取得・変更するための窓口**です。**JSONで、やりとり**することが、多い。

## 3-1. HTTPメソッドと意味

| メソッド | 意味 | 例 |
| --- | --- | --- |
| **GET** | **取得**（**データを変えない**） | `GET /api/todos` |
| **POST** | **新規作成** | `POST /api/todos` |
| **PUT** | **全体の置き換え** | `PUT /api/todos/1` |
| **PATCH** | **一部の更新** | `PATCH /api/todos/1` |
| **DELETE** | **削除** | `DELETE /api/todos/1` |

## 3-2. ステータスコード

| コード | 意味 | 使いどころ |
| --- | --- | --- |
| **200** | **成功** | **取得・更新の成功** |
| **201** | **作成された** | **POSTの成功** |
| **204** | **成功（本文なし）** | **削除の成功** |
| **400** | **リクエストが不正** | **入力の検証エラー** |
| **401** | **認証が必要** | **ログインしていない** |
| **403** | **権限がない** | **ログインはしているが、禁止** |
| **404** | **見つからない** | **存在しない、リソース** |
| **405** | **許可されない、メソッド** | **PUTを受け付けない、URLへのPUT** |
| **500** | **サーバーの内部エラー** | **想定外の例外** |

## 3-3. REST的な、設計の考え方

- **URLは「物（リソース）」の名前**（`/api/todos/1`）。**動詞は、HTTPメソッドで表す**。
- **複数形の名詞を使う**ことが、多い。
- **エラーも、JSONで返す**（`{ "error": "title is required" }`）。
- **入力はサーバー側でも、必ず、検証する**（**フロントの検証は回避できるため**。[5章](./05-security.html)）。
- **「REST」の厳密な定義は議論がある**ので、**まずは、上の慣習に従う**。

## 3-4. サンプル：Node.jsだけで、書いたTodo API

**外部ライブラリを使わず、`http`モジュールだけで書きました**（**学習用**。**実際の開発では、Express・Fastifyなどのフレームワークを使うことが、多い**）。**データはメモリ上**で、**サーバーを再起動すると消えます**。

```js
const http = require('http');

let todos = [{ id: 1, title: '牛乳を買う', done: false }];
let nextId = 2;

function send(res, status, body) {
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8' });
  res.end(JSON.stringify(body));
}

function readJson(req) {
  return new Promise((resolve, reject) => {
    let data = '';
    req.on('data', (c) => { data += c; if (data.length > 1e6) req.destroy(); });
    req.on('end', () => { try { resolve(JSON.parse(data || '{}')); } catch (e) { reject(e); } });
  });
}

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://localhost');
  const m = url.pathname.match(/^\/api\/todos(?:\/(\d+))?$/);
  if (!m) return send(res, 404, { error: 'not found' });
  const id = m[1] ? Number(m[1]) : null;
  try {
    if (req.method === 'GET' && id === null) return send(res, 200, todos);
    if (req.method === 'POST' && id === null) {
      const body = await readJson(req);
      if (typeof body.title !== 'string' || body.title.trim() === '') {
        return send(res, 400, { error: 'title is required' });
      }
      const t = { id: nextId++, title: body.title.trim(), done: false };
      todos.push(t);
      return send(res, 201, t);
    }
    if (req.method === 'PATCH' && id !== null) {
      const t = todos.find((x) => x.id === id);
      if (!t) return send(res, 404, { error: 'not found' });
      const body = await readJson(req);
      if (typeof body.done === 'boolean') t.done = body.done;
      return send(res, 200, t);
    }
    if (req.method === 'DELETE' && id !== null) {
      const n = todos.length;
      todos = todos.filter((x) => x.id !== id);
      return send(res, n === todos.length ? 404 : 204, n === todos.length ? { error: 'not found' } : {});
    }
    return send(res, 405, { error: 'method not allowed' });
  } catch (e) {
    return send(res, 400, { error: 'bad request' });
  }
});

server.listen(3000, () => console.log('listening on http://localhost:3000'));
```

起動して、`curl`で確認した結果（**Node.js v22**）：

```bash
node server.js

curl -s -i localhost:3000/api/todos                       # 200 OK
curl -s -X POST localhost:3000/api/todos \
  -H 'Content-Type: application/json' -d '{"title":"レポートを書く"}'
curl -s -X POST localhost:3000/api/todos \
  -H 'Content-Type: application/json' -d '{"title":""}'
curl -s -X PATCH localhost:3000/api/todos/1 \\
  -H 'Content-Type: application/json' -d '{"done":true}'
curl -s -X DELETE localhost:3000/api/todos/2
```

```text
GET    /api/todos          → 200 [{"id":1,"title":"牛乳を買う","done":false}]
POST   （title あり）      → 201 {"id":2,"title":"レポートを書く","done":false}
POST   （title が空）      → 400 {"error":"title is required"}
PATCH  /api/todos/1        → 200 {"id":1,"title":"牛乳を買う","done":true}
DELETE /api/todos/2        → 204
GET    /nope               → 404 {"error":"not found"}
PUT    /api/todos/1        → 405 {"error":"method not allowed"}
```

**ポイント**：

- **入力の検証**（`title`が、文字列で空でない）。
- **本文のサイズ制限**（`1e6`バイト超で切断）。
- **存在しない、リソースは404**、**対応しない、メソッドは405**。
- **JSONの解析エラーは400**。

## 3-5. ブラウザから、使う

前章の`fetch`で、`/api/todos`を呼べます。**フロントとAPIのドメイン（オリジン）が違うとブラウザがCORSで制限する**（[5章](./05-security.html)）。

## 3-6. まとめ

- **メソッド（GET・POST・PATCH・DELETE）とステータスコードで意味を伝える**。
- **エラーも、JSONで。入力はサーバー側で検証**。
- **まず、`http`モジュールで仕組みを理解**し、**実開発では、フレームワークを使う**。

## 関連ページ
- [前：フロントエンド](./02-frontend.html)
- [次：データベースと認証](./04-database-auth.html)
- [C言語：HTTP（低レベル）](../c/net/http.html)

[← 講座の目次に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
