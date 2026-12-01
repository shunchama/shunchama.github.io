"""すべてのデモを実行して、結果を表示する。"""
import itertools

import pandas as pd

import strategies as st
from backtest import backtest, stats
from data import load_usdjpy
from paper import run_paper

pd.set_option("display.width", 160)
close = load_usdjpy()
print(f"データ：ドル円 {close.index[0].date()} 〜 {close.index[-1].date()}（{len(close):,}日）")
print(f"最初 {close.iloc[0]:.2f}円 → 最後 {close.iloc[-1]:.2f}円\n")


def table(rows):
    df = pd.DataFrame(rows).T
    fmt = {"最終倍率": "{:.2f}", "年率": "{:.1%}", "年率変動": "{:.1%}", "シャープ": "{:.2f}", "最大下落": "{:.1%}", "売買回数": "{:d}"}
    out = df.copy()
    for k, f in fmt.items():
        out[k] = df[k].map(lambda v, f=f, k=k: f.format(int(v) if k == "売買回数" else v))
    return out


# ---------- A. 戦略の比較（全期間、コストあり／なし） ----------
rules = {
    "買い持ち": st.buy_and_hold(close),
    "移動平均の交差(20/100)": st.sma_cross(close, 20, 100),
    "ブレイクアウト(55/20)": st.breakout(close, 55, 20),
    "RSI逆張り(14, 30/70)": st.rsi_reversion(close),
    "zスコア逆張り(20, 2σ)": st.zscore_reversion(close),
    "モメンタム(250日)": st.momentum(close),
}
for cost in (0.0, 0.0002):
    print(f"=== A. 全期間の成績（売買コスト {cost:.2%}／回） ===")
    print(table({k: stats(backtest(close, v, cost)) for k, v in rules.items()}), "\n")

# ---------- B. 期間ごとの違い ----------
print("=== B. 期間別の最終倍率（コスト0.02%）：同じルールでも期間で結果が変わる ===")
periods = [("1971-1989", "1971", "1989"), ("1990-1999", "1990", "1999"), ("2000-2009", "2000", "2009"), ("2010-2026", "2010", "2026")]
rows = {}
for name, pos in rules.items():
    row = {}
    for label, a, b in periods:
        sub = backtest(close.loc[a:b], pos.loc[a:b], 0.0002)
        row[label] = f"{sub['equity'].iloc[-1]:.2f}"
    rows[name] = row
print(pd.DataFrame(rows).T, "\n")

# ---------- C. 過剰最適化の実験 ----------
print("=== C. 過剰最適化：1971-1999で最良のパラメーターを選び、2000-2026で試す ===")
fasts, slows = [5, 10, 20, 30, 50], [50, 100, 150, 200, 250]
train, test = slice("1971", "1999"), slice("2000", "2026")
res = []
for f, s in itertools.product(fasts, slows):
    pos = st.sma_cross(close, f, s)
    tr = stats(backtest(close.loc[train], pos.loc[train], 0.0002))
    te = stats(backtest(close.loc[test], pos.loc[test], 0.0002))
    res.append({"fast": f, "slow": s, "学習期間シャープ": tr["シャープ"], "検証期間シャープ": te["シャープ"]})
res = pd.DataFrame(res)
best = res.loc[res["学習期間シャープ"].idxmax()]
print(res.round(2).to_string(index=False))
print(f"\n学習期間で最良：fast={int(best.fast)}, slow={int(best.slow)}  "
      f"学習 {best['学習期間シャープ']:.2f} → 検証 {best['検証期間シャープ']:.2f}")
print(f"全25通りの検証期間シャープ：平均 {res['検証期間シャープ'].mean():.2f}, 中央値 {res['検証期間シャープ'].median():.2f}")
print(f"学習と検証のシャープの順位相関：{res['学習期間シャープ'].rank().corr(res['検証期間シャープ'].rank()):.2f}\n")

# ---------- D. ペーパートレード（実運用と同じ形のループ）と、バックテストの一致確認 ----------
print("=== D. ペーパートレード：2016年以降を1日ずつ流す（移動平均の交差 20/100） ===")
recent = close.loc["2016":]
equity, log = run_paper(recent, lambda h: st.sma_cross(h, 20, 100), warmup=300, window=600, max_dd_stop=1.0)
pos = st.sma_cross(recent, 20, 100).copy()
pos.iloc[:300] = 0.0                                    # ウォームアップ中は売買しない（ペーパー側と同じ）
bt = backtest(recent, pos, 0.0002)
print(f"ペーパートレードの最終資産：{equity.iloc[-1]:,.0f}円（元手 1,000,000円）→ 倍率 {equity.iloc[-1] / 1_000_000:.4f}")
print(f"ベクトル化バックテストの倍率：{bt['equity'].iloc[-1]:.4f}  （ほぼ一致すれば、実装が整合している）")
print("売買ログ（先頭5件）：")
for t, kind, price, eq in log[:5]:
    print(f"  {t.date()} {kind:4s} 価格 {price:.2f}  資産 {eq:,.0f}")
print(f"売買ログの件数：{len(log)}")
dd_equity, dd_log = run_paper(recent, lambda h: st.sma_cross(h, 20, 100), warmup=300, window=600, max_dd_stop=0.10)
stops = [x for x in dd_log if x[1] == "STOP"]
print(f"\n最大下落10%でキルスイッチを入れた場合：停止 {'あり ' + str(stops[0][0].date()) if stops else 'なし'}、"
      f"最終倍率 {dd_equity.iloc[-1] / 1_000_000:.4f}")

# ---------- E. 約定のタイミングと売買コストの感度 ----------
print("\n=== E. 約定のタイミング（当日／翌日）と売買コストの感度（最終倍率・シャープ） ===")
rows = {}
for name in ["移動平均の交差(20/100)", "ブレイクアウト(55/20)", "モメンタム(250日)"]:
    pos = rules[name]
    row = {}
    for label, delay, cost in [("当日約定・0.02%", 0, 0.0002), ("翌日約定・0.02%", 1, 0.0002), ("翌日約定・0.10%", 1, 0.0010)]:
        s = stats(backtest(close, pos, cost, delay))
        row[label] = f"{s['最終倍率']:.2f}倍 (SR {s['シャープ']:.2f})"
    rows[name] = row
print(pd.DataFrame(rows).T)

