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
- Third-party source material and images remain under their own licenses. Links are references, not a grant of image rights.

## Status

**v0.2.3 — Public install-ready release candidate.** The 31 existing entries remain a starter library. The product charter, 365-day content architecture, provenance rules, Morning Letter delivery specification, visual identity guide, installation guide, and Day 001 story are in place. This is not yet a completed annual calendar, live alert service, or community platform.

## Author

Created by **Flora** · Shared as **弗花花**.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). New entries should be distinctive, source-supported, honest about uncertainty, realistic about observation, and careful with image rights.
