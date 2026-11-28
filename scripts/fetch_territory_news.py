#!/usr/bin/env python3
"""領海侵入・領空侵犯などの関連ニュースをRSSから収集し、_data/territory_news.json に保存する。

記事本文は保存せず、見出し・リンク・媒体名・日時のみを扱う。
RSSの解析・重複除外・保存の処理は fetch_cn_news.py を再利用し、
フィード一覧・キーワード・カテゴリだけを差し替えている。
標準ライブラリのみで動作する。
"""
import json
import re
import sys
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fetch_cn_news as base  # noqa: E402


def google_news(query, hint=None):
    q = urllib.parse.quote(f"{query} when:2d")
    return {
        "name": "Google ニュース",
        "url": f"https://news.google.com/rss/search?q={q}&hl=ja&gl=JP&ceid=JP:ja",
        "lang": "ja",
        "filter": False,  # 検索クエリで絞り込み済み
        "hint": hint,
        "google": True,
    }


# filter=True のフィードは、見出しに関連キーワードを含むものだけ採用する
FEEDS = [
    google_news("尖閣 領海侵入 OR 接続水域 中国海警", "領海・接続水域"),
    google_news("海上保安庁 領海 外国船 OR 中国公船 OR 海警局", "領海・接続水域"),
    google_news("領空侵犯 OR スクランブル OR 緊急発進 中国機 OR ロシア機", "領空・スクランブル"),
    google_news("防空識別圏 OR 領空 自衛隊 中国 OR ロシア", "領空・スクランブル"),
    {"name": "NHK（社会）", "url": "https://www3.nhk.or.jp/rss/news/cat1.xml", "lang": "ja", "filter": True},
    {"name": "NHK（政治）", "url": "https://www3.nhk.or.jp/rss/news/cat4.xml", "lang": "ja", "filter": True},
    {"name": "NHK（国際）", "url": "https://www3.nhk.or.jp/rss/news/cat6.xml", "lang": "ja", "filter": True},
    {"name": "Yahoo!ニュース（国内）", "url": "https://news.yahoo.co.jp/rss/topics/domestic.xml", "lang": "ja", "filter": True},
]

TERRITORY_RE = re.compile(
    r"領海|領空|接続水域|尖閣|スクランブル|緊急発進|防空識別圏|海警|公船|"
    r"領海侵入|領空侵犯|排他的経済水域|EEZ|竹島|北方領土",
    re.IGNORECASE,
)

# 上から順に判定し、最初に一致したカテゴリを採用する
CATEGORY_RULES = [
    ("領空・スクランブル", re.compile(r"領空|スクランブル|緊急発進|防空識別圏|戦闘機|爆撃機|航空機|中国機|ロシア機")),
    ("領海・接続水域", re.compile(r"領海|接続水域|尖閣|海警|公船|海上保安庁|排他的経済水域|EEZ")),
    ("領土問題", re.compile(r"竹島|北方領土")),
]

# 基本モジュールの設定を差し替える（解析・保存の処理は共通）
base.FEEDS = FEEDS
base.CHINA_RE = TERRITORY_RE
base.CATEGORY_RULES = CATEGORY_RULES
base.DEFAULT_CATEGORY = "その他（領土・安全保障）"
base.OUTPUT = Path(__file__).resolve().parent.parent / "_data" / "territory_news.json"
base.USER_AGENT = "Mozilla/5.0 (compatible; my-portal-news-bot)"

COUNT_RETENTION_DAYS = 400  # 日ごとの件数は、記事（14日分）より長く保持する


def read_counts():
    try:
        return json.loads(base.OUTPUT.read_text(encoding="utf-8")).get("counts", {})
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def update_counts(previous):
    """収集した見出しの数を、日付×カテゴリで集計し、過去分と合わせて保存する。

    記事は14日分しか保持しないため、日ごとの件数は別に累積する。
    保持期間の境界で記事が欠けて件数が減らないよう、過去の値との max を採用する。
    """
    try:
        data = json.loads(base.OUTPUT.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return
    fresh = {}
    for item in data.get("items", []):
        day, cat = item["published"][:10], item["category"]
        fresh.setdefault(day, {})
        fresh[day][cat] = fresh[day].get(cat, 0) + 1

    counts = {day: dict(cats) for day, cats in previous.items()}
    for day, cats in fresh.items():
        merged = counts.setdefault(day, {})
        for cat, n in cats.items():
            merged[cat] = max(merged.get(cat, 0), n)

    jst = timezone(timedelta(hours=9))
    cutoff = (datetime.now(jst) - timedelta(days=COUNT_RETENTION_DAYS)).strftime("%Y-%m-%d")
    counts = {day: counts[day] for day in sorted(counts) if day >= cutoff}

    if data.get("counts") == counts:
        return
    data["counts"] = counts
    base.OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"updated counts for {len(counts)} days")


if __name__ == "__main__":
    previous_counts = read_counts()
    base.main()
    update_counts(previous_counts)
