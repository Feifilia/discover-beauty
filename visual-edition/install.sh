#!/usr/bin/env bash
# Discover Beauty · 2027-01 visual edition installer (DSH delivery)
# Usage:
#   ./install.sh [TARGET_DIR] [--link] [--force]
#   ./install.sh --help
#
# Default: copies daily/ and production-kit/ into TARGET_DIR and writes a
# ready-to-paste DSH prompt with the target's absolute paths.
# --link: symlink instead of copy (for git-clone users who want `git pull` to
#         update the assets in place; still not fully automatic — you must pull).
# --force: allow overwriting existing discover-beauty-daily / discover-beauty-handoff-31days
#          in the target.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_DAILY="$SCRIPT_DIR/daily"
SRC_KIT="$SCRIPT_DIR/production-kit"
TARGET=""
LINK=0
FORCE=0

usage() {
  cat <<'EOF'
Discover Beauty · 2027-01 visual edition installer

Usage:
  ./install.sh [TARGET_DIR] [--link] [--force]

  TARGET_DIR   Where to install (default: $HOME/Documents/DiscoverBeauty)
  --link       Symlink daily/ and production-kit/ instead of copying.
               Useful for git-clone users: `git pull` then updates the linked files.
               (You still have to run `git pull`; there is no automatic updater.)
  --force      Overwrite existing discover-beauty-daily / discover-beauty-handoff-31days
               in TARGET_DIR.
  --help       Show this help.

After install:
  1. Open TARGET_DIR/dsh-task-prompt.txt and copy its contents.
  2. In DSH → Automation, create a daily 07:30 (Asia/Shanghai) task,
     first run 2027-01-01 07:30, target = new session; paste the prompt.
  3. Activate the task.
  4. Read TARGET_DIR/INSTALLED_README.md for status and update instructions.

No API key or server is required. Delivery reads local files only.
EOF
}

for arg in "$@"; do
  case "$arg" in
    --help|-h) usage; exit 0 ;;
    --link) LINK=1 ;;
    --force) FORCE=1 ;;
    -*) echo "Unknown option: $arg" >&2; usage; exit 2 ;;
    *) if [ -n "$TARGET" ]; then echo "Only one TARGET_DIR is allowed." >&2; exit 2; fi; TARGET="$arg" ;;
  esac
done

if [ ! -d "$SRC_DAILY" ] || [ ! -d "$SRC_KIT" ]; then
  echo "ERROR: cannot find daily/ and production-kit/ next to install.sh ($SCRIPT_DIR)." >&2
  echo "Run this script from the extracted install package or from discover-beauty/visual-edition/." >&2
  exit 1
fi

if [ -z "$TARGET" ]; then
  TARGET="$HOME/Documents/DiscoverBeauty"
fi
mkdir -p "$TARGET"
TARGET="$(cd "$TARGET" && pwd)"

# Refuse to install into the package itself.
if [ "$TARGET" = "$SCRIPT_DIR" ]; then
  echo "ERROR: TARGET_DIR must not be the package directory itself." >&2
  exit 1
fi

DEST_DAILY="$TARGET/discover-beauty-daily"
DEST_KIT="$TARGET/discover-beauty-handoff-31days"

for dest in "$DEST_DAILY" "$DEST_KIT"; do
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    if [ "$FORCE" -ne 1 ]; then
      echo "ERROR: $dest already exists. Use --force to overwrite, or choose a new TARGET_DIR." >&2
      exit 1
    fi
    rm -rf "$dest"
  fi
done

if [ "$LINK" -eq 1 ]; then
  ln -s "$SRC_DAILY" "$DEST_DAILY"
  ln -s "$SRC_KIT" "$DEST_KIT"
  MODE="symlink (run 'git pull' in the repo to update; not automatic)"
else
  cp -R "$SRC_DAILY" "$DEST_DAILY"
  cp -R "$SRC_KIT" "$DEST_KIT"
  MODE="copy (re-run this script after updating the package)"
fi

python3 - "$SCRIPT_DIR" "$TARGET" <<'PY'
import json
import re
import sys
from pathlib import Path

script_dir = Path(sys.argv[1])
target = Path(sys.argv[2])
prompt_md = script_dir / "daily" / "DSH_VISUAL_EDITION_PROMPT.md"
text = prompt_md.read_text(encoding="utf-8")
section = text.split("## 生产 prompt", 1)[1]
m = re.search(r"```text\n(.*?)\n```", section, re.S)
if not m:
    raise SystemExit("ERROR: could not find the production prompt block in DSH_VISUAL_EDITION_PROMPT.md")
prompt = m.group(1)
prompt = prompt.replace("/Users/floraxu/Documents/观屹", str(target))
(target / "dsh-task-prompt.txt").write_text(prompt + "\n", encoding="utf-8")

manifest = json.loads((target / "discover-beauty-daily" / "manifest.json").read_text(encoding="utf-8"))
ready = sorted(k for k, v in manifest["days"].items() if v.get("ready"))
pending = sorted(k for k, v in manifest["days"].items() if not v.get("ready"))

installed_readme = f"""# Discover Beauty · 2027-01 visual edition — installed

Installed at: `{target}`

- `discover-beauty-daily/` — DSH delivery mirror (manifest + ready days + all 31 content JSON + prompt + QA)
- `discover-beauty-handoff-31days/` — production kit (visual spec, templates, references)
- `dsh-task-prompt.txt` — the production prompt with paths already set to this installation (copy this into DSH)
- `DSH_VISUAL_EDITION_PROMPT.installed.md` — same prompt with background notes

## Status at install time

- Ready visual days: **{len(ready)} / 31** — {", ".join(ready) if ready else "(none)"}
- Pending visual days: {", ".join(pending) if pending else "(none)"}
- All 31 days of **content** are present in `discover-beauty-daily/content/YYYY-MM-DD.json`.
- If a day's visuals are not ready when DSH runs, the task sends a short **text-only** version from that day's content and says the visual edition will update automatically. It never reuses old images or redraws them.

## Next step

1. Open `dsh-task-prompt.txt` and copy all of it.
2. In DSH → **Automation**, create a task:
   - title: `Discover Beauty Morning Letter`
   - schedule: daily **07:30 Asia/Shanghai**, first run **2027-01-01 07:30** (or your chosen start)
   - target: **new session**
   - paste the prompt and activate.
3. If you prefer to schedule from today's date instead, adjust the rrule; the prompt uses the Asia/Shanghai date.

## Updating (important — no auto-upgrade)

DSH reads local files only. Updating the GitHub repository will **not** automatically update this installation.

- If installed with `--link` from a git clone: run `git pull --ff-only` in the repo. The linked daily/ files update; the DSH task needs no change.
- If installed by copy: re-run the installer with `--force` (or copy the updated `daily/` and `production-kit/` yourself), then keep the same task.
- ChatGPT/Claude Skill uploads: re-upload the new ZIP; hosts do not auto-upgrade installed Skills.
- After updating, the prompt usually does not need to change; no re-activation is needed.
"""
(target / "INSTALLED_README.md").write_text(installed_readme, encoding="utf-8")

print("Target:", target)
print("Ready visual days:", len(ready), "of 31")
print("  ready:  ", ", ".join(ready) if ready else "(none)")
print("  pending:", ", ".join(pending) if pending else "(none)")
print("Prompt written:", target / "dsh-task-prompt.txt")
PY

cat <<EOF

Installed with: $MODE
- daily: $DEST_DAILY
- production kit: $DEST_KIT

Next:
  1) Copy the prompt from: $TARGET/dsh-task-prompt.txt
  2) DSH → Automation → new daily 07:30 (Asia/Shanghai) task → paste prompt → activate
  3) Status and update notes: $TARGET/INSTALLED_README.md

Auto-upgrade: NO. DSH reads local files only; GitHub updates never overwrite your copy.
  - copy mode: re-run this installer with --force after updating the package
  - --link mode (git clone): run 'git pull --ff-only' in the repo yourself
EOF
