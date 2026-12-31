# Discover Beauty

**A little wonder, every morning.**

An open-source Agent Skill for discovering the beauty, strangeness, and possibility of the world — one small wonder at a time.

Discover Beauty is not only a catalogue of rare natural phenomena. It is an invitation to notice 365 different things about the world: a cloud, a migration, a pattern in ice, a distant astronomical event, a shared sighting, or a clearly labelled imaginative possibility.

> Discover Beauty does not promise that you will see every wonder with your own eyes. It hopes that, every day, you will feel like looking at the world again.

## Why it exists

The project began with an ordinary daily ritual: asking an AI companion, Muse, for one little inspiration.

On December 30, 2026, Muse introduced nacreous clouds — a phenomenon the creator had never heard of. That evening, while casually browsing Xiaohongshu, the creator came across many people sharing iridescent skies over Norway. The creator had not seen the clouds in person, but strangers' records made the wonder feel close and shared.

That unplanned moment became the project's first lesson: **a beauty someone else encounters can become a beauty we share.**

Read the [Product Charter](PRODUCT.md) and the [Day 001 origin story](daily/001-nacreous-clouds.md).

## What it does

- Offers one daily wonder from nature, the living world, Earth, the sky, and the cosmos.
- Leads with an evocative moment, then adds clear explanation and reliable sources.
- Makes room for documented phenomena, time-sensitive reported events, and explicitly labelled imagination.
- Supports personal mood and theme preferences without changing the underlying facts.
- Works without an API key, database, server, or Python dependency for its core experience.

## Three kinds of wonder

- **Documented** — supported by reliable sources.
- **Reported** — a specific event or sighting, with date, place, and source checked.
- **Imaginative** — a creative interpretation or possibility, clearly labelled as such.

Wonder and truth are not opposites. The project keeps them distinct so both can be enjoyed honestly.

## Try it

Ask your compatible agent:

- “Give me today's little wonder.”
- “Show me something beautiful I’ve never seen before.”
- “I want something quiet from the ocean.”
- “Surprise me with a wonder before I sleep.”

The current repository contains a 31-entry starter library and the first Day 001 edition. It is **not yet a completed 365-day calendar**. See [365-day content architecture](references/content-architecture.md).

## 2027-01 Visual Edition (new)

The January 2027 edition adds a **daily six-page visual letter**: one 1254×1254 sheet that opens with a cover, then a discovery page, a poem page, a four-swatch colour page, the shared community page, and the brand closing page. The visual system, 31-day content, credits, QA, and install/update instructions live in [`visual-edition/`](visual-edition/README.md).

![Discover Beauty · 2027-01-02 · 荧光海岸 · 六联页](visual-edition/daily/2027-01-02/full.png)

- **Ready visuals (verified):** 2027-01-01 to 2027-01-14 — the complete first week plus seven more days (14 of 31). See [`visual-edition/STATUS.json`](visual-edition/STATUS.json) and [`visual-edition/daily/manifest.json`](visual-edition/daily/manifest.json) for the authoritative list.
- **In progress:** 2027-01-15 to 2027-01-31 are being produced and reviewed day by day. The 31 days of **content** are complete; the remaining **visuals** are not yet finished. Do not describe the full 31-day visual set as complete until `manifest.json` says `ready=true` for every day.
- **Delivery:** a DSH scheduled task (07:30 Asia/Shanghai, first run 2027-01-01 07:30) delivers each day from `visual-edition/daily/`. When a day's visuals are not ready, it sends a short text-only version from that day's content and says the visual edition will update automatically. It never substitutes old images or AI-redraws them.
- **Updating after launch:** each run reads `manifest.json` and the day's files again. Adding or replacing a day needs only new files and a manifest update; no prompt change or re-activation is required. See [`visual-edition/UPDATE.md`](visual-edition/UPDATE.md).
- **Default experience:** once v0.3.0 is installed and the host can read and display local images, the Skill prefers the 2027-01 visual edition for daily wonder requests; hosts without local image display fall back to the Morning Letter text experience. DSH is the host validated end to end for scheduled visual delivery.
- **Upgrades are manual:** GitHub updates never overwrite an installed copy. Clone users run `git pull --ff-only`; ZIP/Skill users re-download or re-upload. The `--link` installer option makes `git pull` update linked files, but you still run the pull yourself. Details: [`UPGRADING.md`](UPGRADING.md).
- **Install:** fastest is `cd visual-edition && ./install.sh ~/Documents/DiscoverBeauty`, which copies the files and writes a path-adjusted `dsh-task-prompt.txt`. Or copy `visual-edition/daily/` to your workspace as `discover-beauty-daily/` (and `production-kit/` as `discover-beauty-handoff-31days/`), adjust the prompt paths, and create the scheduled task. Step-by-step: [`visual-edition/INSTALL.md`](visual-edition/INSTALL.md).
- **Status:** 14 of 31 days are ready (01-01 to 01-14); DSH delivery has passed three real delivery tests (visual 01-01, visual 01-03, text fallback for an unready day). Production of 01-15 onward continues in batches.
- **Install UX tested:** a copy install via `install.sh`, a `git clone` + `install.sh` install, and a fresh Skill's default "Give me today's little wonder." request all delivered the 2027-01 visual edition — not the old text letter. See [`visual-edition/daily/_qa/INSTALL_TEST_REPORT_2026-12-31.md`](visual-edition/daily/_qa/INSTALL_TEST_REPORT_2026-12-31.md).

## Install

New to Agent Skills? Start with the step-by-step [Installation Guide](INSTALLATION.md). For an API-powered Agent using OpenClaw and DeepSeek, follow the dedicated [OpenClaw + DeepSeek Deployment Guide](integrations/openclaw-deepseek.md). It explains how to download the complete folder, install it in a compatible agent, and request your first Morning Letter.

This project follows the open Agent Skills folder format. The format is portable, but installation paths and feature support differ by host agent. Do not copy only `SKILL.md`: keep the supporting `references/` and `daily/` files with it.

### Important: a Skill is not a scheduler

The Skill defines what the agent should do when invoked. It does not independently wake up an agent every morning. Automatic delivery requires a host agent that supports scheduled tasks, startup hooks, or another automation mechanism.

## Project structure

```text
discover-beauty/
├── SKILL.md
├── PRODUCT.md
├── LICENSE
├── CONTENT-LICENSE.md
├── README.md
├── CONTRIBUTING.md
├── daily/
│   └── 001-nacreous-clouds.md
├── visual-edition/                ← 2027-01 six-page daily visual system
│   ├── README.md · INSTALL.md · UPDATE.md · STATUS.json
│   ├── daily/                     ← DSH delivery mirror (manifest, ready days, content, prompt, QA)
│   └── production-kit/            ← visual spec, 31-day content, Day 1–2 references, templates, QA
├── references/
│   ├── morning-letter.md
│   ├── visual-identity.md
│   ├── wonders-library.md
│   ├── content-architecture.md
│   ├── writing-principles.md
│   ├── science-accuracy.md
│   ├── source-audit.md
│   └── viewing-audit.md
├── examples/
├── agents/
│   └── openai.yaml
├── scripts/
│   └── validate_skill.py
├── .github/workflows/
│   └── validate.yml
└── social/
```

## Principles

1. **Wonder before explanation.** Let knowledge deepen the feeling.
2. **Reality and imagination can coexist, but must be distinguishable.**
3. **A shared sighting can still be your wonder.** Seeing through another person's trustworthy record counts.
4. **No manufactured urgency.** No streaks, scores, guilt, or false promises.
5. **Respect people and the world.** Safety, privacy, attribution, and image rights matter.

## Licensing

- Skill instructions, templates, and code: [MIT](LICENSE).
- Original editorial content in `references/`, `examples/`, `daily/`, and `social/`: [CC BY 4.0](CONTENT-LICENSE.md), unless otherwise noted.
- `visual-edition/` contains original editorial/visual-system material and **third-party or AI-generated images with per-day terms**. Each ready day's `credits.md` is authoritative; those images are not automatically CC BY 4.0. See [CONTENT-LICENSE.md](CONTENT-LICENSE.md) and `visual-edition/daily/YYYY-MM-DD/credits.md`.
- Third-party source material and images remain under their own licenses. Links are references, not a grant of image rights.

## Status

**v0.3.0 — 2027-01 Visual Edition, 14 of 31 visual days ready.** The Skill and starter library remain the base; the January 2027 visual edition adds ready daily visual sets (2027-01-01 to 2027-01-14 at this writing, growing day by day), complete 31-day content for the month, the visual system specification, credits and QA, and DSH delivery/update instructions. Visual production for 2027-01-15 to 2027-01-31 continues day by day. This is not yet a completed annual calendar, live alert service, or community platform.

Two honest caveats for public/commercial use: (1) the current visual templates use macOS system fonts (Didot / Baskerville / Songti SC) — confirm font licensing or replace before commercial distribution; (2) some alternate real-photo assets in the production kit are CC BY-SA and were not used in the canonical DSH deliveries; the canonical ready-day assets and their per-image licences are listed in each day's `credits.md`.

## Author

Created by **Flora** · Shared as **弗花花**.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). New entries should be distinctive, source-supported, honest about uncertainty, realistic about observation, and careful with image rights.
