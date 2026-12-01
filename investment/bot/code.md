---
layout: default
title: コード①：データ・売買ルール・バックテスト
parent: ボット取引入門（動くコード付き）
grand_parent: 投資情報
nav_order: 2
date: 2026-12-01
---

# コード①：データ・売買ルール・バックテスト

> **学習用のデモです。実際の売買はしません**。使っているのは**ドル円の過去の日次レート**（FRB H.10、[datasets/exchange-rates](https://github.com/datasets/exchange-rates)）だけです。**スワップポイント（金利差）・スプレッドの変動・約定のずれ**は入れていません。**結果は「このルールで儲かる」という意味ではありません**。投資助言ではありません。

## data.py（データ取得）

{% raw %}
```python
"""データ取得：ドル円の日次レート（FRB H.10、datasets/exchange-rates）。"""
import pathlib
import urllib.request

import pandas as pd

URL = "https://raw.githubusercontent.com/datasets/exchange-rates/main/data/daily.csv"
CACHE = pathlib.Path(__file__).with_name("daily.csv")


def load_usdjpy() -> pd.Series:
    """ドル円（1ドル＝何円）の日次終値を、日付をインデックスにして返す。"""
    if not CACHE.exists():
        urllib.request.urlretrieve(URL, CACHE)
    df = pd.read_csv(CACHE, parse_dates=["Date"])
    df = df[df["Country"] == "Japan"]
    s = pd.to_numeric(df.set_index("Date")["Exchange rate"], errors="coerce").dropna()
    s = s[~s.index.duplicated()].sort_index()
    return s.astype(float).rename("close")
```
{% endraw %}

## strategies.py（売買ルール）

各ルールは、**終値の時系列を受け取り、目標ポジションの時系列を返す**関数です。

{% raw %}
```python
"""売買ルール：どれも「終値までのデータだけ」を見て、目標ポジション（+1買い, 0なし, -1売り）を返す。"""
import numpy as np
import pandas as pd


def _hold_state(entry_long, exit_long, entry_short=None, exit_short=None) -> pd.Series:
    """エントリー／エグジットの条件から、状態（+1/0/-1）を前日から引き継いで作る。"""
    pos = np.zeros(len(entry_long))
    cur = 0
    for i in range(len(entry_long)):
        if cur == 0:
            if entry_long.iloc[i]:
                cur = 1
            elif entry_short is not None and entry_short.iloc[i]:
                cur = -1
        elif cur == 1 and exit_long.iloc[i]:
            cur = 0
        elif cur == -1 and exit_short is not None and exit_short.iloc[i]:
            cur = 0
        pos[i] = cur
    return pd.Series(pos, index=entry_long.index)


def buy_and_hold(close: pd.Series) -> pd.Series:
    return pd.Series(1.0, index=close.index)


def sma_cross(close: pd.Series, fast=20, slow=100, long_only=False) -> pd.Series:
    """移動平均の交差：短期線が長期線の上なら買い、下なら売り（または何もしない）。"""
    f, s = close.rolling(fast).mean(), close.rolling(slow).mean()
    pos = np.where(f > s, 1.0, 0.0 if long_only else -1.0)
    return pd.Series(pos, index=close.index).where(s.notna(), 0.0)


def breakout(close: pd.Series, enter=55, leave=20) -> pd.Series:
    """ドンチャン・ブレイクアウト：直近55日高値を超えたら買い、20日安値を割ったら手仕舞い。"""
    hi_e, lo_e = close.shift(1).rolling(enter).max(), close.shift(1).rolling(enter).min()
    hi_l, lo_l = close.shift(1).rolling(leave).max(), close.shift(1).rolling(leave).min()
    return _hold_state(close > hi_e, close < lo_l, close < lo_e, close > hi_l)


def rsi(close: pd.Series, n=14) -> pd.Series:
    d = close.diff()
    up = d.clip(lower=0).rolling(n).mean()
    dn = (-d.clip(upper=0)).rolling(n).mean()
    return 100 - 100 / (1 + up / dn)


def rsi_reversion(close: pd.Series, n=14, low=30, high=70) -> pd.Series:
    """RSIの逆張り：30未満で買い→50で手仕舞い、70超で売り→50で手仕舞い。"""
    r = rsi(close, n)
    return _hold_state(r < low, r > 50, r > high, r < 50)


def zscore_reversion(close: pd.Series, n=20, k=2.0) -> pd.Series:
    """平均回帰：平均から標準偏差のk倍以上離れたら逆方向、平均に戻ったら手仕舞い。"""
    z = (close - close.rolling(n).mean()) / close.rolling(n).std()
    return _hold_state(z < -k, z > 0, z > k, z < 0)


def momentum(close: pd.Series, lookback=250) -> pd.Series:
    """時系列モメンタム：過去lookback日で上がっていれば買い、下がっていれば売り。"""
    r = close / close.shift(lookback) - 1
    return pd.Series(np.sign(r), index=close.index).fillna(0.0)


def vol_target(position: pd.Series, close: pd.Series, target=0.10, window=20, cap=2.0) -> pd.Series:
    """ポジションの大きさを、値動きが荒いときは小さく、穏やかなときは大きくする。"""
    vol = close.pct_change().rolling(window).std() * np.sqrt(252)
    scale = (target / vol).clip(upper=cap).fillna(0.0)
    return position * scale
```
{% endraw %}

## backtest.py（バックテスト）

{% raw %}
```python
"""バックテスト：ルールを過去データで走らせ、成績を計算する。"""
import numpy as np
import pandas as pd


def backtest(close: pd.Series, position: pd.Series, cost: float = 0.0002) -> pd.DataFrame:
    """
    position は「その日の終値で決めた目標ポジション」。
    その日の終値で約定し、翌日の値動きから損益が出る（shift(1)で先読みを防ぐ）。
    cost はポジションを1変えるごとにかかる費用（0.0002＝0.02%）。
    """
    ret = close.pct_change().fillna(0.0)
    pos_prev = position.shift(1).fillna(0.0)          # 昨日決めたポジションが、今日の値動きに乗る
    turnover = position.diff().abs().fillna(position.abs())  # 売買した量
    gross = pos_prev * ret
    net = gross - turnover.shift(0) * cost            # 約定した日にコストを引く
    return pd.DataFrame({"ret": net, "equity": (1 + net).cumprod(), "turnover": turnover})


def stats(result: pd.DataFrame) -> dict:
    r, eq = result["ret"], result["equity"]
    years = len(r) / 252
    dd = (eq / eq.cummax() - 1).min()
    ann_vol = r.std() * np.sqrt(252)
    return {
        "最終倍率": float(eq.iloc[-1]),
        "年率": float(eq.iloc[-1] ** (1 / years) - 1) if eq.iloc[-1] > 0 else float("nan"),
        "年率変動": float(ann_vol),
        "シャープ": float(r.mean() * 252 / ann_vol) if ann_vol > 0 else float("nan"),
        "最大下落": float(dd),
        "売買回数": int((result["turnover"] > 1e-9).sum()),
    }
```
{% endraw %}

### ポイント

- `position.shift(1)`：**昨日決めたポジション**が、**今日の値動き**に乗る。
- `cost`：ポジションを変えるたびにかかる費用（既定は0.02%）。
- `stats()`：最終倍率、年率、年率変動、**シャープレシオ**（リスクあたりの収益）、最大下落、売買回数。

[← ボット取引入門（動くコード付き）に戻る](./)

---

© 2026 shunchama. Built with GitHub Pages.
