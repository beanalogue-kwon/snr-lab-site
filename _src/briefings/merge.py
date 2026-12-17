#!/usr/bin/env python3
"""Merge newly collected entries into data/briefings.json.

The collection step (a scheduled run that calls `bin/modu adot` / `ieum`) writes
the new entries it verified to a small JSON file, then calls this script:

    python3 _src/briefings/merge.py new-items.json            # merge + write
    python3 _src/briefings/merge.py new-items.json --dry-run  # report only

Input shape: a list of entries, or {"items": [...]} — each entry needs

    id, date (YYYY-MM-DD), cat (mental|digital|policy), source, url,
    title {ko,en}, summary {ko,en}, points {ko:[3], en:[3]}

Rules kept by this script, so a bad collection cannot reach the live board:
  * an entry without a public http(s) url, a real date, a source and three
    key points is rejected (nothing is invented to fill a gap);
  * entries are de-duplicated by id and by url, newest wins;
  * the file is sorted by date (newest first) and `updated` is set to today;
  * the board shows 10 per page, so nothing else needs touching here.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "briefings.json"
CATS = ("mental", "digital", "policy")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def fail(msg: str) -> None:
    print(f"merge: {msg}", file=sys.stderr)
    raise SystemExit(1)


def check(item: dict, where: str) -> list[str]:
    problems = []
    for key in ("id", "date", "cat", "source", "url"):
        if not str(item.get(key) or "").strip():
            problems.append(f"{where}: missing {key}")
    if item.get("cat") and item["cat"] not in CATS:
        problems.append(f"{where}: cat must be one of {CATS}")
    if item.get("date") and not DATE_RE.match(str(item["date"])):
        problems.append(f"{where}: date must be YYYY-MM-DD")
    url = str(item.get("url") or "")
    if url and not re.match(r"^https?://", url):
        problems.append(f"{where}: url must be http(s)")
    for lang in ("ko", "en"):
        for field in ("title", "summary"):
            if not str((item.get(field) or {}).get(lang) or "").strip():
                problems.append(f"{where}: missing {field}.{lang}")
        points = (item.get("points") or {}).get(lang)
        if not isinstance(points, list) or len(points) != 3:
            problems.append(f"{where}: points.{lang} needs exactly 3 lines")
    return problems


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("incoming", help="JSON file with the new entries")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--data", default=str(DATA), help="target briefings.json")
    args = ap.parse_args()

    target = Path(args.data)
    incoming = json.loads(Path(args.incoming).read_text(encoding="utf-8"))
    rows = incoming.get("items") if isinstance(incoming, dict) else incoming
    if not isinstance(rows, list) or not rows:
        fail("no entries in the incoming file")

    problems = []
    for i, item in enumerate(rows):
        problems += check(item, f"item {i + 1} ({item.get('id', '?')})")
    if problems:
        print("merge: rejected, nothing written:", file=sys.stderr)
        for p in problems:
            print("  - " + p, file=sys.stderr)
        raise SystemExit(1)

    current = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {}
    merged = list(current.get("items") or [])
    seen_ids = {x["id"] for x in merged}
    seen_urls = {x["url"] for x in merged}
    added, replaced = [], []
    for item in rows:
        if item["id"] in seen_ids or item["url"] in seen_urls:
            merged = [x for x in merged if x["id"] != item["id"] and x["url"] != item["url"]]
            replaced.append(item["id"])
        else:
            added.append(item["id"])
        seen_ids.add(item["id"])
        seen_urls.add(item["url"])
        merged.append(item)

    merged.sort(key=lambda x: (x["date"], x["id"]), reverse=True)
    payload = {
        **current,
        "updated": date.today().isoformat(),
        "count": len(merged),
        "items": merged,
    }

    print(f"added {len(added)}, replaced {len(replaced)}, total {len(merged)}")
    if added:
        print("  added:    " + ", ".join(added))
    if replaced:
        print("  replaced: " + ", ".join(replaced))
    if args.dry_run:
        print("dry run — nothing written")
        return
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {target}")


if __name__ == "__main__":
    main()
