#!/usr/bin/env python3
"""Normalise the generated Our Research Areas icons into one consistent set.

Each source image comes back from the generator with an arbitrary margin and
optical size. This script whitens the near-white background, trims to the drawn
content, then places it at a fixed fraction of a square canvas so all six icons
share the same optical weight in the layout.

usage: python3 normalize_area_icons.py OUTDIR file1.png:name file2.png:name ...
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

CANVAS = 512
FILL = 0.76          # drawn content occupies this fraction of the canvas
WHITE_CUT = 242      # pixels at or above this are treated as paper white
BBOX_CUT = 236       # pixels below this bound the drawn content
PAD = 2              # extra px around the trimmed content before scaling


def normalize(src: Path, dst: Path) -> None:
    im = Image.open(src).convert("RGB")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if r >= WHITE_CUT and g >= WHITE_CUT and b >= WHITE_CUT:
                px[x, y] = (255, 255, 255)

    gray = im.convert("L")
    mask = gray.point(lambda v: 255 if v < BBOX_CUT else 0)
    box = mask.getbbox()
    if box is None:
        raise SystemExit(f"empty image: {src}")
    l, t, r, b = box
    l, t = max(0, l - PAD), max(0, t - PAD)
    r, b = min(w, r + PAD), min(h, b + PAD)
    content = im.crop((l, t, r, b))

    cw, ch = content.size
    scale = (CANVAS * FILL) / max(cw, ch)
    content = content.resize((max(1, round(cw * scale)), max(1, round(ch * scale))), Image.LANCZOS)

    canvas = Image.new("RGB", (CANVAS, CANVAS), (255, 255, 255))
    canvas.paste(content, ((CANVAS - content.width) // 2, (CANVAS - content.height) // 2))
    dst.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dst, "PNG", optimize=True)
    print(f"{src.name} -> {dst}  content {cw}x{ch}  fill {content.width}x{content.height}")


def main() -> None:
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    out = Path(sys.argv[1])
    for spec in sys.argv[2:]:
        src, _, name = spec.partition(":")
        normalize(Path(src), out / (name or Path(src).stem + ".png"))


if __name__ == "__main__":
    main()
