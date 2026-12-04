#!/usr/bin/env python3
"""S&R Lab site builder.

Reads _src/ (templates, content, static, assets) and writes the deployable
static site to the repository root (Cloudflare Pages serves it as-is).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

import jinja2

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "_src"
OUT = ROOT

sys.path.insert(0, str(SRC))
import content  # noqa: E402

ASSET_DIRS = ("home", "projects", "professor-kwon", "our-story", "team-member", "researches")

# ---------------------------------------------------------------- assets ----
_asset_map: dict[str, dict[int, str]] = {}
for _page in ASSET_DIRS:
    d = SRC / "assets" / _page
    m: dict[int, str] = {}
    if d.is_dir():
        for f in sorted(d.iterdir()):
            stem = f.name.rsplit(".", 1)[0]
            if stem.isdigit():
                m[int(stem)] = f.name
    _asset_map[_page] = m


def _asset_versions() -> dict:
    """Short content hashes so a deploy is never served from a 4-hour cache."""
    out = {}
    for rel in ("css/site.css", "js/boot.js", "js/site.js", "sw.js"):
        f = SRC / "static" / rel if rel != "sw.js" else SRC / "static" / "sw.js"
        digest = hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.exists() else "0"
        out[rel.split("/")[-1].replace(".", "_")] = digest
    return out


def asset(page: str, n: int) -> str:
    """Site-relative URL of an archived Google Sites image."""
    name = _asset_map[page].get(n)
    if not name:
        raise KeyError(f"missing asset {page}/{n}")
    return f"/assets/{page}/{name}"


def has_asset(page: str, n: int) -> bool:
    return n in _asset_map[page]


# ---------------------------------------------------------------- build -----
def build() -> None:
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(str(SRC / "templates")),
        autoescape=True,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.globals["asset"] = asset
    env.globals["has_asset"] = has_asset
    env.globals["site"] = content.SITE
    env.globals["nav"] = content.NAV
    env.globals["build_year"] = datetime.now().year
    env.globals["v"] = _asset_versions()

    pages = content.PAGES

    # --- one output directory per page, per language -----------------------
    for p in pages:
        for lang in ("en", "ko"):
            ctx = dict(
                p=p,
                lang=lang,
                c=p[lang],
                t=content.UI[lang],
                other_lang="ko" if lang == "en" else "en",
                canonical=p["path"] if lang == "en" else "/ko" + p["path"],
            )
            html = env.get_template(p["template"]).render(**ctx)
            dest_dir = OUT / (ctx["canonical"].strip("/"))
            dest_dir.mkdir(parents=True, exist_ok=True)
            (dest_dir / "index.html").write_text(html, encoding="utf-8")

    # --- static ------------------------------------------------------------
    st = SRC / "static"
    for item in st.iterdir():
        if item.is_dir():
            continue
        if item.name == "manifest.webmanifest":
            continue
        shutil.copy2(item, OUT / item.name)
    for sub in ("css", "js", "icons"):
        d = st / sub
        if d.is_dir():
            shutil.copytree(d, OUT / sub, dirs_exist_ok=True)
    assert (SRC / "static" / "manifest.webmanifest").exists()
    shutil.copy2(SRC / "static" / "manifest.webmanifest", OUT / "manifest.webmanifest")

    # assets: copy originals + webp siblings
    for page in ASSET_DIRS:
        src = SRC / "assets" / page
        dst = OUT / "assets" / page
        if src.is_dir():
            shutil.copytree(src, dst, dirs_exist_ok=True)

    # --- generated files ---------------------------------------------------
    (OUT / "robots.txt").write_text(ROBOTS, encoding="utf-8")
    (OUT / "sitemap.xml").write_text(_sitemap(pages), encoding="utf-8")
    (OUT / "404.html").write_text(_render_404(env), encoding="utf-8")

    data_dir = OUT / "data"
    data_dir.mkdir(exist_ok=True)
    if not (data_dir / "videos.json").exists():
        (data_dir / "videos.json").write_text(
            json.dumps({"updated": None, "videos": []}, ensure_ascii=False, indent=1),
            encoding="utf-8",
        )
    if not (data_dir / "papers.json").exists():
        (data_dir / "papers.json").write_text(
            json.dumps({"updated": None, "stats": {}, "papers": []}, ensure_ascii=False, indent=1),
            encoding="utf-8",
        )

    print(f"built {len(pages) * 2} pages -> {OUT}")


ROBOTS = """User-agent: *
Allow: /
Disallow: /_src/
Disallow: /.github/

Sitemap: https://beanalogue.com/sitemap.xml
"""


def _sitemap(pages) -> str:
    today = datetime.now().strftime("%Y-%m-%d")
    rows = []
    for p in pages:
        en_path, ko_path = p["path"], "/ko" + p["path"]
        for loc, lang in ((en_path, "en"), (ko_path, "ko")):
            rows.append(
                "  <url>\n"
                f"    <loc>https://beanalogue.com{loc}</loc>\n"
                f"    <lastmod>{today}</lastmod>\n"
                f'    <xhtml:link rel="alternate" hreflang="{lang}" href="https://beanalogue.com{loc}"/>\n'
                f'    <xhtml:link rel="alternate" hreflang="{"ko" if lang == "en" else "en"}" '
                f'href="https://beanalogue.com{ko_path if lang == "en" else en_path}"/>\n'
                "  </url>"
            )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows)
        + "\n</urlset>\n"
    )


def _render_404(env) -> str:
    p = dict(title={"en": "Page not found", "ko": "페이지를 찾을 수 없습니다"},
             description={"en": "The page you asked for is not here.",
                          "ko": "요청하신 페이지가 없습니다."},
             path="/404", template="404.html")
    return env.get_template("404.html").render(
        p=p, lang="en", c=p, t=content.UI["en"], other_lang="ko", canonical="/404"
    )


if __name__ == "__main__":
    build()
