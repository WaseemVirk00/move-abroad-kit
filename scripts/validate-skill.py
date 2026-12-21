#!/usr/bin/env python3
"""Validate the structure of the move-abroad-kit repository.

Checks:
- every skills/*/SKILL.md has frontmatter with name (matching its folder) and description
- relative paths named in backticks inside SKILL.md (templates/..., references/...) exist
- every references/**/*.md (except _template.md) has 'Last verified: YYYY-MM-DD' near the top
- country and scholarship files have a Status line and an https link to an official source
- country files keep to the required sections
- plugin.json and marketplace.json are valid JSON; CHANGELOG mentions the version
- every commands/*.md has a description in its frontmatter
Exit code 1 if anything fails.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if __import__("os").name == "nt" and not str(ROOT).startswith("\\\\?\\"):
    ROOT = Path("\\\\?\\" + str(ROOT))  # allow paths over 260 characters on Windows
PLUGIN = ROOT / "plugin"
errors = []
COUNTRY_SECTIONS = ["## Routes", "## Documents from your home country", "## Scams and gotchas", "## Official sources"]


def err(msg):
    errors.append(msg)


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip()
    return data


skills_dir = PLUGIN / "skills"
skill_files = sorted(skills_dir.glob("*/SKILL.md"))
if not skill_files:
    err("no skills/*/SKILL.md found")
for sk in skill_files:
    fm = frontmatter(sk)
    folder = sk.parent.name
    if fm is None:
        err(f"{sk.relative_to(ROOT)}: missing frontmatter")
        continue
    if fm.get("name") != folder:
        err(f"{sk.relative_to(ROOT)}: name '{fm.get('name')}' must equal folder '{folder}'")
    if not fm.get("description"):
        err(f"{sk.relative_to(ROOT)}: missing description")
    text = sk.read_text(encoding="utf-8")
    for ref in re.findall(r"`((?:templates|references)/[^`\s]+)`", text):
        if any(c in ref for c in "<>{}*"):
            continue
        if not (sk.parent / ref).exists():
            err(f"{sk.relative_to(ROOT)}: referenced path not found: {ref}")

for md in skills_dir.glob("*/references/**/*.md"):
    if md.name == "_template.md":
        continue
    rel = md.relative_to(ROOT).as_posix()
    text = md.read_text(encoding="utf-8")
    head = "\n".join(text.splitlines()[:6])
    if not re.search(r"Last verified:\s*\d{4}-\d{2}-\d{2}", head):
        err(f"{rel}: missing 'Last verified: YYYY-MM-DD' near the top")
    if "/countries/" in rel or rel.endswith("/scholarships.md") or "/points/" in rel:
        if not re.search(r"^Status:\s*(starter|reviewed)", head, re.M):
            err(f"{rel}: needs 'Status: starter|reviewed'")
        if not re.search(r"https://", text):
            err(f"{rel}: needs at least one official https link")
    if "/countries/" in rel:
        for s in COUNTRY_SECTIONS:
            if s not in text:
                err(f"{rel}: missing section '{s}'")

for cmd in sorted((PLUGIN / "commands").glob("*.md")):
    fm = frontmatter(cmd)
    if not fm or not fm.get("description"):
        err(f"{cmd.relative_to(ROOT)}: missing description frontmatter")

version = None
try:
    data = json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    version = data.get("version")
    if not version:
        err("plugin/.claude-plugin/plugin.json: missing version")
except Exception as e:  # noqa: BLE001
    err(f"plugin/.claude-plugin/plugin.json invalid: {e}")
try:
    json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
except Exception as e:  # noqa: BLE001
    err(f".claude-plugin/marketplace.json invalid: {e}")

changelog = ROOT / "CHANGELOG.md"
if version and (not changelog.exists() or f"[{version}]" not in changelog.read_text(encoding="utf-8")):
    err(f"CHANGELOG.md has no entry for version {version}")

# Plugin directory: community plugins may only contain Markdown, text, JSON, YAML, images and a plain SVG icon
ALLOWED = {".md", ".txt", ".json", ".yml", ".yaml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".svg"}
for f in PLUGIN.rglob("*"):
    if f.is_file():
        relp = f.relative_to(ROOT).as_posix()
        if f.name != "LICENSE" and f.suffix.lower() not in ALLOWED:
            err(f"{relp}: file type not allowed in the plugin folder by the Claude plugin directory")
        elif f.suffix.lower() != ".svg" and f.name != "LICENSE" and f.suffix.lower() in {".md", ".txt", ".json", ".yml", ".yaml"} and f.read_text(encoding="utf-8").startswith("#!"):
            err(f"{relp}: starts with #!")
# Directory update rule: images must stay exactly as in the live version or be removed. This plugin ships none.
IMAGES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".svg"}
for f in PLUGIN.rglob("*"):
    if f.is_file() and f.suffix.lower() in IMAGES:
        err(f"{f.relative_to(ROOT).as_posix()}: no images in plugin/ (the directory refuses updates that change images)")
if "icon" in json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")):
    err("plugin.json: remove 'icon' (no image is shipped)")
for name in ("README.md", "LICENSE"):
    if not (PLUGIN / name).exists():
        err(f"plugin/{name} is required by the Claude plugin directory")

if errors:
    print("validate-skill: FAILED")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"validate-skill: OK ({len(skill_files)} skill(s), version {version})")
