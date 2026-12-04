"""JSON content for the pages the lab edits at admin.beanalogue.com.

`data/team.json`, `data/projects.json` and `data/story.json` are the source of
truth for the Team Member, Projects and Our Story pages. The admin page writes
them; this module turns them back into the dictionaries the templates expect.

Both languages live in one record (name_en / name_ko, text_en / text_ko, ...),
so an entry can never exist in only one language. Keep this shape in step with
`functions/_lib/content.js` in the admin project.
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


@lru_cache(maxsize=None)
def _data(name: str) -> dict:
    return json.loads((DATA_DIR / name).read_text(encoding="utf-8"))


def team() -> dict:
    d = _data("team.json")
    out: dict = {}
    for lang in ("en", "ko"):
        groups = []
        for g in d["groups"]:
            members = []
            for m in g["members"]:
                if m.get("hidden"):
                    continue
                member = {
                    "name": m[f"name_{lang}"],
                    "role": m[f"role_{lang}"],
                    "period": m[f"period_{lang}"],
                    "note": m.get("note", ""),
                    "image": m["image"],
                }
                if lang == "ko":
                    member["name_en"] = m.get("name_en", "")
                members.append(member)
            groups.append((g[lang], members))

        alumni = []
        for a in d["alumni"]:
            row = {
                "name": a[f"name_{lang}"],
                "role": a[f"role_{lang}"],
                "period": a[f"period_{lang}"],
                "image": a["image"],
            }
            if lang == "ko":
                row["name_en"] = a.get("name_en", "")
            alumni.append(row)

        photos = [
            {"date": p["date"], "image": p["image"], "caption": p[f"caption_{lang}"]}
            for p in d["photos"]
        ]
        out[lang] = {**d["meta"][lang], "groups": groups, "alumni": alumni, "photos": photos}
    return out


def projects() -> dict:
    d = _data("projects.json")
    out: dict = {}
    for lang in ("en", "ko"):
        items = []
        for it in d["items"]:
            item = {
                "slug": it["slug"],
                "status": it["status"],
                "title": it[f"title_{lang}"],
                "period": it[f"period_{lang}"],
                "funder": it[f"funder_{lang}"],
                "image": it["image"],
                "overview": it[f"overview_{lang}"],
                "innovation": it[f"innovation_{lang}"],
            }
            short = it.get(f"short_title_{lang}")
            if short:
                item["short_title"] = short
            items.append(item)
        out[lang] = {**d["meta"][lang], "items": items}
    return out


def story(lang: str) -> dict:
    d = _data("story.json")
    years = []
    for y in d["years"]:
        items = []
        for e in y["items"]:
            if e.get("hidden"):
                continue
            entry = {
                "month": e["month"],
                "text": e[f"text_{lang}"],
                "awarded": bool(e.get("awarded")),
                "images": list(e.get("images") or []),
            }
            title = e.get(f"title_{lang}")
            if title:
                entry["title"] = title
            items.append(entry)
        if items:
            years.append({"year": y["year"], "items": items})

    return {
        **d["meta"][lang],
        "hero_image": d.get("hero_image"),
        "hero_caption": d.get(f"hero_caption_{lang}", ""),
        "years": years,
    }
