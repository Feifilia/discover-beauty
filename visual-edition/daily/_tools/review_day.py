#!/usr/bin/env python3
"""Fast visual-QA helper for a completed day (before registering into the daily manifest).

Checks things automated layout QA often misses:
- cover text contrast (light cover text vs the background behind it)
- black band / leftover object at bottom of P2 hero
- P6 bottom brightness for the original white Chinese line
- P3 poem background luminance
- swatch colors vs content.color_swatches
- cover.png equals the 01-cover page crop

Usage:
  python _tools/review_day.py --src /path/to/2027-01-05 --content /path/to/2027-01-05.json
"""
from __future__ import annotations

import argparse
import glob
import json
from pathlib import Path

import numpy as np
from PIL import Image


def lum(rgb01: np.ndarray) -> np.ndarray:
    c = np.where(rgb01 <= 0.03928, rgb01 / 12.92, ((rgb01 + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def contrast(l1: float, l2: float) -> float:
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def find_full(src: Path) -> Path:
    if (src / "full.png").exists():
        return src / "full.png"
    c = sorted(f for f in src.glob("day-*.png") if "@2x" not in f.name)
    return c[0]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--content")
    args = ap.parse_args()
    src = Path(args.src)
    full_path = find_full(src)
    cover = Image.open(src / "cover.png").convert("RGB")
    pages = src / "pages"
    p2 = Image.open(pages / "02-discovery.png").convert("RGB")
    p3 = Image.open(pages / "03-poem.png").convert("RGB")
    p4 = Image.open(pages / "04-color-collection.png").convert("RGB")
    p6 = Image.open(pages / "06-brand-notes.png").convert("RGB")
    p1 = Image.open(pages / "01-cover.png").convert("RGB")
    warnings: list[str] = []

    # 1. cover equals page 01
    diff = np.abs(np.asarray(cover).astype(int) - np.asarray(p1).astype(int)).mean()
    print(f"{'PASS' if diff <= 1.0 else 'WARN'} cover == pages/01-cover crop (mean abs diff {diff:.2f})")
    if diff > 1.0:
        warnings.append("cover.png differs from pages/01-cover.png")

    # 2. cover text contrast
    ca = np.asarray(cover).astype(float) / 255.0
    light_text_l = float(lum(np.array([[0.96, 0.945, 0.91]]))[0])
    for name, (x0, y0, x1, y1) in {
        "cover-theme": (25, 215, 205, 270),
        "cover-line": (25, 268, 380, 302),
        "cover-top": (245, 22, 405, 88),
        "cover-date": (20, 585, 260, 625),
    }.items():
        region = lum(ca[y0:y1, x0:x1])
        bg = float(np.percentile(region, 80))
        cr = contrast(light_text_l, bg)
        # 经验阈值：已验收的基准（Day 1/2/3）在 1.4–3.0 之间也可能可读；
        # 只有极低对比（<1.6）才作为需要人工复核的信号，最终以目检为准。
        flag = "PASS" if cr >= 1.6 else "CHECK"
        print(f"{flag} {name}: bg luminance p80={bg:.3f}, contrast≈{cr:.2f}:1 (light text)")
        if cr < 1.6:
            warnings.append(f"{name} contrast {cr:.2f}:1 < 1.6 — check text legibility by eye")

    # 3. P2 hero: bottom rows near-black band?
    pa = np.asarray(p2).astype(float) / 255.0
    hero = lum(pa[57:293, 11:388])
    bottom = float(hero[-10:, :].mean())
    above = float(hero[-26:-12, :].mean())
    if bottom < 0.08 and above > bottom * 2.0:
        print(f"WARN P2 hero bottom band looks black: bottom10={bottom:.3f}, above={above:.3f}")
        warnings.append("P2 hero bottom near-black band suspected")
    else:
        print(f"PASS P2 hero bottom: bottom10={bottom:.3f}, above={above:.3f}")

    # 4. P6 bottom band brightness
    p6a = np.asarray(p6).astype(float) / 255.0
    L = lum(p6a)
    low = float(L[400:462, 150:268].mean()) * 255
    top = float(L[100:200, 100:310].mean()) * 255
    flag = "PASS" if low <= 110 else "WARN"
    print(f"{flag} P6 brightness: top(100-200)={top:.0f} (need >=140), low(400-462)={low:.0f} (ideal 50-75, hard <=110)")
    if low > 110:
        warnings.append(f"P6 low-band brightness {low:.0f} high (white Chinese text may be weak)")

    # 5. P3 mean
    p3_l = float(lum(np.asarray(p3).astype(float) / 255.0).mean()) * 255
    flag = "INFO" if 60 <= p3_l <= 235 else "CHECK"
    print(f"{flag} P3 poem background mean luminance={p3_l:.0f} (ideal 150-210)")
    if not (60 <= p3_l <= 235):
        warnings.append(f"P3 mean luminance {p3_l:.0f} — check poem text legibility by eye")

    # 6. swatches
    cpath = Path(args.content) if args.content else src / "content.json"
    if cpath.exists():
        content = json.loads(cpath.read_text(encoding="utf-8"))
        sw = content.get("color_swatches") or []
        if len(sw) == 4:
            for i, (s, cy) in enumerate(zip(sw, [127, 180, 232, 285])):
                px = p4.getpixel((291, cy))
                want = tuple(int(s["approx"][j : j + 2], 16) for j in (1, 3, 5))
                ok = all(abs(a - b) <= 3 for a, b in zip(px, want))
                print(f"{'PASS' if ok else 'WARN'} swatch {i+1} ({s.get('name')}): rendered={px} want={want}")
                if not ok:
                    warnings.append(f"swatch {i+1} mismatch {px} vs {want}")
        else:
            print(f"WARN content color_swatches has {len(sw)} entries")
    print("\nSUMMARY:", "OK" if not warnings else f"{len(warnings)} warning(s)")
    for w in warnings:
        print(" -", w)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
