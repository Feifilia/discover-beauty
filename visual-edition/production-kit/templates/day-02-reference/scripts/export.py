#!/usr/bin/env python3
"""Export final Day 2 deliverables from output/raw-2x.png.

Run after scripts/render.js. Requires Pillow. Uses bundled Python if available:
  ~/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 scripts/export.py
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output"

# Page boxes at 1x (1254×1254 canvas). Measured from the original anchor layout.
BOXES = {
    "01-cover": (0, 0, 423, 635),
    "02-discovery": (431, 0, 833, 635),
    "03-poem": (842, 0, 1254, 635),
    "04-color-collection": (0, 642, 423, 1254),
    "05-shared-wonders": (431, 642, 833, 1254),
    "06-brand-notes": (842, 642, 1254, 1254),
}
# Pages 01–04 were rendered at 2x; 05/06 are the original anchor pages (1x) reused as-is.
HIGH_RES_PAGES = ["01-cover", "02-discovery", "03-poem", "04-color-collection"]


def main() -> int:
    raw = Image.open(OUT / "raw-2x.png").convert("RGB")
    assert raw.size == (2508, 2508), raw.size

    raw.save(OUT / "day-02-fluorescent-coast@2x.png", optimize=True)
    full = raw.resize((1254, 1254), Image.LANCZOS)
    full.save(OUT / "day-02-fluorescent-coast.png", optimize=True)

    pages = OUT / "pages"
    pages.mkdir(exist_ok=True)
    pages_2x = OUT / "pages-2x"
    pages_2x.mkdir(exist_ok=True)
    for name, (x0, y0, x1, y1) in BOXES.items():
        full.crop((x0, y0, x1, y1)).save(pages / f"{name}.png", optimize=True)
        if name in HIGH_RES_PAGES:
            raw.crop((x0 * 2, y0 * 2, x1 * 2, y1 * 2)).save(pages_2x / f"{name}@2x.png", optimize=True)

    # Intermediate render is only kept until export; drop it from the clean output folder.
    (OUT / "raw-2x.png").unlink(missing_ok=True)

    print("wrote 1x/2x sheet and pages")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
