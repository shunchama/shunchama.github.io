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
