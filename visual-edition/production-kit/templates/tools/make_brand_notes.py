#!/usr/bin/env python3
"""Build a daily Brand Notes page (06) that keeps the original text/structure
and only swaps the background photograph.

Usage:
  python templates/tools/make_brand_notes.py \
      --background /path/to/new-bg.jpg \
      --out /path/to/06-brand-notes.png

The script:
  1. extracts the original 06 typography/lines from `reference/original-neutral-sixpage.png`
     as an alpha-matted overlay (original glyphs, positions and structure preserved);
  2. crops the new background to 412x612, applies the Day-2 cool grade + soft top haze
     (so the original dark wordmark and white Chinese closing both stay readable);
  3. composites the overlay, redraws the thin vertical rule and short light underline
     at their original positions;
  4. writes the 412x612 PNG and prints luminance warnings if the background does not
     give enough contrast for the original dark/white text.

Requires Pillow + numpy. The background must be a licensed real photograph (or an
explicitly approved asset); treat it as atmosphere, not as evidence of the phenomenon.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[2]  # handoff pack root
DEFAULT_ANCHOR = ROOT / "reference" / "original-neutral-sixpage.png"
PAGE = (412, 612)

# Day 2 grade for the background only (cool "blue hour" tone, lifts the sky for dark ink).
GRADE = {"sat": 0.50, "gains": (0.94, 0.99, 1.08), "lift": 0.05, "gamma": 0.90}
HAZE = {"color": (206, 221, 233), "alpha": 0.30, "y_end": 400, "power": 1.3}

BOXES = {"wordmark": (104, 104, 308, 196), "slogan": (84, 199, 326, 233)}
BRIGHT_BOX = (150, 400, 268, 462)


def build_overlay(anchor: Path) -> tuple[np.ndarray, np.ndarray]:
    p6 = Image.open(anchor).convert("RGB").crop((842, 642, 1254, 1254))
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


def build_background(bg_path: Path) -> Image.Image:
    im = Image.open(bg_path).convert("RGB")
    W, H = im.size
    # cover-crop to 412:612, centered
    target_ratio = PAGE[0] / PAGE[1]
    src_ratio = W / H
    if src_ratio > target_ratio:
        cw = round(H * target_ratio)
        left = (W - cw) // 2
        crop = im.crop((left, 0, left + cw, H))
    else:
        ch = round(W / target_ratio)
        top = (H - ch) // 2
        crop = im.crop((0, top, W, top + ch))
    crop = crop.resize(PAGE, Image.LANCZOS)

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
    ap = argparse.ArgumentParser()
    ap.add_argument("--background", required=True, help="licensed background photo for 06")
    ap.add_argument("--out", required=True, help="output PNG (412x612)")
    ap.add_argument("--anchor", default=str(DEFAULT_ANCHOR))
    args = ap.parse_args()

    alpha, color = build_overlay(Path(args.anchor))
    bg_img = build_background(Path(args.background))
    bg = np.asarray(bg_img).astype(float)
    out = bg * (1 - alpha[:, :, None]) + color * alpha[:, :, None]
    im = Image.fromarray(np.clip(out, 0, 255).astype("uint8"))

    # Original structure lines: thin vertical rule + short light underline.
    from PIL import ImageDraw

    d = ImageDraw.Draw(im, "RGBA")
    d.line([(206, 248), (206, 404)], fill=(58, 56, 52, 105), width=1)
    d.line([(180, 484), (232, 484)], fill=(226, 227, 226, 238), width=1)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_path, optimize=True)

    # Contrast warnings (targets: light top for dark wordmark; dark band for white Chinese).
    g = np.asarray(bg_img).astype(float).mean(axis=2)
    top = float(np.median(g[100:200, 40:370]))
    band = float(np.median(g[405:455, 40:370]))
    print(f"wrote {out_path} ({im.size})  top_gray={top:.0f} (want >=140)  lower_band_gray={band:.0f} (want <=110)")
    if top < 140:
        print("WARNING: top is dark; the original dark wordmark/slogan may be hard to read. Choose a lighter-top photo.")
    if band > 110:
        print("WARNING: lower band is too light for the original white Chinese closing. Choose a darker lower band.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
