# OpenClaw + DeepSeek Deployment

This is the recommended first deployment path for running Discover Beauty as an OpenClaw Agent using the official DeepSeek provider.

**Important:** OpenClaw already has a documented DeepSeek provider and native Skills loader. Do not build a custom Python bridge or duplicate provider plugin for this setup. Use OpenClaw for orchestration, skill loading, tools, scheduling, and delivery; use DeepSeek as the model provider.

## 1. Architecture

```text
Telegram / Discord / another configured channel
                  |
                  v
             OpenClaw Gateway
             |      |      |
             |      |      +-- Automations (daily 07:30)
             |      +--------- Tools (web search, image retrieval if configured)
             +---------------- Skills loader
                                  |
                                  v
                       skills/discover-beauty/
                         SKILL.md
                         PRODUCT.md
                         daily/
                         references/
                                  |
                                  v
                            DeepSeek API
```

OpenClaw loads Agent Skills from its workspace `skills/` directory. The full Discover Beauty folder must remain intact so the instructions and reference files stay together.

## 2. Prerequisites

- OpenClaw installed and its Gateway running.
- A DeepSeek API key from [DeepSeek Platform](https://platform.deepseek.com/).
- A messaging channel configured in OpenClaw if you want the morning letter delivered outside the Control UI.
- A supported DeepSeek model. OpenClaw's current provider catalog includes `deepseek/deepseek-flash` (the current V4.1 Flash model) and `deepseek/deepseek-v4-pro`. Start with Flash for routine daily editions; choose Pro if you prefer to evaluate its output quality and cost for your use case.

## 3. Connect DeepSeek

Use the official OpenClaw provider flow:

```bash
openclaw onboard --auth-choice deepseek-api-key
```

Follow the prompt to enter your API key. Do not paste the key into a chat, a Skill file, a shell command saved in history, or the Git repository.

If your OpenClaw installation does not have the provider plugin installed, install it and restart the Gateway:

```bash
openclaw plugins install @openclaw/deepseek-provider
openclaw gateway restart
```

Select a model:

```bash
openclaw models list --provider deepseek
openclaw models set deepseek/deepseek-flash
```

To use Pro instead:

```bash
openclaw models set deepseek/deepseek-v4-pro
```

Verify the active model and provider:

```bash
openclaw models status
openclaw doctor
```

OpenClaw's provider plugin uses DeepSeek's OpenAI-compatible API at `https://api.deepseek.com`. Prefer the official provider over a hand-written custom provider definition.

## 4. Install Discover Beauty as an OpenClaw Skill

The standard OpenClaw workspace skill directory is `<workspace>/skills/`. The default workspace for a standard local setup is commonly `~/.openclaw/workspace/`; if you changed the workspace during onboarding, use that configured path instead.

Clone the repository directly into that directory:

```bash
mkdir -p ~/.openclaw/workspace/skills
git clone https://github.com/Feifilia/discover-beauty.git \
  ~/.openclaw/workspace/skills/discover-beauty
```

If the folder already exists, update it:

```bash
git -C ~/.openclaw/workspace/skills/discover-beauty pull
```

Do not copy only `SKILL.md`. Keep `PRODUCT.md`, `daily/`, and all relevant `references/` alongside it.

Verify that OpenClaw sees the Skill:

```bash
openclaw skills list
```

If it does not appear, confirm the path and folder name, then refresh Skills in the Control UI or restart the Gateway:

```bash
openclaw gateway restart
```

Start a new session after installation or a Skill update if an existing conversation still has an older Skill snapshot.

## 5. First-run acceptance test

In the OpenClaw chat, run:

```text
/discover-beauty
```

If slash-command discovery is unavailable, send:

```text
Give me today's Discover Beauty Morning Letter. Follow the installed Discover Beauty Skill and use the reference files in its folder.
```

Check that the response:

- Uses the Morning Letter structure: one lead image or a clear image placeholder, title, one poetic sentence, short explanation, realistic encounter note, and sources.
- Keeps documented, reported, and imaginative material distinct.
- Does not invent image URLs, photo permissions, live sightings, or source details.
- Does not claim a recurring delivery has been scheduled.
- Does not imply the 31-entry starter library is a complete 365-day calendar.

### Web research

The OpenClaw DeepSeek provider documents an optional DeepSeek web-search plugin/tool. If you enable it, test that the Agent can return source titles and URLs and can distinguish event date from article publication date. Search results alone are not proof of image reuse rights.

For a production editorial workflow, verify that the selected OpenClaw web tool returns enough source detail for Discover Beauty's source hierarchy. If it does not, configure a separate search/fetch provider or use primary-source URLs. Never silently lower the verification standard.

### Images

A model response is not an image license. For a real documentary hero image, use a configured image/search tool or an approved local asset workflow and preserve the source, creator, license, attribution, event date, and verification status. If provenance or rights are unknown, do not publish the image. AI-generated illustrations must be visibly labelled.

## 6. Schedule the Morning Letter for 7:30 AM

OpenClaw's scheduler belongs to the Gateway. The Gateway must remain running for scheduled jobs to execute.

The product default is 7:30 AM in the recipient's local time zone. Use an IANA timezone and replace the example below with the recipient's actual zone.

Example for Pacific Time:

```bash
openclaw automations create "30 7 * * *" \
  "Prepare today's Discover Beauty Morning Letter. Follow the installed discover-beauty Skill. Use today's date in the recipient's timezone. Read the relevant daily entry and references. Verify any live or time-sensitive claims with credible sources. Keep documented, reported, and imaginative content distinct. Use one documentary image only when its source and reuse rights are verified; otherwise omit the image rather than inventing one. Deliver a calm, concise letter. Do not ask for engagement or send a follow-up reminder." \
  --name "Discover Beauty Morning Letter" \
  --tz "America/Los_Angeles" \
  --announce \
  --channel telegram \
  --to "YOUR_TELEGRAM_CHAT_ID"
```

Replace:
- `America/Los_Angeles` with the recipient's IANA timezone.
- `telegram` with the channel configured in your OpenClaw instance.
- `YOUR_TELEGRAM_CHAT_ID` with the actual recipient or destination ID.

If the job is created inside the target chat, OpenClaw can use that conversation as the destination. For a terminal-created job, configure a destination explicitly or the result may not be deliverable.

The scheduler uses the Gateway host's timezone if `--tz` is omitted. Always set `--tz` explicitly. The CLI also supports `openclaw cron` as an alias for `openclaw automations`; command names can vary slightly across OpenClaw versions, so confirm with `openclaw automations --help`. A cron schedule is not proof that a message was delivered: inspect the job and run history.

Manage and test the job:

```bash
openclaw automations list
openclaw automations show <JOB_ID>
openclaw automations run <JOB_ID> --wait
openclaw automations runs <JOB_ID>
```

To change the schedule or destination, use `openclaw automations edit <JOB_ID>`. To stop it, disable or remove the job. Do not create duplicate jobs when retrying setup.

## 7. Troubleshooting

**Skill not listed**
- Confirm the exact path is `~/.openclaw/workspace/skills/discover-beauty/SKILL.md`.
- Confirm the folder name matches `name: discover-beauty`.
- Run `openclaw skills list`, refresh Skills, or restart the Gateway.

**DeepSeek model not found**
- Run `openclaw plugins list` and `openclaw models list --all --provider deepseek`.
- Install `@openclaw/deepseek-provider` if needed, restart the Gateway, and rerun onboarding.

**Agent cannot use references**
- Confirm the complete repository folder was cloned, not just SKILL.md.
- Start a new session after installing or updating the Skill.
- Ask the Agent to read the specific file from the Skill folder; do not let it invent missing content.

**Morning letter does not arrive**
- Run `openclaw automations list` and `openclaw automations show <JOB_ID>`.
- Check that the Gateway is running, the job is enabled, the timezone is correct, and the channel recipient is valid.
- Inspect run history for `not delivered`, `delivery unknown`, `error`, or `skipped` states.

## 8. Acceptance checklist

- [ ] DeepSeek provider is connected and a supported model is selected.
- [ ] `openclaw models status` shows the expected model.
- [ ] `openclaw skills list` includes `discover-beauty`.
- [ ] Agent can read `PRODUCT.md`, `references/morning-letter.md`, and the selected daily entry.
- [ ] First-run output preserves truth labels and source discipline.
- [ ] Image provenance and rights are not fabricated.
- [ ] A manual scheduled-job run succeeds.
- [ ] Delivery is confirmed in the intended channel.
- [ ] The recurring job is enabled for 7:30 AM in the intended timezone.

## 9. Scope and limitations

This deployment uses OpenClaw's existing provider, Skill loader, tool runtime, and scheduler. Discover Beauty does not ship a custom OpenClaw plugin, a hosted image library, a community feed, or an independent scheduling service.

The repository guide is an implementation recipe. A deployment is only verified after the user completes the checks above in their own OpenClaw environment.
