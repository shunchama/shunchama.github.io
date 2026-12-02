"""日本のGDP：ドル建て実額、円建て（推計）、1ドル100円換算、実質成長率（推計）を計算する。

データ（すべて、公開データセットを datasets/ から取得）：
  - gdp.csv            世界銀行の名目GDP（現在の米ドル）
  - daily.csv          FRB H.10 の円ドル為替（日次）。1970年までは固定相場（1ドル＝360円）
  - inflation-gdp.csv  世界銀行のGDPデフレーター上昇率（%）
計算：
  円建て名目GDP（兆円） ≒ ドル建て名目GDP（兆ドル） × その年の平均為替（円/ドル）
  1ドル100円換算GDP（兆ドル） ＝ 円建て名目GDP（兆円） ÷ 100
  実質成長率（推計）  ＝ (1＋円建て名目成長率) ÷ (1＋GDPデフレーター上昇率) − 1
注意：為替の平均の取り方・統計の改定で、内閣府の公表値とは少し違う（推計）。
"""
import pathlib, urllib.request
import pandas as pd

BASE = "https://raw.githubusercontent.com/datasets/"
FILES = {"gdp.csv": "gdp/main/data/gdp.csv", "daily.csv": "exchange-rates/main/data/daily.csv",
         "inflation-gdp.csv": "inflation/main/data/inflation-gdp.csv"}
HERE = pathlib.Path(__file__).parent


def fetch():
    for name, path in FILES.items():
        p = HERE / name
        if not p.exists():
            urllib.request.urlretrieve(BASE + path, p)


def compute():
    fetch()
    gdp = pd.read_csv(HERE / "gdp.csv")
    jp = gdp[gdp["Country Code"] == "JPN"].set_index("Year")["Value"] / 1e12      # 兆ドル
    fx = pd.read_csv(HERE / "daily.csv", parse_dates=["Date"])
    fx = fx[fx["Country"] == "Japan"].copy()
    fx["v"] = pd.to_numeric(fx["Exchange rate"], errors="coerce")
    avg = fx.dropna(subset=["v"]).groupby(fx["Date"].dt.year)["v"].mean()
    avg = avg.reindex(range(1960, int(jp.index.max()) + 1))
    avg.loc[1960:1970] = 360.0                                                     # 固定相場
    infl = pd.read_csv(HERE / "inflation-gdp.csv")
    infl = infl[infl["Country Code"] == "JPN"].set_index("Year")["Inflation"]
    df = pd.DataFrame({"usd": jp, "fx": avg}).dropna()
    df["yen"] = df["usd"] * df["fx"]                                               # 兆円
    df["usd100"] = df["yen"] / 100                                                 # 1ドル100円換算（兆ドル）
    df["nominal_growth"] = df["yen"].pct_change() * 100
    df["deflator"] = infl
    df["real_growth"] = ((1 + df["nominal_growth"] / 100) / (1 + df["deflator"] / 100) - 1) * 100
    return df, gdp


if __name__ == "__main__":
    df, gdp = compute()
    print(df.loc[[1970, 1980, 1990, 1995, 2000, 2010, 2012, 2020, 2024, 2025]].round(2))
