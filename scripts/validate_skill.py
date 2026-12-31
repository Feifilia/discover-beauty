#!/usr/bin/env python3
"""Dependency-free smoke checks for the Discover Beauty Agent Skill package."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

def require(condition, message):
    if not condition:
        errors.append(message)

skill_path = ROOT / "SKILL.md"
require(skill_path.is_file(), "Missing SKILL.md")
if skill_path.is_file():
    raw = skill_path.read_text(encoding="utf-8")
    require(raw.startswith("---\n"), "SKILL.md must start with YAML frontmatter")
    parts = raw.split("---", 2)
    require(len(parts) == 3, "SKILL.md frontmatter must close with ---")
    if len(parts) == 3:
        front = parts[1]
        name = re.search(r"(?m)^name:\s*['\"]?([^'\"\n]+)", front)
        desc = re.search(r"(?m)^description:\s*(.+)$", front)
        require(bool(name), "Frontmatter must define name")
        require(bool(desc), "Frontmatter must define description")
        if name:
            value = name.group(1).strip()
            require(value == "discover-beauty", "Skill name must match folder/package name")
            require(len(value) <= 64 and bool(re.fullmatch(r"[a-z0-9-]+", value)),
                    "Skill name must be <=64 chars and use lowercase letters, digits, hyphens")
        if desc:
            value = desc.group(1).strip().strip('"')
            require(1 <= len(value) <= 1024, "Description must be 1–1024 characters")

required = [
    "PRODUCT.md", "INSTALLATION.md", "LICENSE", "CONTENT-LICENSE.md",
    "references/content-architecture.md", "references/morning-letter.md",
    "references/science-accuracy.md", "references/wonders-library.md",
    "references/writing-principles.md", "daily/001-nacreous-clouds.md",
    "agents/openai.yaml",
]
for item in required:
    require((ROOT / item).is_file(), f"Missing required package file: {item}")

link_re = re.compile(r"!?[^\[]*\[[^\]]*\]\(([^)]+)\)")
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    content = md.read_text(encoding="utf-8")
    for target in link_re.findall(content):
        target = target.strip().split("#", 1)[0]
        if not target or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
            continue
        # Installed-prompt examples use absolute host paths (e.g. /Users/...);
        # they refer to a user's installed copy, not to files inside the repo.
        if target.startswith("/") or target.startswith("~"):
            continue
        # Prompt templates contain example paths such as YYYY-MM-DD/cover.png;
        # these are placeholders for the installed copy, not repository links.
        if "YYYY-MM-DD" in target:
            continue
        path = (md.parent / target).resolve()
        require(path.exists(), f"Broken local link in {md.relative_to(ROOT)}: {target}")

if errors:
    print("Discover Beauty validation: FAILED")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("Discover Beauty validation: PASS")
print("Checked Skill frontmatter, required package files, and local Markdown links.")
