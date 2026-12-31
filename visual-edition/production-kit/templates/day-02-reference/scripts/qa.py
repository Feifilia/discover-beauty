#!/usr/bin/env python3
"""Automated QA for the Day 2 rebuild: copy, dates, swatch pixels, dimensions.

Requires Pillow. Reads the week JSON from ../discover-beauty-visual-system.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
VS = ROOT.parent / "discover-beauty-visual-system"
HTML = (ROOT / "build" / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "build" / "styles.css").read_text(encoding="utf-8")
PLAIN = re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", HTML))
WEEK = json.loads((VS / "content" / "week-2027-01-01_2027-01-07.json").read_text(encoding="utf-8"))
DAY = [d for d in WEEK["days"] if d["date"] == "2027-01-02"][0]

errors: list[str] = []


def check(cond: bool, label: str) -> None:
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        errors.append(label)


# ---- copy matches week JSON ----
for field in ["what_title", "what_body", "caption_en", "cover_line", "color_title", "color_body"]:
    check(re.sub(r"\s+", "", DAY[field]) in PLAIN, f"HTML contains {field}: {DAY[field][:24]}")
for item in DAY["where_items"]:
    check(item in HTML, f"HTML contains where item: {item}")
for item in DAY["feeling"]:
    check(item in HTML, f"HTML contains feeling: {item}")
for line in DAY["poem_lines"]:
    check(line in HTML, f"HTML contains poem line: {line}")
check("not the sky." in HTML and "Some light rises from the water," in HTML, "caption two lines intact")

# ---- dates ----
for token in ["01/02", "JANUARY 2, 2027", "· 01/02"]:
    check(token in HTML, f"HTML date token: {token}")
check("001" not in HTML, "no 001 in HTML")
check("DECEMBER 31" not in HTML and "01.01" not in HTML, "no previous-day date in pages 01-04 HTML")
check("COMMUNITY · 01.02" not in HTML, "p5 date comes from the dated anchor image, not HTML")
check("cover-serial" not in HTML and "serial-digits" not in HTML, "cover serial (001 —) removed from cover")
check("01.02" not in HTML, "no dot-token 01.02 anywhere in HTML")

# ---- fixed copy ----
for fixed in ["大自然的调色盘，", "每天都有新的颜色。", "NATURE", "SCIENCE", "ART", "LIFE", "WHAT IS IT?", "WHEN &amp; WHERE", "THE FEELING"]:
    check(fixed in HTML, f"fixed label/copy: {fixed}")

# ---- swatches: CSS colors + rendered center pixels ----
swatches = DAY["color_swatches"]
check(len(swatches) == 4, "4 swatches in week JSON (anchor has 4 dots)")
for s in swatches:
    hexv = s["approx"].lower()
    check(hexv in CSS.lower(), f"CSS has swatch color {hexv} ({s['name']})")
page4 = Image.open(ROOT / "output" / "pages" / "04-color-collection.png").convert("RGB")
for s, cy in zip(swatches, [127, 180, 232, 285]):
    px = page4.getpixel((291, cy))
    want = tuple(int(s["approx"][i : i + 2], 16) for i in (1, 3, 5))
    check(all(abs(a - b) <= 2 for a, b in zip(px, want)), f"rendered swatch at y={cy}: {px} ~ {want}")

# ---- dimensions ----
full = Image.open(ROOT / "output" / "day-02-fluorescent-coast.png")
check(full.size == (1254, 1254), f"full sheet 1254x1254: {full.size}")
full2 = Image.open(ROOT / "output" / "day-02-fluorescent-coast@2x.png")
check(full2.size == (2508, 2508), f"2x sheet 2508x2508: {full2.size}")
expected = {
    "01-cover": (423, 635),
    "02-discovery": (402, 635),
    "03-poem": (412, 635),
    "04-color-collection": (423, 612),
    "05-shared-wonders": (402, 612),
    "06-brand-notes": (412, 612),
}
for name, size in expected.items():
    im = Image.open(ROOT / "output" / "pages" / f"{name}.png")
    check(im.size == size, f"page {name} size {im.size}")

# ---- text side margins on rebuilt pages (user feedback: don't let text touch page/image edge) ----
def ink_bbox(page: str, box: tuple[int, int, int, int], thr: int = 140, mode: str = "dark"):
    im = Image.open(ROOT / "output" / "pages" / f"{page}.png").convert("RGB")
    a = np.asarray(im).astype(int)
    x0, y0, x1, y1 = box
    lum = a[y0:y1, x0:x1].mean(axis=2)
    m = (lum < thr) if mode == "dark" else (lum > thr)
    ys, xs = np.where(m)
    if not len(xs):
        return None
    return int(xs.min()) + x0, int(ys.min()) + y0, int(xs.max()) + x0, int(ys.max()) + y0


p2 = ink_bbox("02-discovery", (245, 295, 402, 600), 120)
check(p2 is not None and p2[2] <= 380, f"p2 right column right margin >= 22px: bbox={p2}")
p2l = ink_bbox("02-discovery", (0, 300, 245, 600), 120)
check(p2l is not None and p2l[0] >= 20, f"p2 left column left margin >= 20px: bbox={p2l}")
p5h = ink_bbox("05-shared-wonders", (300, 0, 402, 50), 150)
check(p5h is not None and p5h[2] <= 380, f"p5 header right margin >= 22px: bbox={p5h}")
p4h = ink_bbox("04-color-collection", (0, 0, 423, 60), 150)
check(p4h is not None and p4h[0] >= 23 and p4h[2] <= 396, f"p4 header margins >= 24px: bbox={p4h}")
p2h = ink_bbox("02-discovery", (0, 0, 402, 50), 150)
check(p2h is not None and p2h[0] >= 23 and p2h[2] <= 380, f"p2 header margins >= 22px: bbox={p2h}")

# ---- page geometry in CSS (grid) ----
for frag in [
    ".p1{left:0;top:0;width:423px;height:635px",
    ".p2{left:431px;top:0;width:402px;height:635px",
    ".p3{left:842px;top:0;width:412px;height:635px",
    ".p4{left:0;top:642px;width:423px;height:612px",
    ".p5{left:431px;top:642px;width:402px;height:612px",
    ".p6{left:842px;top:642px;width:412px;height:612px",
]:
    check(frag in CSS, f"grid: {frag.split('{')[0]}")

# ---- sources present ----
for f in ["pexels-26794597.jpg", "pexels-17272605.jpg", "pexels-38943010.jpg", "pexels-26794598.jpg"]:
    check((ROOT / "assets" / "sources" / f).exists(), f"source present: {f}")
for f in ["cover.jpg", "p2-big.jpg", "p2-small.jpg", "p3.jpg", "p4-texture.jpg", "p5.png", "p6.png"]:
    check((ROOT / "assets" / "processed" / f).exists(), f"processed asset: {f}")

# ---- Brand Notes 06: original overlay text + new background (must differ from original) ----
import hashlib

orig_p6 = VS / "reference" / "original-neutral-sixpage.png"
if orig_p6.exists():
    from PIL import Image as _Image

    o = _Image.open(orig_p6).convert("RGB").crop((842, 642, 1254, 1254))
    n = _Image.open(ROOT / "assets" / "processed" / "p6.png").convert("RGB")
    check(n.size == o.size, f"p6 same size as original: {n.size}")
    check(hashlib.sha256(o.tobytes()).hexdigest() != hashlib.sha256(n.tobytes()).hexdigest(), "p6 background replaced (differs from original p6)")
    check((ROOT / "assets" / "processed" / "p6-background.jpg").exists(), "p6 background audit file exists")

print()
if errors:
    print(f"{len(errors)} FAILURES:")
    for e in errors:
        print(" -", e)
    raise SystemExit(1)
print("All QA checks passed.")
