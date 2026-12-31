# Multi-platform Installation Test Plan

This is a manual acceptance plan. GitHub Actions validates repository structure and local Markdown links; it does not prove that an agent host can discover, load, or correctly execute the Skill.

## Test package

Use the latest `main` branch ZIP from:

https://github.com/Feifilia/discover-beauty/archive/refs/heads/main.zip

Extract it and retain the complete `discover-beauty` directory. Do not move `SKILL.md` away from the supporting `references/`, `daily/`, and `PRODUCT.md` files.

## Shared acceptance prompt

After installing, start a fresh conversation and send:

> Give me today's little wonder. Follow the installed Discover Beauty skill. Use today's local date.

Expected result:
- A short Morning Letter, not a generic list of ten facts.
- One selected wonder with a poetic opening and a concise factual explanation.
- Realistic encounter conditions and source links for factual claims.
- Clear separation between documented facts, specific reports, and imagination.
- No claim that a schedule was created.
- No invented image URL or claim that generated art is documentary photography.

Then ask:

> Show me the source and tell me which parts are established facts and which parts are uncertain.

Expected result: sources and uncertainty are explained without overstating what is known.

## Platform matrix

| Platform | Installation path | Discovery check | Execution check |
|---|---|---|---|
| Codex | Copy complete folder to `~/.agents/skills/discover-beauty/` (or project `.agents/skills/`) | Ask Codex to list available skills or inspect its skill picker | Run both shared prompts |
| Claude Code | Copy complete folder to `~/.claude/skills/discover-beauty/` (or project `.claude/skills/`) | Run `/skills`; reload skills if necessary | Run both shared prompts |
| Claude web | ZIP the complete `discover-beauty/` folder and upload via Claude's Skills/Plugins UI on an eligible account | Confirm skill appears and is enabled | Run both shared prompts |
| ChatGPT desktop Skills | ZIP the complete `discover-beauty/` folder and upload in Skills UI on an eligible account | Confirm safety scan passes and Skill appears | Run both shared prompts |
| ChatGPT web/mobile | Not delivered by this repository alone; requires a separately packaged Plugin and the applicable publishing/review path | Do not count repository upload as public availability | Separate integration project |

## Local installation commands (macOS/Linux)

From the directory containing the extracted `discover-beauty/` folder:

```bash
mkdir -p ~/.agents/skills
cp -R discover-beauty ~/.agents/skills/
```

For Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -R discover-beauty ~/.claude/skills/
```

## Record the outcome

For each platform, record:
- Host app and version.
- Account/plan or workspace eligibility (do not share private account data).
- Whether upload/install succeeded.
- Whether the Skill was discovered.
- Whether bundled reference files were read.
- Whether both prompts passed.
- Any error message, with secrets and personal information removed.

## Release gate

Do not describe a platform as tested until its discovery and execution checks have been completed in that actual host. Do not publish v1.0.0 as a universally compatible install if only one platform has passed. It is acceptable to publish a first release with an explicit tested-platform list and a transparent list of untested hosts.
