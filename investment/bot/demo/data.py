"""データ取得：ドル円の日次レート（FRB H.10、datasets/exchange-rates）。

注意：このデータは「終値」ではなく、FRB（米連邦準備制度）が公表する
**ニューヨークの正午の買い相場（noon buying rate）**です。売値・買値（ビッド／アスク）の
区別はなく、1日に1つの値しかありません。以降のコードでは、変数名を close としていますが、
実際の意味は「その日の公表レート」です。
"""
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
