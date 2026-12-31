#!/usr/bin/env python3
"""验收后把一天的视觉登记进 DSH 每日投递目录。

用法（在 discover-beauty-daily 目录下，用带 Pillow 的 Python）：
  python _tools/register_day.py --date 2027-01-03 --src /path/to/day-output \
      --ai-label "..." [--content /path/content.json] [--credits /path/credits.md] [--qa /path/qa.md]

src 中可自动识别：
  full.png 或 day-*.png（非 @2x）
  full@2x.png 或 day-*@2x.png
  cover.png
  pages/01-cover.png ... 06-brand-notes.png
  pages-2x/（可选）
  content.json / credits.md / qa.md（也可用参数显式指定）
  qa/qa-report.md（当 src 无 qa.md 时作为备选）

只有全部校验通过才会写入 discover-beauty-daily 与 manifest.json。
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent  # discover-beauty-daily
PAGE_NAMES = [
    "01-cover",
    "02-discovery",
    "03-poem",
    "04-color-collection",
    "05-shared-wonders",
    "06-brand-notes",
]
PAGE_SIZES = {
    "01-cover": (423, 635),
    "02-discovery": (402, 635),
    "03-poem": (412, 635),
    "04-color-collection": (423, 612),
    "05-shared-wonders": (402, 612),
    "06-brand-notes": (412, 612),
}


def fail(msg: str) -> None:
    print("FAIL:", msg)
    raise SystemExit(1)


def ok(msg: str) -> None:
    print("PASS:", msg)


def find_full(src: Path) -> Path | None:
    p = src / "full.png"
    if p.exists():
        return p
    cands = sorted(
        f for f in src.glob("day-*.png") if "@2x" not in f.name and f.is_file()
    )
    return cands[0] if cands else None


def find_full2x(src: Path) -> Path | None:
    for name in ("full@2x.png",):
        p = src / name
        if p.exists():
            return p
    cands = sorted(f for f in src.glob("day-*@2x.png") if f.is_file())
    return cands[0] if cands else None


def check_image(path: Path, size: tuple[int, int], label: str) -> None:
    if not path.exists():
        fail(f"{label} 不存在: {path}")
    try:
        im = Image.open(path)
        im.verify()
        im = Image.open(path)
    except Exception as e:  # noqa: BLE001
        fail(f"{label} 无法读取: {e}")
    if im.size != size:
        fail(f"{label} 尺寸 {im.size} != {size}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--src", required=True)
    ap.add_argument("--ai-label", required=True)
    ap.add_argument("--content")
    ap.add_argument("--credits")
    ap.add_argument("--qa")
    args = ap.parse_args()

    date = args.date
    m = re.fullmatch(r"(2027-01-(\d{2}))", date)
    if not m:
        fail("date 必须是 2027-01-01 .. 2027-01-31")
    day = int(m.group(2))
    token = f"01/{day:02d}"
    src = Path(args.src).resolve()
    if not src.is_dir():
        fail(f"src 不存在: {src}")

    content_path = Path(args.content) if args.content else src / "content.json"
    credits_path = Path(args.credits) if args.credits else src / "credits.md"
    qa_path = Path(args.qa) if args.qa else None
    if qa_path is None:
        qa_path = src / "qa.md"
        if not qa_path.exists():
            qa_path = src / "qa" / "qa-report.md"

    full = find_full(src)
    full2x = find_full2x(src)
    cover = src / "cover.png"
    if not full:
        fail("找不到主图 full.png 或 day-*.png")
    check_image(full, (1254, 1254), "full")
    ok(f"full 1254x1254: {full.name}")
    if full2x:
        check_image(full2x, (2508, 2508), "full@2x")
        ok(f"full@2x 2508x2508: {full2x.name}")
    check_image(cover, (423, 635), "cover")
    ok("cover 423x635")

    pages_dir = src / "pages"
    if not pages_dir.is_dir():
        fail("找不到 pages/")
    for name in PAGE_NAMES:
        p = pages_dir / f"{name}.png"
        check_image(p, PAGE_SIZES[name], f"pages/{name}.png")
    ok("六个单页尺寸全部正确")

    pages2x_dir = src / "pages-2x"
    pages2x: list[Path] = []
    if pages2x_dir.is_dir():
        for name in PAGE_NAMES:  # 来源若提供 05/06 的 2x 也一并登记
            p = pages2x_dir / f"{name}@2x.png"
            if p.exists():
                w, h = PAGE_SIZES[name]
                check_image(p, (w * 2, h * 2), f"pages-2x/{name}@2x.png")
                pages2x.append(p)
        ok(f"pages-2x: {len(pages2x)} 个")

    if not content_path.exists():
        fail(f"content.json 不存在: {content_path}")
    content = json.loads(content_path.read_text(encoding="utf-8"))
    if content.get("date") != date:
        fail(f"content.date={content.get('date')} != {date}")
    if content.get("token") != token:
        fail(f"content.token={content.get('token')} != {token}")
    if int(content.get("day", 0)) != day:
        fail(f"content.day={content.get('day')} != {day}")
    ok(f"content.json 日期/token/day 匹配: {content.get('theme_zh')}")

    if not credits_path.exists():
        fail(f"credits.md 不存在: {credits_path}")
    if not qa_path.exists():
        fail(f"qa.md / qa-report.md 不存在: {qa_path}")
    credits_text = credits_path.read_text(encoding="utf-8")
    if len(credits_text.strip()) < 80:
        fail("credits.md 内容过短（<80 字符），请补全来源/许可/AI 标注")
    ok("credits.md 存在且非空")
    ok(f"qa: {qa_path.name}")

    # ---- copy into daily dir ----
    out = ROOT / date
    if out.exists():
        shutil.rmtree(out)
    (out / "pages").mkdir(parents=True)
    shutil.copyfile(full, out / "full.png")
    if full2x:
        shutil.copyfile(full2x, out / "full@2x.png")
    shutil.copyfile(cover, out / "cover.png")
    for name in PAGE_NAMES:
        shutil.copyfile(pages_dir / f"{name}.png", out / "pages" / f"{name}.png")
    if pages2x:
        (out / "pages-2x").mkdir()
        for p in pages2x:
            shutil.copyfile(p, out / "pages-2x" / p.name)
    shutil.copyfile(content_path, out / "content.json")
    shutil.copyfile(credits_path, out / "credits.md")
    shutil.copyfile(qa_path, out / "qa.md")
    ok(f"已复制到 {out}")

    # ---- update manifest ----
    mp = ROOT / "manifest.json"
    manifest = json.loads(mp.read_text(encoding="utf-8"))
    entry = manifest["days"].get(date)
    if not entry:
        fail(f"manifest 无 {date} 条目")
    entry.update(
        {
            "day": day,
            "token": token,
            "theme_zh": content.get("theme_zh", entry.get("theme_zh")),
            "theme_en": content.get("theme_en", entry.get("theme_en")),
            "ready": True,
            "dir": date,
            "cover": f"{date}/cover.png",
            "full": f"{date}/full.png",
            "full_2x": f"{date}/full@2x.png" if full2x else None,
            "pages": [f"{date}/pages/{name}.png" for name in PAGE_NAMES],
            "pages_2x": [f"{date}/pages-2x/{p.name}" for p in pages2x] if pages2x else [],
            "content": f"{date}/content.json",
            "credits": f"{date}/credits.md",
            "qa": f"{date}/qa.md",
            "ai_label": args.ai_label,
        }
    )
    ready = sorted(k for k, v in manifest["days"].items() if v.get("ready"))
    manifest["generated"] = "2026-12-31"
    manifest["source_note"] = (
        "已验收并 ready 的日期：" + "、".join(ready) + "；其余日期待制作/验收后以 ready=true 写入。"
    )
    mp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ok(f"manifest 已更新；当前 ready={len(ready)}: {', '.join(ready)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
