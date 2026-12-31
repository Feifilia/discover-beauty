# Discover Beauty v0.3.0 — 2027-01 Visual Edition (14 of 31 visual days ready)

**Release date:** 2026-12-31 (Asia/Shanghai)  
**Tag:** v0.3.0  
**Status:** Local release candidate — 14 of 31 visual days ready (2027-01-01 to 2027-01-14); remaining visual days in production. Not yet tagged on GitHub.

## What this release adds

- **2027-01 six-page daily visual system** in [`visual-edition/`](visual-edition/README.md):
  - 1254×1254 six-page sheet: cover, discovery, poem, colour collection, shared community page, brand closing page.
  - 2027-01-01 to 2027-01-14: fourteen ready daily visual sets (cover, full 1x/2x, six pages, content, credits, QA).
  - 31 days of structured January content (`visual-edition/daily/content/`), with 01–07 final and 08–31 marked for review.
  - Visual system specification, QA checklist, production kit (Day 1–2 references, templates, tools).
  - DSH installation/update guide and the tested production prompt.
- **Daily delivery with honest fallback:** DSH 07:30 Asia/Shanghai (first run 2027-01-01 07:30) delivers ready visuals; if a day is not ready, it sends a text-only version from that day's content and says the visual edition will update. It never reuses old images or redraws them.
- **Test evidence:** three real deliveries passed on 2026-12-31 — visual 01-01, visual 01-03, and text fallback for an unready day (01-08). See `visual-edition/daily/_qa/DSH_TEST_REPORT_2026-12-31.md`.
- **Install UX tested:** copy-install, git-clone install, and the default Skill path were each exercised against clean install copies; all delivered the visual edition (01-12). See `visual-edition/daily/_qa/INSTALL_TEST_REPORT_2026-12-31.md`.
- **SKILL.md:** visual-edition behavior added, with explicit fallback to the Morning Letter text experience when the visual edition is not installed or the host cannot display local images.
- **Default behavior (updated):** when the v0.3.0 package is installed and the host can read/display local images, the Skill prefers the 2027-01 visual edition for daily wonder requests; hosts without local image display fall back to the Morning Letter text experience. The default text behavior is unchanged only where the visual edition is unavailable.
- **Installer:** `visual-edition/install.sh` copies the delivery folder and production kit and writes a ready-to-paste, path-adjusted `dsh-task-prompt.txt`. `--link` supports git-clone installations.
- **Upgrades:** manual by design; GitHub updates never overwrite an installed copy. See [`UPGRADING.md`](UPGRADING.md).
- **README / INSTALLATION / CONTENT-LICENSE:** updated for the visual edition and its mixed image licensing.

## Ready vs pending (important)

| Scope | State |
|---|---|
| 31-day content | Complete (01–07 final; 08–31 draft for review) |
| Visuals 2027-01-01 to 2027-01-14 | **Ready** (14/31) |
| Visuals 2027-01-15 to 2027-01-31 | In production, reviewed day by day |
| DSH production task | Active; first delivery 2027-01-01 07:30 (Asia/Shanghai) |
| Public GitHub push / tag | **Not done yet** — needs repository write access |

Do not market this as a complete 31-day visual set until `visual-edition/daily/manifest.json` reports `ready=true` for all 31 days.

## Honest caveats

- **Fonts:** the visual templates use macOS system fonts (Didot / Baskerville / Songti SC). Confirm commercial licensing or replace fonts before commercial distribution.
- **AI / photography:** canonical ready days mix AI-generated art (clearly labelled, not documentary) with Pexels-licensed photographs and the original anchor page; each day's `credits.md` is authoritative. Do not call AI pages documentary.
- **CC BY-SA alternates:** the production kit contains alternative real-photo assets under CC BY-SA 4.0; those were not used in the canonical DSH deliveries and are documented per day in the kit.
- **Dates are content schedules**, not event dates; copy avoids "visible tonight" claims and keeps safety notes in the content JSON.
- **Upstream**: this release is prepared locally in the working clone. Pushing/tagging requires GitHub write credentials.

## Upgrade path

Existing v0.2.x users keep the default Morning Letter Skill. To use the visual edition, follow [`visual-edition/INSTALL.md`](visual-edition/INSTALL.md); to update after launch, follow [`visual-edition/UPDATE.md`](visual-edition/UPDATE.md). No API key or server is required; delivery is local-file based.
