# Upgrading Discover Beauty

## Short answer: no auto-upgrade

Discover Beauty is distributed as a **folder you install or copy**, not as an auto-updating app. Updating the GitHub repository will **not** overwrite an existing installed copy. The DSH visual-delivery task is deliberately read-only and local-file based: it does not run `git pull`, does not fetch from GitHub, and does not phone home. That keeps daily delivery offline and predictable.

| How you installed | How to get v0.3.0 / later updates |
|---|---|
| ZIP / install package copied to a folder | Download the new package and re-run `./install.sh <target> --force` (this overwrites `discover-beauty-daily/` and `discover-beauty-handoff-31days/`; back up any hand edits first), or copy the updated folders yourself |
| `git clone` + `--link` install | In the clone: `git pull --ff-only`. The linked `daily/` and `production-kit/` files update. **You** must run the pull; nothing does it automatically unless you configure your own reminder/cron/automation. |
| `git clone` + copy install | `git pull --ff-only`, then re-run `visual-edition/install.sh <target> --force` |
| DSH task prompt only (you kept the repo in place and pointed paths at it) | `git pull --ff-only`; prompt paths unchanged; next 07:30 run reads new files. Adding/replacing a day normally needs no prompt change. |
| ChatGPT / Claude / Codex Skill upload | Re-upload the new ZIP (or replace the skill folder). These hosts do not auto-upgrade an uploaded Skill. |
| Old v0.2.x text-only Skill | Install v0.3.0 using the method above. The old copy will not turn into the visual edition by itself. If a host has both old and new copies, remove/replace the old one and reload the host's skills. |

## After upgrading

1. Check the version: `SKILL.md` frontmatter `version: "0.3.0"`; `visual-edition/STATUS.json` (`built_at`, `version`); `git -C discover-beauty log -1`.
2. Run the validator: `python3 scripts/validate_skill.py` (expect `PASS`).
3. Verify ready days: read `visual-edition/daily/manifest.json` — only `ready=true` days are finished; the rest have content for text fallback and are produced day by day.
4. If you use the DSH task, no re-activation is needed when paths are unchanged. Test with a one-off task or wait for the next 07:30 run.
5. Re-check `visual-edition/UPDATE.md` for adding/replacing a day and for post-launch updates.

## Want the closest thing to automatic updates?

Use a git clone with the `--link` installer and set up **your own** periodic update, for example a daily pre-07:00 `git pull --ff-only` in the clone. This is opt-in and user-managed. We do not put `git pull` inside the scheduled delivery prompt because a merge conflict, network outage, or unreviewed upstream change should not silently affect the morning letter.

## Why not force auto-upgrade?

- Content and image licences/attribution can change between releases; users should see what they install.
- A daily visual task should work offline and survive GitHub/network outages.
- Hosts (ChatGPT, Claude, DSH, Codex, etc.) install Skills differently; none of them guarantees auto-sync of a copied folder.
- If you need managed rollouts, package the release (ZIP / internal registry) and push updates through your own distribution channel.
