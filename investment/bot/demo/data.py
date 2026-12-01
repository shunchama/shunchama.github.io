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
