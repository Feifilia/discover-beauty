# Discover Beauty

**A little wonder, every morning.**

An open-source Agent Skill that brings the beauty of the natural world into your everyday AI conversations — one wonder, one story, one moment at a time.

Discover Beauty helps your AI agent share a beautiful natural phenomenon, explain the science behind it, and suggest where or when you might witness it. From the quiet geometry of a snowflake to the glow of the Northern Lights, each discovery is a small invitation to stay curious about the world.

> What if your AI agent could bring you a little wonder every day?

## What it does

- Curates one natural wonder at a time: sky, atmosphere, oceans, ice, living things, Earth, and space.
- Pairs a restrained poetic line with a plain-language scientific explanation.
- Suggests where and when the phenomenon may be seen.
- Can optionally look for verified phenomena happening now, when the host agent has web access.
- Works without an API key, database, server, or Python dependency for its core daily experience.

## Try it

Ask your compatible agent:

- “Give me today's little wonder.”
- “Show me something beautiful I’ve never seen before.”
- “I want something quiet from the ocean.”
- “Surprise me with a wonder before I sleep.”

The daily selection is date-based and deterministic. The first release contains a starter library of 31 entries; it is not yet a complete 365-day calendar.

## Install

This repository follows the open Agent Skills folder format.

1. Download or clone this repository.
2. Copy the `discover-beauty/` skill folder into the skills directory supported by your agent.
3. Ask the agent: **“Give me today's little wonder.”**

The exact installation path differs by agent. See your agent's documentation for its supported skills directory and whether it supports scheduled tasks.

### Important: a Skill is not a scheduler

The Skill defines what the agent should do when invoked. It does not independently wake up an agent every morning. Automatic delivery requires a host agent that supports scheduled tasks, startup hooks, or another automation mechanism. Otherwise, invoke it whenever you like.

## Project structure

```text
discover-beauty/
├── SKILL.md
├── LICENSE
├── CONTENT-LICENSE.md
├── README.md
├── CONTRIBUTING.md
├── references/
│   ├── wonders-library.md
│   ├── writing-principles.md
│   └── science-accuracy.md
├── examples/
│   └── sample-morning-wonder.md
└── social/
    └── xiaohongshu-draft.md
```

## Principles

1. **Rare, not merely spectacular.** A tiny ice crystal can be as moving as a volcano.
2. **Romantic, not overwrought.** One precise sentence is better than a pile of adjectives.
3. **Science is the ground beneath the poetry.** Never trade truth for a prettier story.
4. **Invite curiosity, never obligation.** No streaks, scores, guilt, or engagement tricks.
5. **Distinguish documentary reality from imagination.** AI-generated imagery must be labelled as such.

## Licensing

- Skill instructions, templates, and code: [MIT](LICENSE).
- Original editorial content in `references/`, `examples/`, and `social/`: [CC BY 4.0](CONTENT-LICENSE.md), unless otherwise noted.
- Third-party source material and images remain under their own licenses. Links are references, not a grant of image rights.

## Status

**v0.1.2 — source and viewing-audited starter edition.** The library contains 31 distinct starter entries. Scientific wording, source links, viewing regions/seasons, practical observation conditions, and key safety boundaries have received editorial review. This is not a formal peer-reviewed database, live forecast, or guarantee of sightings. See the [source and science audit](references/source-audit.md) and [viewing conditions & safety audit](references/viewing-audit.md).

## Author

Created by **Flora** · Shared as **弗花花**.

## Contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). Add a phenomenon only when you can provide a reliable source, a realistic viewing note, and a fresh line that does not overstate the science.
