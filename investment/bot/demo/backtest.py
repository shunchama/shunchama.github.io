"""バックテスト：ルールを過去データで走らせ、成績を計算する。"""
import numpy as np
import pandas as pd


def backtest(close: pd.Series, position: pd.Series, cost: float = 0.0002, delay: int = 0) -> pd.DataFrame:
    """
    position は「その日のレートを見て決めた目標ポジション」。
    delay=0：その日のレートで約定したことにする（理想化。実際には、見たレートで同時に約定はできない）。
    delay=1：翌日のレートで約定する（シグナルを見てから、1日遅れで売買する）。
    cost はポジションを1変えるごとにかかる費用（0.0002＝0.02%）。スプレッド（売値と買値の差の半分）や
    滑り（スリッページ）の代わり。このデモには、売値と買値の区別はない。
    """
    position = position.shift(delay).fillna(0.0) if delay else position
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
