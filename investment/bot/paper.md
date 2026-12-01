---
layout: default
title: コード②：ペーパートレード（架空の取引所）
parent: ボット取引入門（動くコード付き）
grand_parent: 投資情報
nav_order: 4
date: 2026-12-01
---

# コード②：ペーパートレード（架空の取引所）

> **学習用のデモです。実際の売買はしません**。使っているのは**ドル円の過去の日次レート**（FRB H.10、[datasets/exchange-rates](https://github.com/datasets/exchange-rates)）だけです。**このレートは「終値」ではなく、ニューヨークの正午の買い相場**で、**売値・買値の区別はありません**（1日に1つの値）。**スワップポイント（金利差）・スプレッドの変動・約定のずれ**は入れていません（売買コストは、スプレッドの代わりに一定率を引いています）。**結果は「このルールで儲かる」という意味ではありません**。投資助言ではありません。

## paper.py

**1日ずつデータを流して**、本番のボットと同じ手順で動かします。

1. その日の終値までのデータだけで売買ルールを計算する
2. リスク管理（**最大下落でのキルスイッチ**）を確認する
3. 目標ポジションまで売買する
4. ログを残す

{% raw %}
```python
"""ペーパートレード：過去データを1日ずつ流し、ボットの実運用と同じ形で動かす（資金は架空）。"""
import pandas as pd


class FakeBroker:
    """架空の取引所。ポジションと資産を管理し、約定時に手数料を引く。"""

    def __init__(self, cash=1_000_000.0, cost=0.0002):
        self.cash, self.units, self.cost = cash, 0.0, cost   # units：保有単位（＋買い、－売り）
        self.ratio = 0.0                                     # 直近の目標ポジション（資産に対する比率）

    def equity(self, price):
        return self.cash + self.units * price

    def set_target(self, price, target_ratio):
        """資産に対する比率（例：1.0＝資産と同額を買い持ち）になるよう売買する。"""
        eq = self.equity(price)
        target_units = eq * target_ratio / price
        trade = target_units - self.units
        fee = abs(target_ratio - self.ratio) * eq * self.cost   # 方針を変えたときだけ費用がかかる
        self.cash -= trade * price + fee
        self.units, self.ratio = target_units, target_ratio
        return trade, fee


def run_paper(close: pd.Series, strategy, warmup=300, window=600, max_dd_stop=0.30):
    """
    各日の手順（ボットの本番ループと同じ）：
      1. その日の終値までのデータだけで、売買ルールを計算する
      2. リスク管理（最大下落の停止）を確認する
      3. 目標ポジションまで売買する
      4. ログを残す
    """
    broker = FakeBroker()
    peak, halted, log = broker.equity(close.iloc[0]), False, []
    curve = []
    for i in range(len(close)):
        price = close.iloc[i]
        history = close.iloc[max(0, i - window + 1): i + 1]   # 過去window日分だけ渡す（未来は渡さない）
        if i < warmup or halted:
            target = 0.0
        else:
            target = float(strategy(history).iloc[-1])
        eq = broker.equity(price)
        peak = max(peak, eq)
        if (eq / peak - 1) <= -max_dd_stop and not halted:   # キルスイッチ
            halted, target = True, 0.0
            log.append((close.index[i], "STOP", price, eq))
        prev_ratio = broker.ratio
        broker.set_target(price, target)
        if abs(target - prev_ratio) > 1e-9:              # 方針（目標ポジション）が変わった日だけ記録する
            log.append((close.index[i], "BUY" if target > prev_ratio else "SELL", price, broker.equity(price)))
        curve.append(broker.equity(price))
    return pd.Series(curve, index=close.index), log
```
{% endraw %}

## 結果：バックテストとの一致確認

```
=== D. ペーパートレード：2016年以降を1日ずつ流す（移動平均の交差 20/100） ===
ペーパートレードの最終資産：942,888円（元手 1,000,000円）→ 倍率 0.9429
ベクトル化バックテストの倍率：0.9429  （ほぼ一致すれば、実装が整合している）
売買ログ（先頭5件）：
  2017-03-16 BUY  価格 113.02  資産 999,800
  2017-03-29 SELL 価格 111.05  資産 981,979
  2017-07-10 BUY  価格 114.08  資産 953,709
  2017-08-09 SELL 価格 110.04  資産 919,567
  2017-10-03 BUY  価格 112.80  資産 895,830
売買ログの件数：26

最大下落10%でキルスイッチを入れた場合：停止 あり 2017-09-21、最終倍率 0.9001
```

- **ペーパートレードの最終倍率（0.9429）と、ベクトル化バックテスト（0.9429）が一致**した。**実装が整合している**確認になる。
- **キルスイッチ**（最大下落10%）を入れると、**2017年9月21日に停止**した。**損失を限定できる**一方、**その後の回復には参加できない**（最終倍率0.9001）。

## 本番に進む前に必要なもの

| 項目 | 内容 |
| --- | --- |
| **取引所・証券会社のAPI** | 注文・残高・約定の取得。**認証（APIキー）**、**レート制限**への対応 |
| **約定のずれ** | 終値で売買できるとは限らない。**スリッページ・部分約定・約定拒否** |
| **障害対応** | 通信切断、API障害、**二重注文の防止（冪等性）**、再起動時の状態の復元 |
| **監視・通知** | 異常を検知してメール・チャットに通知。**ログの保存** |
| **セキュリティ** | **出金権限のないAPIキー**を使う。キーを**GitHubに公開しない**。VPSの保護 |
| **少額での検証** | 最初は**失っても問題ない金額**で、**数週間〜数か月**動かす |
| **規制の確認** | **他人の資金の運用・助言・ツールの販売**は、**登録が必要**になることがある |

[← ボット取引入門（動くコード付き）に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
