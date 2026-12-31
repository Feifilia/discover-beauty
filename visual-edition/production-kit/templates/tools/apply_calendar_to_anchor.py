#!/usr/bin/env python3
"""Apply the approved daily-edition rule to the original Discover Beauty anchor.

This is a *minimal, deterministic edit* of the confirmed original six-page sheet
(`reference/original-neutral-sixpage.png`). Per the user's 2026-12-31 clarification
(superseding the earlier dot-token + kept-serial rule), it changes only:

  1. cover top-right:  · 001            -> · MM/DD   (DAILY / WONDERS lines untouched)
  2. cover mid-left:   001 —            -> removed   (the serial above the theme name is deleted)
  3. cover bottom-left: DECEMBER 31, 2026 -> <MONTH> <D>, <YEAR>   (retained from the earlier confirmation)
  4. inner page headers p2/p4/p5: 001   -> MM/DD

Everything else is copied pixel-for-pixel from the original. The old markings are
removed with mask-based diffusion inpainting, then the new date is typeset on a
4x antialiased layer. The theme name (e.g. 贝母云) is not moved; the serial above it
simply disappears, leaving the original sky.

Usage:
  python scripts/apply_calendar_to_anchor.py --date 2027-01-01 --outdir samples/2027-01-01

Legacy: the previous dot-token rule (keep serial, write 01.01) is preserved in
`scripts/legacy_apply_calendar_dot.py` for the old sample archive only.

Notes for production:
  * The anchor is AI-generated art (see reference/original-source.json). It is not
    documentary photography. Any public use must carry a visible AI-generated label
    outside the image and must not claim it is a real photograph.
  * The sample's new lettering uses macOS system fonts (Didot / Baskerville) only to
    reproduce the look of the AI-generated anchor. Per the original conversation, the
    final font files are not fixed and must be confirmed for licensing in production.
  * This script edits only the date fields on the existing anchor. It does not generate
    the other 30 days' themes or artwork.
"""

from __future__ import annotations

import argparse
import calendar
import hashlib
import json
from datetime import date as Date
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]  # handoff pack root
ANCHOR = ROOT / "reference" / "original-neutral-sixpage.png"

# Cover panel bounds measured on the 1254x1254 anchor. The panels are ~2:3.
COVER_BOX = (0, 0, 423, 635)

# Regions containing the old cover markings to remove (x0, y0, x1, y1).
OLD_TEXT_BOXES = {
    "top_serial": ((330, 62, 396, 90), 26),
    "main_serial": ((20, 188, 122, 220), 26),
    "bottom_date": ((22, 580, 208, 606), 30),
}

# Inner page headers (pages 2, 4, 5) are synced to the date in the approved
# daily/corrected version. These are dark ink on paper, so they are inpainted
# in "dark" mode. The page rules below the headers are outside these boxes.
OLD_HEADER_BOXES = {
    "p2_serial": ((752, 16, 816, 36), 16),
    "p4_label": ((225, 660, 405, 681), 18),
    "p5_label": ((700, 660, 830, 681), 18),
}

# Allowed edit regions for the integrity check: cover + the three inner headers.
ALLOWED_EDIT_REGIONS = {
    "cover": (0, 0, 423, 635),
    "p2_header": (740, 10, 820, 45),
    "p4_header": (220, 655, 410, 687),
    "p5_header": (640, 655, 830, 687),
}

SS = 4  # supersampling factor for the new lettering

DIDOT = "/System/Library/Fonts/Supplemental/Didot.ttc"
BASKERVILLE = "/System/Library/Fonts/Supplemental/Baskerville.ttc"


def dilate(mask: np.ndarray, radius: int = 2) -> np.ndarray:
    out = mask.copy()
    for dy in range(-radius, radius + 1):
        for dx in range(-radius, radius + 1):
            if dx * dx + dy * dy <= radius * radius:
                out |= np.roll(np.roll(mask, dy, axis=0), dx, axis=1)
    return out


def inpaint_region(
    orig: Image.Image,
    box: tuple[int, int, int, int],
    threshold: int,
    mode: str = "light",
) -> Image.Image:
    """Return the whole image with only the old text in `box` removed.

    mode="light": light text on a dark/photo background (cover serials/dates).
    mode="dark": dark ink on a light paper background (inner page headers).
    """
    x0, y0, x1, y1 = box
    roi = orig.crop(box)
    a = np.asarray(roi, dtype=np.float32)
    median = np.asarray(roi.filter(ImageFilter.MedianFilter(15)), dtype=np.float32)
    if mode == "light":
        mask = (a.mean(axis=2) - median.mean(axis=2)) > threshold
    elif mode == "dark":
        mask = (median.mean(axis=2) - a.mean(axis=2)) > threshold
    else:
        raise ValueError(f"unknown inpaint mode: {mode}")
    mask = dilate(mask, 2)

    fill = a.copy()
    fill[mask] = median[mask]
    for _ in range(1000):
        up = np.vstack([fill[:1], fill[:-1]])
        down = np.vstack([fill[1:], fill[-1:]])
        left = np.hstack([fill[:, :1], fill[:, :-1]])
        right = np.hstack([fill[:, 1:], fill[:, -1:]])
        fill[mask] = ((up + down + left + right) / 4.0)[mask]

    out = orig.copy()
    out.paste(Image.fromarray(np.clip(fill, 0, 255).astype(np.uint8)), (x0, y0))
    return out


def text_layer(
    text: str,
    font_path: str,
    index: int,
    size: float,
    tracking: float = 0.0,
    scale_x: float = 1.0,
    color: tuple[int, int, int] = (238, 236, 230),
) -> tuple[Image.Image, float]:
    """Render text at 4x, crop, downscale (with optional horizontal scale)."""
    font = ImageFont.truetype(font_path, size * SS, index=index)
    widths = [font.getlength(ch) for ch in text]
    track_hi = tracking / scale_x if scale_x else tracking
    total = sum(widths) + track_hi * SS * max(0, len(text) - 1)
    ascent, descent = font.getmetrics()
    w = int(total) + SS * 8
    h = ascent + descent + SS * 8
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    x = SS * 4
    baseline = SS * 4 + ascent
    for ch, advance in zip(text, widths):
        draw.text((x, baseline), ch, font=font, fill=color + (255,), anchor="ls")
        x += advance + track_hi * SS
    bbox = layer.getbbox()
    crop = layer.crop(bbox)
    nw = max(1, round(crop.width * scale_x / SS))
    nh = max(1, round(crop.height / SS))
    crop = crop.resize((nw, nh), Image.LANCZOS)
    baseline_offset = (baseline - bbox[1]) / SS
    return crop, baseline_offset


def paste_text(
    img: Image.Image,
    text: str,
    font_path: str,
    size: float,
    *,
    x: float | None = None,
    right: float | None = None,
    baseline_y: float,
    tracking: float = 0.0,
    scale_x: float = 1.0,
    color: tuple[int, int, int] = (238, 236, 230),
) -> tuple[int, int]:
    layer, baseline_offset = text_layer(
        text, font_path, 0, size, tracking=tracking, scale_x=scale_x, color=color
    )
    if right is not None:
        x = right - layer.width
    assert x is not None
    img.paste(layer, (int(round(x)), int(round(baseline_y - baseline_offset))), layer)
    return layer.width, layer.height


def month_day(date: Date) -> str:
    return f"{date.month:02d}/{date.day:02d}"


def date_en(date: Date) -> str:
    return f"{calendar.month_name[date.month].upper()} {date.day}, {date.year}"


def make_sample(date: Date, outdir: Path) -> dict:
    orig = Image.open(ANCHOR).convert("RGB")
    base = orig.copy()
    for name, (box, threshold) in OLD_TEXT_BOXES.items():
        cleaned = inpaint_region(orig, box, threshold)
        # Paste only the ROI so the three cleanups accumulate on the same base.
        base.paste(cleaned.crop(box), (box[0], box[1]))
    for name, (box, threshold) in OLD_HEADER_BOXES.items():
        cleaned = inpaint_region(orig, box, threshold, mode="dark")
        base.paste(cleaned.crop(box), (box[0], box[1]))

    img = base.copy()
    token = month_day(date)
    long_date = date_en(date)

    # 1) Cover mid-left serial (001 —) is intentionally NOT redrawn: per the
    #    user's clarification the serial above the theme name is deleted; the
    #    theme name itself stays at its original position.

    # 2) Top-right daily label: old-style serif at the anchor's cap height.
    #    Only the numeric line is replaced; DAILY / WONDERS above it are untouched.
    paste_text(
        img,
        "· " + token,
        BASKERVILLE,
        size=14,
        right=383,
        baseline_y=81,
        tracking=0.7,
        color=(236, 237, 239),
    )

    # 3) Bottom-left full date.
    paste_text(
        img,
        long_date,
        BASKERVILLE,
        size=13,
        x=30,
        baseline_y=599,
        tracking=1.6,
        color=(233, 234, 235),
    )

    # 4) Inner page headers: user confirmed that the daily version syncs the
    #    three header tokens to the date token. Keep everything else in the
    #    header (labels, rules, "DISCOVER BEAUTY") unchanged.
    ink_dark = (68, 64, 60)
    header_token_w, _ = paste_text(
        img,
        token,
        BASKERVILLE,
        size=13,
        right=810,
        baseline_y=30,
        tracking=0.2,
        scale_x=0.87,
        color=ink_dark,
    )
    # Page 2 has a short hairline before its token; move it left so it does not
    # run under the wider MM.DD token.
    line_end = 810 - header_token_w - 7
    line_start = line_end - 17
    draw = ImageDraw.Draw(img)
    draw.line([(line_start, 25), (line_end, 25)], fill=(183, 178, 172), width=1)

    paste_text(
        img,
        "COLOR COLLECTION · " + token,
        BASKERVILLE,
        size=13,
        right=394,
        baseline_y=675,
        tracking=0.2,
        scale_x=0.87,
        color=ink_dark,
    )
    # User note (2026-12-31): keep comfortable side margins for text pages.
    # The anchor's "COMMUNITY · 001" sat ~11px from the right edge; move the
    # whole label block left so the date token keeps a ~23px right margin.
    p5_right = 810
    p5_label_w, _ = paste_text(
        img,
        "COMMUNITY · " + token,
        BASKERVILLE,
        size=13,
        right=p5_right,
        baseline_y=675,
        tracking=0.2,
        scale_x=0.87,
        color=ink_dark,
    )
    # Page 5 has a short leading dash before COMMUNITY in the anchor; keep it,
    # shifted left with the wider date token.
    p5_start = p5_right - p5_label_w
    draw = ImageDraw.Draw(img)
    draw.line([(p5_start - 13, 671), (p5_start - 4, 671)], fill=(190, 185, 178), width=1)

    outdir.mkdir(parents=True, exist_ok=True)
    full_path = outdir / "calendar-corrected-full.png"
    cover_path = outdir / "cover-corrected.png"
    img.save(full_path, optimize=True)
    img.crop(COVER_BOX).save(cover_path, optimize=True)

    # Integrity / diff report.
    a = np.asarray(orig)
    b = np.asarray(img)
    diff = np.any(a != b, axis=2)
    ys, xs = np.where(diff)
    cover_changed = int(
        diff[COVER_BOX[1]:COVER_BOX[3], COVER_BOX[0]:COVER_BOX[2]].sum()
    )
    outside_cover = int(diff.sum() - cover_changed)
    allowed = np.zeros_like(diff)
    for box in ALLOWED_EDIT_REGIONS.values():
        x0, y0, x1, y1 = box
        allowed[y0:y1, x0:x1] = True
    outside_allowed = int((diff & ~allowed).sum())
    report = {
        "source_anchor": str(ANCHOR.relative_to(ROOT)),
        "source_anchor_sha256": hashlib.sha256(ANCHOR.read_bytes()).hexdigest(),
        "date": date.isoformat(),
        "token": token,
        "date_en": long_date,
        "cover_box": list(COVER_BOX),
        "changes": {
            "cover_top_right": f"· 001 -> · {token}",
            "cover_main_serial": "001 — -> removed (deleted; theme name stays in place)",
            "cover_bottom_date": f"DECEMBER 31, 2026 -> {long_date}",
            "inner_page_headers": f"pages 2/4/5: 001 -> {token} (user-confirmed daily rule)",
        },
        "allowed_edit_regions": {k: list(v) for k, v in ALLOWED_EDIT_REGIONS.items()},
        "diff": {
            "changed_pixels": int(diff.sum()),
            "changed_bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None,
            "changed_pixels_on_cover": cover_changed,
            "changed_pixels_outside_cover": outside_cover,
            "changed_pixels_outside_allowed_regions": outside_allowed,
            "total_pixels": int(diff.size),
        },
        "outputs": {
            "full": full_path.name,
            "cover": cover_path.name,
        },
        "provenance": {
            "anchor_is_ai_generated": True,
            "anchor_c2pa_digital_source_type": "trainedAlgorithmicMedia",
            "note": "Minimal programmatic date overlay on the AI-generated anchor. Original anchor left untouched. C2PA is not carried over to this derivative; keep this report and original-source.json with the files.",
        },
        "fonts_used_for_overlay": [
            "Baskerville Regular (macOS system font) for the top label, date line, and inner page headers",
        ],
    }
    (outdir / "change-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", default="2027-01-01", help="YYYY-MM-DD")
    parser.add_argument("--outdir", default=None)
    args = parser.parse_args()
    d = Date.fromisoformat(args.date)
    outdir = Path(args.outdir) if args.outdir else ROOT / "samples" / d.isoformat()
    report = make_sample(d, outdir)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
