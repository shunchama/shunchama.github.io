"""テクニカル指標の計算式（pandas）。入力は、日付順の価格データ（終値 c、高値 h、安値 l、出来高 v）。"""
import numpy as np
import pandas as pd


def sma(c, n):
    return c.rolling(n).mean()


def ema(c, n):
    """指数移動平均。最初の値は、最初のn個の単純平均で作る。"""
    a = 2 / (n + 1)
    out = pd.Series(np.nan, index=c.index)
    out.iloc[n - 1] = c.iloc[:n].mean()
    for i in range(n, len(c)):
        out.iloc[i] = a * c.iloc[i] + (1 - a) * out.iloc[i - 1]
    return out


def wma(c, n):
    w = np.arange(1, n + 1)
    return c.rolling(n).apply(lambda x: (x * w).sum() / w.sum(), raw=True)


def macd(c, fast=12, slow=26, signal=9):
    m = ema(c, fast) - ema(c, slow)
    s = m.copy()
    first = m.first_valid_index()
    i0 = m.index.get_loc(first)
    s[:] = np.nan
    s.iloc[i0 + signal - 1] = m.iloc[i0:i0 + signal].mean()
    a = 2 / (signal + 1)
    for i in range(i0 + signal, len(m)):
        s.iloc[i] = a * m.iloc[i] + (1 - a) * s.iloc[i - 1]
    return m, s, m - s


def rsi(c, n=14):
    """ワイルダー方式のRSI（最初のn日は単純平均、以降は (前の平均×(n-1)＋今回)÷n）。"""
    d = c.diff()
    up, dn = d.clip(lower=0), (-d.clip(upper=0))
    au, ad = pd.Series(np.nan, index=c.index), pd.Series(np.nan, index=c.index)
    au.iloc[n], ad.iloc[n] = up.iloc[1:n + 1].mean(), dn.iloc[1:n + 1].mean()
    for i in range(n + 1, len(c)):
        au.iloc[i] = (au.iloc[i - 1] * (n - 1) + up.iloc[i]) / n
        ad.iloc[i] = (ad.iloc[i - 1] * (n - 1) + dn.iloc[i]) / n
    return 100 - 100 / (1 + au / ad)


def stochastic(h, l, c, n=14, d=3):
    hh, ll = h.rolling(n).max(), l.rolling(n).min()
    k = 100 * (c - ll) / (hh - ll)
    return k, k.rolling(d).mean()


def bollinger(c, n=20, k=2.0):
    mid = c.rolling(n).mean()
    sd = c.rolling(n).std(ddof=0)            # 母標準偏差
    up, lo = mid + k * sd, mid - k * sd
    return mid, up, lo, (c - lo) / (up - lo), (up - lo) / mid


def true_range(h, l, c):
    pc = c.shift(1)
    return pd.concat([h - l, (h - pc).abs(), (l - pc).abs()], axis=1).max(axis=1)


def wilder(x, n):
    """ワイルダー平滑化：最初はn個の合計（または平均）、以降は 前の値 － 前の値/n ＋ 今回。"""
    out = pd.Series(np.nan, index=x.index)
    first = x.first_valid_index()
    i0 = x.index.get_loc(first)
    out.iloc[i0 + n - 1] = x.iloc[i0:i0 + n].mean()
    for i in range(i0 + n, len(x)):
        out.iloc[i] = (out.iloc[i - 1] * (n - 1) + x.iloc[i]) / n
    return out


def atr(h, l, c, n=14):
    return wilder(true_range(h, l, c), n)


def dmi_adx(h, l, c, n=14):
    up, dn = h.diff(), -l.diff()
    pdm = pd.Series(np.where((up > dn) & (up > 0), up, 0.0), index=c.index)
    mdm = pd.Series(np.where((dn > up) & (dn > 0), dn, 0.0), index=c.index)
    tr = true_range(h, l, c)
    trn = wilder(tr.iloc[1:], n)
    pdi = 100 * wilder(pdm.iloc[1:], n) / trn
    mdi = 100 * wilder(mdm.iloc[1:], n) / trn
    dx = 100 * (pdi - mdi).abs() / (pdi + mdi)
    return pdi, mdi, wilder(dx.dropna(), n)


def roc(c, n=12):
    return (c / c.shift(n) - 1) * 100


def deviation(c, n=25):
    m = c.rolling(n).mean()
    return (c - m) / m * 100


def cci(h, l, c, n=20):
    tp = (h + l + c) / 3
    ma = tp.rolling(n).mean()
    md = tp.rolling(n).apply(lambda x: np.abs(x - x.mean()).mean(), raw=True)
    return (tp - ma) / (0.015 * md)


def williams_r(h, l, c, n=14):
    hh, ll = h.rolling(n).max(), l.rolling(n).min()
    return -100 * (hh - c) / (hh - ll)


def obv(c, v):
    sign = np.sign(c.diff()).fillna(0.0)
    return (sign * v).cumsum()


def vwap(h, l, c, v):
    tp = (h + l + c) / 3
    return (tp * v).cumsum() / v.cumsum()


def ichimoku(h, l, c):
    tenkan = (h.rolling(9).max() + l.rolling(9).min()) / 2
    kijun = (h.rolling(26).max() + l.rolling(26).min()) / 2
    span1 = ((tenkan + kijun) / 2).shift(26)
    span2 = ((h.rolling(52).max() + l.rolling(52).min()) / 2).shift(26)
    chikou = c.shift(-26)
    return tenkan, kijun, span1, span2, chikou


def pivot(h, l, c):
    p = (h + l + c) / 3
    return {"P": p, "R1": 2 * p - l, "S1": 2 * p - h, "R2": p + (h - l), "S2": p - (h - l)}


def fib_retracement(high, low, ratios=(0.236, 0.382, 0.5, 0.618, 0.786)):
    return {r: high - (high - low) * r for r in ratios}


def heikin_ashi(o, h, l, c):
    hc = (o + h + l + c) / 4
    ho = pd.Series(np.nan, index=c.index)
    ho.iloc[0] = (o.iloc[0] + c.iloc[0]) / 2
    for i in range(1, len(c)):
        ho.iloc[i] = (ho.iloc[i - 1] + hc.iloc[i - 1]) / 2
    return ho, pd.concat([h, ho, hc], axis=1).max(axis=1), pd.concat([l, ho, hc], axis=1).min(axis=1), hc


def donchian(h, l, n=20):
    return h.rolling(n).max(), l.rolling(n).min()


def parabolic_sar(h, l, af0=0.02, af_step=0.02, af_max=0.2):
    sar = np.zeros(len(h)); up = True; ep = h.iloc[0]; af = af0; sar[0] = l.iloc[0]
    for i in range(1, len(h)):
        sar[i] = sar[i - 1] + af * (ep - sar[i - 1])
        if up:
            sar[i] = min(sar[i], l.iloc[i - 1], l.iloc[max(i - 2, 0)])
            if l.iloc[i] < sar[i]:
                up, sar[i], ep, af = False, ep, l.iloc[i], af0
            elif h.iloc[i] > ep:
                ep, af = h.iloc[i], min(af + af_step, af_max)
        else:
            sar[i] = max(sar[i], h.iloc[i - 1], h.iloc[max(i - 2, 0)])
            if h.iloc[i] > sar[i]:
                up, sar[i], ep, af = True, ep, h.iloc[i], af0
            elif l.iloc[i] < ep:
                ep, af = l.iloc[i], min(af + af_step, af_max)
    return pd.Series(sar, index=h.index)
