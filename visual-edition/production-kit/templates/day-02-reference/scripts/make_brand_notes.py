#!/usr/bin/env python3
"""Build a daily Brand Notes page (06) that keeps the original layout/text/structure.

The original anchor's 06 page is AI-generated art. For the daily edition the user
asked to keep its layout, wording and structure unchanged and only replace the
background each day. This script:

  1. extracts the original 06 text/lines (DISCOVER BEAUTY wordmark, slogan,
     white Chinese closing, vertical rule, short underline) from the anchor as an
     alpha-matted overlay (so glyphs and positions are the original ones);
  2. takes a licensed real photograph as the new background, crops to 412x612 and
     applies a cool "blue hour" grade with a soft pale haze at the top, so the
     original dark-top / light-bottom text remains readable;
  3. composites the untouched overlay on the new background;
  4. writes assets/processed/p6.png and a background audit file.

Usage: python scripts/make_brand_notes.py
       (change BG_SOURCE / GRADE below for the next day's background)
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ANCHOR = ROOT.parent / "discover-beauty-visual-system" / "reference" / "original-neutral-sixpage.png"
OUT = ROOT / "assets" / "processed"

# Day 2 background: Atahan Demir, "Silhouette of Mountain during Sunset", Pexels #11623802
# https://www.pexels.com/photo/silhouette-of-mountain-during-sunset-11623802/ (Pexels License)
BG_SOURCE = ROOT / "assets" / "sources" / "pexels-11623802.jpg"

# Grade for the background only (blue-hour tone, lifts the sky for dark ink).
GRADE = {"sat": 0.50, "gains": (0.94, 0.99, 1.08), "lift": 0.05, "gamma": 0.90}
HAZE = {"color": (206, 221, 233), "alpha": 0.30, "y_end": 400, "power": 1.3}

PAGE = (412, 612)
BOXES = {
    "wordmark": (104, 104, 308, 196),
    "slogan": (84, 199, 326, 233),
}
BRIGHT_BOX = (150, 400, 268, 462)


def build_overlay() -> tuple[np.ndarray, np.ndarray]:
    """Return (alpha, ink RGB) of the original p6 typography."""
    p6 = Image.open(ANCHOR).convert("RGB").crop((842, 642, 1254, 1254))
    a = np.asarray(p6).astype(float)
    lum = a.mean(axis=2)
    med = np.asarray(p6.filter(ImageFilter.MedianFilter(size=31))).astype(float).mean(axis=2)
    alpha = np.zeros((612, 412), float)
    color = np.zeros((612, 412, 3), float)

    def add_dark(box, ink, t0=12.0, t1=22.0):
        x0, y0, x1, y1 = box
        bg, l = med[y0:y1, x0:x1], lum[y0:y1, x0:x1]
        d = bg - l
        al = np.clip((bg - l) / np.maximum(bg - ink, 1), 0, 1) * np.clip((d - t0) / (t1 - t0), 0, 1)
        alpha[y0:y1, x0:x1] = np.maximum(alpha[y0:y1, x0:x1], al)
        mask = al > 0
        color[y0:y1, x0:x1][mask] = np.array([ink, ink * 0.96, ink * 0.98])

    def add_bright(box, ink, t0=12.0, t1=24.0):
        x0, y0, x1, y1 = box
        bg, l = med[y0:y1, x0:x1], lum[y0:y1, x0:x1]
        d = l - bg
        al = np.clip((l - bg) / np.maximum(ink - bg, 1), 0, 1) * np.clip((d - t0) / (t1 - t0), 0, 1)
        alpha[y0:y1, x0:x1] = np.maximum(alpha[y0:y1, x0:x1], al)
        mask = al > 0
        color[y0:y1, x0:x1][mask] = np.array([ink, ink, ink])

    add_dark(BOXES["wordmark"], 48)
    add_dark(BOXES["slogan"], 50)
    add_bright(BRIGHT_BOX, 248)
    return alpha, color


def build_background() -> Image.Image:
    im = Image.open(BG_SOURCE).convert("RGB")
    W, H = im.size
    ch = round(W * PAGE[1] / PAGE[0])
    top = (H - ch) // 2
    crop = im.crop((0, top, W, top + ch)).resize(PAGE, Image.LANCZOS)

    a = np.asarray(crop).astype(float) / 255.0
    lum = a.mean(axis=2, keepdims=True)
    g = GRADE
    b = lum + (a - lum) * g["sat"]
    b = b * np.array(g["gains"])[None, None, :]
    b = g["lift"] + (1 - g["lift"]) * b
    b = np.power(np.clip(b, 0, 1), g["gamma"]) * 255.0

    yy = np.arange(PAGE[1])[:, None, None]
    h = HAZE
    t = np.clip(1 - yy / h["y_end"], 0, 1) ** h["power"] * h["alpha"]
    fog = np.array(h["color"], float)[None, None, :]
    b = b * (1 - t) + fog * t
    return Image.fromarray(np.clip(b, 0, 255).astype("uint8"))


def main() -> int:
    alpha, color = build_overlay()
    bg = np.asarray(build_background()).astype(float)
    out = bg * (1 - alpha[:, :, None]) + color * alpha[:, :, None]
    im = Image.fromarray(np.clip(out, 0, 255).astype("uint8"))

    # Structure lines from the original: thin vertical rule + short light underline.
    d = ImageDraw.Draw(im, "RGBA")
    d.line([(206, 248), (206, 404)], fill=(58, 56, 52, 105), width=1)
    d.line([(180, 484), (232, 484)], fill=(226, 227, 226, 238), width=1)

    OUT.mkdir(parents=True, exist_ok=True)
    im.save(OUT / "p6.png", optimize=True)
    # audit copy of the untouched new background (without text overlay)
    build_background().save(OUT / "p6-background.jpg", quality=92, optimize=True)
    print("p6 built from original overlay + new photo background:", OUT / "p6.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
