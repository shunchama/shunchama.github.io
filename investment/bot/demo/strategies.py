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
