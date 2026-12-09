#!/usr/bin/env python3
"""Validate the repo before pushing. Standard library only."""
import json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
errors, skills = [], []

def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if km:
            fm[km.group(1)] = km.group(2).strip().strip('"')
    return fm

for sk in sorted((root / "skills").glob("*/SKILL.md")):
    folder = sk.parent.name
    fm = frontmatter(sk.read_text(encoding="utf-8"))
    if fm is None:
        errors.append(f"{sk}: missing frontmatter"); continue
    skills.append(folder)
    if fm.get("name") != folder:
        errors.append(f"{folder}: name '{fm.get('name')}' must equal folder name")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder) or len(folder) > 64:
        errors.append(f"{folder}: name must be lowercase-hyphen, max 64 chars")
    d = fm.get("description", "")
    if not d: errors.append(f"{folder}: missing description")
    if len(d) > 1024: errors.append(f"{folder}: description is {len(d)} chars (max 1024)")
    # check referenced local files
    for ref in re.findall(r"`((?:references|examples)/[^`\s]+)`", sk.read_text(encoding="utf-8")):
        if not (sk.parent / ref).exists():
            errors.append(f"{folder}: referenced file missing: {ref}")

for jf in [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", "skills.sh.json"]:
    try:
        data = json.loads((root / jf).read_text(encoding="utf-8"))
    except Exception as e:
        errors.append(f"{jf}: invalid JSON ({e})"); continue
    if jf == "skills.sh.json":
        listed = [s for g in data["groupings"] for s in g["skills"]]
        for s in listed:
            if s not in skills: errors.append(f"skills.sh.json lists unknown skill: {s}")
        for s in skills:
            if s not in listed: errors.append(f"skills.sh.json missing skill: {s}")

if errors:
    print("FAILED:"); [print(" -", e) for e in errors]; sys.exit(1)
print(f"OK: {len(skills)} skills valid: {', '.join(skills)}")
