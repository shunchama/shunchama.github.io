---
layout: default
title: ボット取引入門（動くコード付き）
parent: 投資情報
nav_order: 11
has_children: true
date: 2026-12-01
---

# ボット取引入門（動くコード付き）

> **注意**：使っているドル円のレートは、**終値ではなく、FRBが公表するニューヨークの正午の買い相場**（1日に1つの値、**売値・買値の区別なし**）です。**同じ日のレートで約定する理想化**や、**売買コストを一定率で代用**している点など、**現実との違い**は[結果のページ](./results.html)に書いています。

ボット取引（自動売買）の**部品を実際に動かして確認**します。ドル円の過去データ（1971年〜）で売買ルール、バックテスト、ペーパートレードを作り、**過剰最適化の実験**までを行います。

- [ボットは何でできているか](./overview.html)
- [コード①：データ・売買ルール・バックテスト](./code.html)
- [結果：実際に動かした出力](./results.html)
- [コード②：ペーパートレード（架空の取引所）](./paper.html)
- [注意点・法律・詐欺](./cautions.html)

**関連：[トレーディングボットのレポート（別サイト）](https://shunchama.github.io/trading_bot-report/index.html){:target="_blank" rel="noopener"}**

コードは `investment/bot/demo/` にあります（`python run_all.py` で実行）。

---

© 2026 shunchama. Built with GitHub Pages.
