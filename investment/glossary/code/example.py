import numpy as np, pandas as pd
import indicators as ti
# --- 手計算で確かめられる小さな例 ---
c5 = pd.Series([10, 11, 12, 13, 14.0])
print("SMA5          ", ti.sma(c5, 5).iloc[-1])            # 12
print("EMA3 (a=0.5)  ", ti.ema(pd.Series([10, 12, 11, 13.0]), 3).iloc[-1])  # 12
b = ti.bollinger(pd.Series([10, 12, 11, 13, 14.0]), 5, 2)
print("Bollinger     ", [round(float(x.iloc[-1]), 3) for x in b[:3]])        # 12, 14.828, 9.172
print("WMA3          ", ti.wma(pd.Series([10, 11, 12.0]), 3).iloc[-1])        # (10*1+11*2+12*3)/6=11.3333
# RSI: 上昇が +1 を7日、下落が -1 を7日（n=14）の平均 → 0.5 / 0.5 → RSI=50
cc = pd.Series([100 + (i % 2) for i in range(16)], dtype=float)  # 交互に上下
print("RSI(交互)     ", round(float(ti.rsi(cc, 14).iloc[-1]), 2))
# --- 乱数で作った仮データ ---
rng = np.random.default_rng(42)
n = 120
c = pd.Series(100 + np.cumsum(rng.normal(0.1, 1.0, n)), index=pd.date_range("2026-01-01", periods=n, freq="B"))
o = c.shift(1).fillna(c.iloc[0]) + rng.normal(0, 0.2, n)
h = pd.concat([o, c], axis=1).max(axis=1) + rng.uniform(0.1, 0.8, n)
l = pd.concat([o, c], axis=1).min(axis=1) - rng.uniform(0.1, 0.8, n)
v = pd.Series(rng.integers(900, 1500, n).astype(float), index=c.index)
last = {
 "終値": c.iloc[-1],
 "SMA(25)": ti.sma(c, 25).iloc[-1],
 "EMA(12)": ti.ema(c, 12).iloc[-1],
 "WMA(10)": ti.wma(c, 10).iloc[-1],
 "MACD": ti.macd(c)[0].iloc[-1], "MACDシグナル": ti.macd(c)[1].iloc[-1], "ヒストグラム": ti.macd(c)[2].iloc[-1],
 "RSI(14)": ti.rsi(c).iloc[-1],
 "%K(14)": ti.stochastic(h, l, c)[0].iloc[-1], "%D(3)": ti.stochastic(h, l, c)[1].iloc[-1],
 "BB 上": ti.bollinger(c)[1].iloc[-1], "BB 下": ti.bollinger(c)[2].iloc[-1], "%b": ti.bollinger(c)[3].iloc[-1],
 "ATR(14)": ti.atr(h, l, c).iloc[-1],
 "+DI": ti.dmi_adx(h, l, c)[0].iloc[-1], "-DI": ti.dmi_adx(h, l, c)[1].iloc[-1], "ADX": ti.dmi_adx(h, l, c)[2].iloc[-1],
 "ROC(12)%": ti.roc(c).iloc[-1], "乖離率(25)%": ti.deviation(c).iloc[-1],
 "CCI(20)": ti.cci(h, l, c).iloc[-1], "ウィリアムズ%R": ti.williams_r(h, l, c).iloc[-1],
 "OBV": ti.obv(c, v).iloc[-1], "VWAP": ti.vwap(h, l, c, v).iloc[-1],
}
tk, kj, s1, s2, ch = ti.ichimoku(h, l, c)
last.update({"転換線": tk.iloc[-1], "基準線": kj.iloc[-1], "先行スパン1": s1.iloc[-1], "先行スパン2": s2.iloc[-1]})
last["パラボリックSAR"] = ti.parabolic_sar(h, l).iloc[-1]
for k, vv in last.items(): print(f"{k:12s} {vv:12.3f}")
# 整合性チェック
assert abs(ti.sma(c5, 5).iloc[-1] - 12) < 1e-9
assert abs(ti.ema(pd.Series([10, 12, 11, 13.0]), 3).iloc[-1] - 12) < 1e-9
assert 0 <= ti.rsi(c).dropna().min() and ti.rsi(c).dropna().max() <= 100
assert abs(last["MACD"] - last["MACDシグナル"] - last["ヒストグラム"]) < 1e-9
print("checks ok")
# pandas の ewm（adjust=False）との比較：初期値の違いは、時間とともに消える
print("EMA(12) ewmとの差", float(abs(c.ewm(span=12, adjust=False).mean().iloc[-1] - ti.ema(c, 12).iloc[-1])))
print("ピボット", {k: round(float(x), 3) for k, x in ti.pivot(105.0, 100.0, 103.0).items()})
print("フィボナッチ", {r: round(x, 2) for r, x in ti.fib_retracement(120, 100).items()})
