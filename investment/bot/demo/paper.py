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
