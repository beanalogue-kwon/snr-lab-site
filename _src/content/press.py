"""Press & Media and Columns — 2026 coverage and the professor's own writing.

Kept out of `data/story.json` and `story_blog.json` on purpose: those two are
written by admin.beanalogue.com (and by `_src/sync_blog.py`), and neither knows
about press rows. This file reads `press_2026.json`, which is edited by hand
from the Naver blog's ○언론 / ○칼럼 posts.

The five <시니어 한의(韓醫) 리포트> pieces are filed under Columns with the rest
of the professor's own writing, as confirmed on 2026-12-04.
"""
import json
from datetime import date
from pathlib import Path

DATA = json.loads(
    (Path(__file__).resolve().parent / "press_2026.json").read_text(encoding="utf-8")
)

LABELS = {
    "en": {
        "eyebrow": "In the media",
        "heading": "Press and columns",
        "lede": "Where the lab's work has been reported — newspapers, radio and "
        "television — and the columns Prof Kwon writes himself.",
        "tab_press": "Press & Media",
        "tab_columns": "Columns",
        "kind": {"article": "Article", "radio": "Radio", "tv": "TV"},
        "parts": "{n} parts",
        "one_part": "1 part",
        "no_link": "No archive link",
        "open_link": "Read the piece",
        "blog": "Blog post",
    },
    "ko": {
        "eyebrow": "언론·기고",
        "heading": "언론 보도와 칼럼",
        "lede": "연구실의 연구가 신문·라디오·방송에 소개된 기록과, 권찬영 교수가 직접 쓴 연재 칼럼입니다.",
        "tab_press": "언론 보도",
        "tab_columns": "칼럼",
        "kind": {"article": "기사", "radio": "라디오", "tv": "TV"},
        "parts": "{n}편",
        "one_part": "1편",
        "no_link": "원문 링크 없음",
        "open_link": "원문 보기",
        "blog": "블로그 글",
    },
}


def _circled(n: int) -> str:
    """① for 1 … ⑳ for 20; anything else stays a plain number."""
    return chr(0x245F + n) if 1 <= n <= 20 else str(n)


def _row(item: dict, labels: dict, lang: str) -> dict:
    d = date.fromisoformat(item["date"])
    title = item["title"][lang]
    row = {
        "date": item["date"],
        "date_label": d.strftime("%Y.%m.%d"),
        "outlet": item["outlet"][lang],
        "outlet_domain": item["outlet"].get("domain", ""),
        "title": title,
        "url": item.get("url", ""),
        "blog_url": item.get("blog_url", ""),
    }
    kind = labels["kind"].get(item.get("kind", ""))
    if kind:
        row["kind_label"] = kind
    series = item.get("series") or {}
    if series.get("no"):
        part = _circled(int(series["no"]))
        # some pieces are titled only by the series and their part number, which
        # already shows in the title — no second marker then
        if part not in title:
            row["part_label"] = part
    return row


def _for(lang: str) -> dict:
    labels = LABELS[lang]
    press = sorted(DATA["press"], key=lambda i: i["date"], reverse=True)

    series: dict[tuple, list] = {}
    for item in DATA["columns"]:
        key = (item["series"]["en" if lang == "en" else "ko"],
               item["outlet"]["en" if lang == "en" else "ko"])
        series.setdefault(key, []).append(item)

    groups = []
    for (name, outlet), items in series.items():
        items.sort(key=lambda i: i["date"], reverse=True)
        n = len(items)
        groups.append({
            "name": name,
            "outlet": outlet,
            "count_label": labels["one_part"] if n == 1 else labels["parts"].format(n=n),
            "latest": items[0]["date"],
            "items": [_row(i, labels, lang) for i in items],
        })
    groups.sort(key=lambda g: g["latest"], reverse=True)

    return {
        **{k: labels[k] for k in ("eyebrow", "heading", "lede", "tab_press",
                                  "tab_columns", "no_link", "open_link", "blog")},
        "press_count": len(press),
        "column_count": sum(len(g["items"]) for g in groups),
        "press": [_row(i, labels, lang) for i in press],
        "columns": groups,
    }


EN = _for("en")
KO = _for("ko")
