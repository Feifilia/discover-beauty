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

## 2. Install in ChatGPT or a compatible agent

### ChatGPT desktop / Skills-enabled ChatGPT

ChatGPT standalone Skills are currently available only to eligible Business, Enterprise, Healthcare, and Edu accounts, subject to workspace settings. The upload flow is documented by OpenAI. If your account has access:

1. Download the repository ZIP and unzip it.
2. Open the `discover-beauty` folder and create a ZIP containing the Skill package files: `SKILL.md`, `PRODUCT.md`, `references/`, `daily/`, `examples/`, and `agents/` (if present). Do not include repository-only files such as `.git/`.
3. In ChatGPT, open **Plugins → Skills** (the exact navigation may vary by rollout), choose **Add → Upload from your computer**, and upload the ZIP.
4. Confirm that Discover Beauty appears in your Skills list, then start a new chat and ask `Give me today's little wonder.`

If you use a Free, Go, Plus, or Pro personal account and do not see Skills, this is an availability limitation, not an installation error. ChatGPT web/mobile access for broader audiences requires distributing the Skill through a compatible Plugin; this GitHub repository alone is not a Plugin listing or a ChatGPT web/mobile install button.

### Codex / Claude Code / other compatible agents

The Agent Skills standard does not mandate one universal installation path. Follow the current documentation for your agent.

Common locations include:

| Environment | Common location / method |
|---|---|
| Claude Code | `~/.claude/skills/discover-beauty/` for personal use, or `.claude/skills/discover-beauty/` in a project |
| Codex | `~/.agents/skills/discover-beauty/` for personal use, or `.agents/skills/discover-beauty/` inside a project |
| Other Agent Skills-compatible clients | Use that client's documented skills directory or import flow |

For Codex, clone the repository and copy the complete folder into `~/.agents/skills/`. For Claude Code, use `~/.claude/skills/`. In both cases, keep the full folder and refresh/restart the client if needed.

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

## 5. Troubleshooting

- **The agent does not recognize the Skill:** confirm that the complete folder is in a supported skills directory, the folder is named `discover-beauty`, and the client has reloaded its skills.
- **The answer lacks the project style or sources:** confirm that the full folder was copied, including `references/` and `daily/`.
- **No morning message arrives:** check whether the host supports scheduled delivery and whether you created and enabled a task. The Skill itself cannot send messages.
- **The agent cannot read local reference files:** that client may not expose installed skill resources to the model. Consult its documentation or provide the relevant reference files in the supported way.

## Compatibility note

Agent Skills is an open format, not a guarantee that every client implements every feature identically. The core instructions and editorial resources are portable; scheduling, file access, image display, and other host-specific features depend on the client.
