#!/usr/bin/env python3
"""Rebuild data/blog.json from the Naver blog RSS feed.

Source
  · Naver blog RSS   https://rss.blog.naver.com/beanalogue.xml  (latest 50 posts)

What it keeps
  Only posts whose category belongs to ``WATCH`` — the ones that belong on
  Our Story: conference talks, press coverage, columns and society notices.
  Everything else (papers, sleep/obesity notes, music) stays off the site.

Two things the site needs from a blog post
  · title, category, date, link, short summary, thumbnail  (from RSS)
  · every image inside the post                            (optional, --deep)

``--deep`` re-opens each post's page, because the RSS description carries only
the first image. Our Story wants the photo of the professor presenting, which
is usually the third or later image, so the curation list needs the full set.

``--pending`` compares data/blog.json with _src/content/story_blog.json and
prints the posts that are on the site's watch list but not yet curated — the
queue 스파크 reviews after a new post appears (a post with no site/venue photo
is held here and asked about, never published half-done).

Outputs
  data/blog.json                 raw feed rows for the watched categories
  --pending                      curation queue report on stdout
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

FEED = "https://rss.blog.naver.com/beanalogue.xml"
POST_URL = ("https://blog.naver.com/PostView.naver?blogId=beanalogue&logNo={log_no}"
            "&categoryNo={category_no}&parentCategoryNo=&from=thumbnailList"
            "&widgetTypeCall=true&directAccess=true")
UA = {"User-Agent": "Mozilla/5.0 (compatible; SRLab-blog-sync/1.0)"}

# RSS category label -> kind used by the site
WATCH = {
    "○발표": "presentation",
    "○언론": "press",
    "○칼럼": "column",
    "대한한의학회": "academic",
    "한방신경정신과학회": "academic",
    "한국명상학회": "academic",
}

CURATION = "_src/content/story_blog.json"


def fetch(url: str, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


TAG = re.compile(r"</?(?:img|br|b|i|u|span|font|em|strong|p|div|a|blockquote)\b[^>]*>", re.I)


def clean(text: str) -> str:
    text = TAG.sub(" ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def clean_title(text: str) -> str:
    """Titles use CDATA and may carry a subtitle in angle brackets.

    Only real HTML tags are removed, so ``2026.12.03. 한국한의약진흥원 <한의약-디지털
    융합 연구 사례>`` keeps its subtitle instead of losing it to the tag regex.
    """
    return re.sub(r"\s+", " ", TAG.sub(" ", text)).strip()


def parse_feed(xml_bytes: bytes) -> list[dict]:
    root = ET.fromstring(xml_bytes)
    channel = root.find("channel")
    posts = []
    for item in channel.findall("item") if channel is not None else []:
        category = (item.findtext("category") or "").strip()
        if category not in WATCH:
            continue
        link = (item.findtext("link") or "").strip()
        log_no = link.rstrip("/").split("/")[-1].split("?")[0]
        description = item.findtext("description") or ""
        images = re.findall(r'<img[^>]+src="([^"]+)"', description)
        published = (item.findtext("pubDate") or "").strip()
        try:
            # Naver sends "Tue, 08 Dec 2026 23:29:37 +0900"; keep the offset.
            stamp = parsedate_to_datetime(published).astimezone()
        except (TypeError, ValueError):
            stamp = None
        posts.append({
            "id": log_no,
            "kind": WATCH[category],
            "category": category,
            "title": clean_title(item.findtext("title") or ""),
            "published": stamp.strftime("%Y-%m-%d %H:%M") if stamp else published,
            "url": f"https://blog.naver.com/beanalogue/{log_no}",
            "summary": clean(description)[:300],
            "thumb": images[0].split("?")[0] if images else "",
            "images": [i.split("?")[0] for i in images],
        })
    posts.sort(key=lambda p: p["published"], reverse=True)
    return posts


def post_images(log_no: str, category: str = "") -> list[str]:
    """Every content image of one post, in page order."""
    page = fetch(POST_URL.format(log_no=log_no, category_no=category)).decode(
        "utf-8", "replace")
    start = page.find("se-main-container")
    if start < 0:
        start = page.find("postViewArea")
    body = page[max(0, start - 3000):] if start >= 0 else page
    found = re.findall(r'<img[^>]+src="(https://postfiles\.pstatic\.net/[^"]+)"', body)
    out: list[str] = []
    for url in found:
        url = url.split("?")[0]
        if url not in out:
            out.append(url)
    return out


def write_if_changed(path: Path, payload: str) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        try:
            old, new = json.loads(path.read_text(encoding="utf-8")), json.loads(payload)
            old.pop("updated", None)
            new.pop("updated", None)
            if old == new:
                return False
        except (ValueError, AttributeError):
            pass
    path.write_text(payload, encoding="utf-8")
    return True


def pending(posts: list[dict], curation_path: Path) -> list[dict]:
    known = set()
    if curation_path.exists():
        data = json.loads(curation_path.read_text(encoding="utf-8"))
        known = {e["id"] for e in data.get("entries", [])}
        known |= {e["id"] for e in data.get("pending", [])}
    return [p for p in posts if p["id"] not in known]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", action="store_true", help="write data/blog.json")
    ap.add_argument("--deep", action="store_true",
                    help="also open each post and store every image inside it")
    ap.add_argument("--pending", action="store_true",
                    help="list watched posts that are not curated yet")
    ap.add_argument("--root", default=".", help="repository root")
    args = ap.parse_args()
    root = Path(args.root).resolve()

    try:
        posts = parse_feed(fetch(FEED))
    except Exception as exc:  # keep the previous JSON rather than emptying the page
        print(f"feed fetch failed: {exc}", file=sys.stderr)
        return 1
    print(f"watched posts in feed: {len(posts)}")

    if args.deep:
        for post in posts:
            try:
                images = post_images(post["id"], "")
                if len(images) > len(post["images"]):
                    post["images"] = images
                print(f"  {post['id']}  images={len(post['images'])}")
            except Exception as exc:
                print(f"  {post['id']}  image scan failed: {exc}", file=sys.stderr)

    if args.site:
        stamp = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M")
        payload = json.dumps({
            "updated": stamp,
            "feed": FEED,
            "watch": sorted(WATCH),
            "posts": posts,
        }, ensure_ascii=False, separators=(",", ":"))
        changed = write_if_changed(root / "data" / "blog.json", payload)
        print("changed: data/blog.json" if changed else "changed: nothing")

    if args.pending:
        rows = pending(posts, root / CURATION)
        talks = [p for p in rows if p["kind"] == "presentation"]
        other = [p for p in rows if p["kind"] != "presentation"]
        print(f"\nOur Story curation queue (presentation): {len(talks)} post(s)")
        for p in talks:
            print(f"  {p['published'][:10]}  {p['title'][:70]}")
            print(f"      images={len(p['images'])}  {p['url']}")
        if talks:
            print("\nPhoto of the professor presenting? Attach one before publishing;"
                  " if there is none, ask — never fill the slot with a slide or poster.")
            print("Run with --deep to list every image inside a post before deciding.")
        if other:
            print(f"\nNot on the timeline by default ({len(other)}: press/column/academic):"
                  " they carry article or journal scans, not talk photos.")
            for p in other:
                print(f"  {p['published'][:10]}  {p['category']:<8}  {p['title'][:60]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
