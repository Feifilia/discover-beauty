#!/usr/bin/env python3
"""Assemble the 2027-01 install package from discover-beauty-daily + handoff kit.

Usage:
  python _tools/assemble_install.py
Writes ../discover-beauty-2027-01-install/{daily,production-kit,STATUS.json,HASHES.sha256}
The hand-written README.md / INSTALL.md / UPDATE.md in the install root are preserved.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

DAILY = Path(__file__).resolve().parent.parent
ROOT = DAILY.parent
HANDOFF = ROOT / "discover-beauty-handoff-31days"
INSTALL = ROOT / "discover-beauty-2027-01-install"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    m = json.loads((DAILY / "manifest.json").read_text(encoding="utf-8"))
    days = m["days"]
    ready = sorted(k for k, v in days.items() if v.get("ready"))
    pending = sorted(k for k, v in days.items() if not v.get("ready"))
    missing_ready = []
    for d in ready:
        for rel in [days[d]["cover"], days[d]["full"]] + days[d]["pages"] + [days[d]["content"], days[d]["credits"], days[d]["qa"]]:
            if not (DAILY / rel).exists():
                missing_ready.append(rel)
    if missing_ready:
        print("FAIL missing ready files:", missing_ready)
        return 1

    # sanity: all 31 content days exist
    content = json.loads((HANDOFF / "content" / "31-day-content.json").read_text(encoding="utf-8"))
    assert len(content["days"]) == 31

    INSTALL.mkdir(exist_ok=True)
    for name, src in [("daily", DAILY), ("production-kit", HANDOFF)]:
        dest = INSTALL / name
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(
            src,
            dest,
            ignore=shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc"),
        )

    now = datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")
    status = {
        "package": "Discover Beauty · 2027 年 1 月视觉版安装包",
        "version": "2027-01-install-v1.0",
        "built_at": now,
        "timezone": "Asia/Shanghai",
        "series": {"start": "2027-01-01", "end": "2027-01-31", "days": 31},
        "content": {
            "days": 31,
            "status": "01-07 定稿；08-31 待复核稿（基于已审校种子库）",
            "source": "production-kit/content/31-day-content.json",
        },
        "visuals": {
            "total_days": 31,
            "ready_days": ready,
            "pending_days": pending,
            "ready_count": len(ready),
            "note": "仅 ready=true 的日期已制作并通过验收；其余日期按日滚动补齐。未就绪日在 DSH 中以当天文字版兜底。",
        },
        "dsh_task": {
            "id": "schedule-614f70e1-3103-44f1-a806-c808b7703b00",
            "title": "Discover Beauty Morning Letter",
            "status": "active",
            "rrule": "DTSTART;TZID=Asia/Shanghai:20270101T073000\nRRULE:FREQ=DAILY",
            "first_run": "2027-01-01T07:30:00+08:00",
            "daily_time": "07:30",
            "target": "new session",
            "fallback": "未 ready 的日期发送当天文字版并注明视觉就绪后自动更新；不附图、不重绘、不用旧内容顶替。",
        },
        "delivery": {
            "prompt": "daily/DSH_VISUAL_EDITION_PROMPT.md",
            "manifest": "daily/manifest.json",
            "register_tool": "daily/_tools/register_day.py",
            "qa_report": "daily/_qa/DSH_TEST_REPORT_2026-12-31.md",
        },
        "repo": {
            "path": "discover-beauty/visual-edition",
            "mirrors_this_package": True,
            "version": "v0.3.0",
            "pushed": False,
            "note": "本地仓库已同步；推送/打 tag 需要 GitHub 写权限（当前环境未配置凭据，待用户授权/提供凭据后推送）。",
        },
        "files": {"daily": "daily/", "production_kit": "production-kit/", "hashes": "HASHES.sha256"},
        "license_and_caveats": [
            "图片与来源许可见各日 credits.md；AI 生成画面已明确标注、不冒充纪实。",
            "字体 Didot / Baskerville / Songti SC 商用授权仍待确认。",
            "上游 GitHub discover-beauty 仓库未在本包中改动、未推送。",
            "日期为内容排期，不是天象发生日期；不写今晚可见/本日发生。",
        ],
    }
    (INSTALL / "STATUS.json").write_text(json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # hashes for all package files except HASHES itself and large ready day pngs (daily QA covered by qa.md);
    # include everything for integrity; acceptable size.
    hashes = []
    for p in sorted(INSTALL.rglob("*")):
        if p.is_file() and p.name != "HASHES.sha256":
            hashes.append(f"{sha256(p)}  {p.relative_to(INSTALL)}")
    (INSTALL / "HASHES.sha256").write_text("\n".join(hashes) + "\n", encoding="utf-8")

    print("install package assembled:", INSTALL)
    print("ready:", len(ready), ready)
    print("pending:", len(pending))
    print("files hashed:", len(hashes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
