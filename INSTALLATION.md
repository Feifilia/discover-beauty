# Installation Guide

Discover Beauty is an open Agent Skill in the portable `SKILL.md` folder format. It is designed for agents that support the Agent Skills open standard. The standard defines the skill package format; each agent decides where skills are installed and how they are loaded.

## 1. Download

- Open the [Discover Beauty repository](https://github.com/Feifilia/discover-beauty).
- Select **Code → Download ZIP**, then unzip the archive.
- Keep the complete `discover-beauty` folder together. Do not copy only `SKILL.md`: the instructions refer to supporting files in `references/` and `daily/`.

You can also clone the repository:

```bash
git clone https://github.com/Feifilia/discover-beauty.git
```

## 2. Install in ChatGPT, Claude, or Codex

### ChatGPT desktop (standalone Skills)

Standalone Skills are available in the ChatGPT desktop app for eligible users, subject to product rollout and workspace settings.

1. Download the repository ZIP and unzip it.
2. ZIP the complete `discover-beauty/` folder so the archive contains the folder at its top level. Keep `SKILL.md`, `PRODUCT.md`, `references/`, `daily/`, `examples/`, and `agents/` together. Exclude repository-only files such as `.git/`.
3. In the ChatGPT desktop app, open **Skills** in the sidebar and use the upload/add flow to upload the ZIP.
4. Wait for the safety scan and approval. Enable Discover Beauty, then ask: `Give me today's little wonder.`

Standalone Skills are not available in every personal account or workspace. If you do not see Skills, check your account eligibility and workspace settings.

### ChatGPT web and mobile

A GitHub repository or standalone Skill ZIP does not by itself install a Skill into ChatGPT web/mobile. To distribute the experience across ChatGPT web, desktop, mobile, and Codex, package it as a **Plugin** and submit it through the applicable review and publishing process. Public publishing of skills-only plugins is currently limited to selected publishers. See the [OpenAI plugin architecture guide](https://developers.openai.com/plugins/concepts/plugins).

### Claude (web)

Custom Skills can be uploaded on supported Claude plans when code execution and file creation are enabled:

1. Download and unzip the repository.
2. ZIP the complete `discover-beauty/` folder so the ZIP contains that folder at its top level (not just loose files).
3. In Claude, open **Plugins** (or **Customize → Skills**, depending on the interface), choose **Add → Upload plugin / Upload a skill**, and select the ZIP. Claude's current documentation lists Free, Pro, Max, Ultra, Team, and Enterprise plans, subject to feature availability and organization settings.
4. Enable Discover Beauty in your Skills list and test it with `Give me today's little wonder.`

### Codex and Claude Code (local)

Clone the repository, then copy the complete `discover-beauty` folder into the relevant user-level or project-level directory:

Common locations include:

| Environment | Common location / method |
|---|---|
| Claude Code | `~/.claude/skills/discover-beauty/` for personal use, or `.claude/skills/discover-beauty/` in a project |
| Codex | `~/.agents/skills/discover-beauty/` for personal use, or `.agents/skills/discover-beauty/` inside a project |
| Other Agent Skills-compatible clients | Use that client's documented skills directory or import flow |

```bash
# Codex — personal installation
mkdir -p ~/.agents/skills
cp -R discover-beauty ~/.agents/skills/

# Claude Code — personal installation
mkdir -p ~/.claude/skills
cp -R discover-beauty ~/.claude/skills/
```

For project-only installation, use `.agents/skills/discover-beauty/` (Codex) or `.claude/skills/discover-beauty/` (Claude Code) inside the project repository. Keep the full folder. Codex detects changes automatically; restart if it does not appear. In Claude Code, run `/skills` or `/reload-skills` to check discovery.

After installation, restart or refresh the agent session if the client requires it.

## 3. Try your first Morning Letter

Ask your agent:

> Give me today's little wonder.

You can also try:

- Surprise me with a wonder I may never have heard of.
- Show me something quiet from the ocean.
- Tell me a little more about today's wonder.

The first release includes a 31-entry starter library and the Day 001 nacreous-clouds story. It is not a completed 365-day calendar.

## 4. About the 7:30 AM morning delivery

The recommended default is 7:30 AM in the recipient's local time zone. **Installing this Skill does not create a scheduled task.**

To receive an automatic Morning Letter, your host agent must support scheduled tasks or an equivalent automation feature. Create the schedule in that host, using the prompt:

> Give me today's Discover Beauty Morning Letter. Follow the installed Discover Beauty skill. Use my local date and time zone.

If your agent does not support scheduled tasks, simply ask for today's wonder whenever you want. No reminder or streak is required.

## 5. Visual edition (2027-01) — scheduled six-page delivery in DSH

The repository also ships the **2027-01 visual edition**: a daily 1254×1254 six-page sheet. It is more than a Skill file: it contains ready images, a manifest, per-day content, credits and QA. The complete instructions are in [`visual-edition/INSTALL.md`](visual-edition/INSTALL.md); the short version:

**Fastest path (one command):**

```bash
cd visual-edition
./install.sh ~/Documents/DiscoverBeauty
```

This copies the delivery folder and production kit to the target and writes a ready-to-paste `dsh-task-prompt.txt` with the target's absolute paths. Then create the DSH task (step 4 below) and paste that file. Add `--link` to symlink instead of copy (for git-clone users who will run `git pull`); `--force` overwrites an existing install.

**Manual path:**

1. Copy `visual-edition/daily/` into your workspace as `discover-beauty-daily/` (or keep the `visual-edition/` folder and adjust the prompt paths).
2. Optional: copy `visual-edition/production-kit/` as `discover-beauty-handoff-31days/` if you want to produce the not-yet-ready days. All 31 days of text content are already in `visual-edition/daily/content/`, so the text fallback works without the kit.
3. Open `discover-beauty-daily/DSH_VISUAL_EDITION_PROMPT.md`, copy the **production prompt**, and replace any absolute paths with your own workspace path.
4. In DSH → Automation, create a daily 07:30 (Asia/Shanghai) task, first run 2027-01-01 07:30, target **new session**, and paste the prompt.
5. Activate it. Ready days (`ready=true` in `manifest.json`) deliver the six-page visual; not-yet-ready days deliver a short text-only version from that day's content and say it will update automatically.

**Default behavior after installing v0.3.0:** when the Skill is loaded by an agent that can read and display local images and `visual-edition/daily/manifest.json` is present, daily wonder requests use the visual edition by default. If the host cannot display local images, the Skill falls back to the Morning Letter text experience and says where the visual files are. DSH is the host validated end to end for scheduled visual delivery.

**Upgrades are manual — there is no auto-upgrade.** DSH reads local files only; a GitHub update never overwrites an installed copy. Clone users run `git pull --ff-only`; ZIP/Skill users re-download or re-upload. With `--link` installs, `git pull` updates linked files, but you still run the pull yourself. See [`UPGRADING.md`](UPGRADING.md).

After launch, add or replace a day by updating `visual-edition/daily/YYYY-MM-DD/` and `manifest.json` (or use `_tools/register_day.py`) — no prompt change or re-activation needed. See [`visual-edition/UPDATE.md`](visual-edition/UPDATE.md).

Status: 2027-01-01 to 2027-01-14 are ready; 2027-01-15 to 2027-01-31 are being produced day by day. The full 31-day **visual** set is not complete yet; the 31-day **content** is complete. Do not describe it as a finished 31-day visual set until every day in `manifest.json` is `ready=true`.

> Host note: this visual delivery mode was tested on DSH (desktop/web with scheduled tasks and local image display). Other clients may read the Skill and text content, but local image rendering and scheduled delivery depend on the host. ChatGPT/Claude/Codex Skill uploads are not automatically visual-edition installers.

## 6. Troubleshooting

- **The agent does not recognize the Skill:** confirm that the complete folder is in a supported skills directory, the folder is named `discover-beauty`, and the client has reloaded its skills.
- **The answer lacks the project style or sources:** confirm that the full folder was copied, including `references/` and `daily/`.
- **No morning message arrives:** check whether the host supports scheduled delivery and whether you created and enabled a task. The Skill itself cannot send messages.
- **The agent cannot read local reference files:** that client may not expose installed skill resources to the model. Consult its documentation or provide the relevant reference files in the supported way.

## Compatibility note

Agent Skills is an open format, not a guarantee that every client implements every feature identically. The core instructions and editorial resources are portable; scheduling, file access, image display, and other host-specific features depend on the client.
