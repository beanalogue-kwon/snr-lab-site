"""Our Story — curated timeline in `data/story.json`, plus the blog.

Curated entries live in `data/story.json` and are edited at
admin.beanalogue.com; an entry marked `"hidden": true` stays in the file but is
not rendered, and a year with no visible entry is left out. 2026 entries come
from the Naver blog (`story_blog.json`, `_src/sync_blog.py`) and are merged in
below, exactly as before.
"""
import json
from pathlib import Path

from ._jsoncontent import story as _story_data

EN = _story_data("en")
KO = _story_data("ko")

# ---------------------------------------------------------------- blog ----
BLOG_JSON = Path(__file__).resolve().parent / "story_blog.json"


def _blog_years(lang: str) -> list[dict]:
    """Timeline groups built from the curated blog entries, newest year first.

    A post lands here only after a human chose its photo; entries whose photo
    is still missing stay in ``pending`` and are never rendered.
    """
    if not BLOG_JSON.exists():
        return []
    data = json.loads(BLOG_JSON.read_text(encoding="utf-8"))
    groups: dict[str, list[dict]] = {}
    for entry in data.get("entries", []):
        if entry.get("state") != "live" or not entry.get("images"):
            continue
        item = {
            "month": entry["month"],
            "text": entry["text"][lang],
            "images": entry["images"],
            "url": entry.get("url", ""),
        }
        if entry.get("title", {}).get(lang):
            item["title"] = entry["title"][lang]
        groups.setdefault(entry["month"][:4], []).append(item)
    return [{"year": y, "items": rows} for y, rows in sorted(groups.items(), reverse=True)]


for _lang, _page in (("en", EN), ("ko", KO)):
    for _group in reversed(_blog_years(_lang)):
        _page["years"].insert(0, _group)
