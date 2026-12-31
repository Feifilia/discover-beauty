#!/usr/bin/env python3
"""Build comparison images: original anchor (left) vs Day 2 rebuild (right)."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output"
ANCHOR = ROOT.parent / "discover-beauty-visual-system" / "reference" / "original-neutral-sixpage.png"
FONT = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"

BOXES = {
    "p1": (0, 0, 423, 635),
    "p2": (431, 0, 833, 635),
    "p3": (842, 0, 1254, 635),
    "p4": (0, 642, 423, 1254),
    "p5": (431, 642, 833, 1254),
    "p6": (842, 642, 1254, 1254),
}
PAGE_FILES = {
    "p1": "01-cover",
    "p2": "02-discovery",
    "p3": "03-poem",
    "p4": "04-color-collection",
}


def main() -> int:
    anchor = Image.open(ANCHOR).convert("RGB")
    day2 = Image.open(OUT / "day-02-fluorescent-coast.png").convert("RGB")

    # full sheet comparison
    gap = 24
    W = 1254
    sheet = Image.new("RGB", (W * 2 + gap * 3, 1254 + 90), (247, 245, 242))
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(FONT, 26)
    sheet.paste(anchor, (gap, 70))
    sheet.paste(day2, (gap * 2 + W, 70))
    d.text((gap, 24), "原版锚点 · 2026-12-31（ChatGPT 生成）", font=f, fill=(40, 40, 40))
    d.text((gap * 2 + W, 24), "Day 2 复刻尝试 · 2027-01-02 荧光海岸（本版重建）", font=f, fill=(40, 40, 40))
    sheet.save(OUT / "compare-anchor-vs-day02.png", optimize=True)

    # per-page comparisons (anchor page, Day 2 page)
    for key, name in PAGE_FILES.items():
        a = anchor.crop(BOXES[key])
        m = Image.open(OUT / "pages" / f"{name}.png").convert("RGB")
        s = Image.new("RGB", (a.width + m.width + 30, max(a.height, m.height) + 14), (246, 244, 240))
        s.paste(a, (0, 7))
        s.paste(m, (a.width + 30, 7))
        s.save(OUT / f"compare-{key}.png", optimize=True)

    print("wrote comparison images")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
