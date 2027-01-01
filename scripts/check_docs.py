"""Fail when repertoire.yaml, the skills and the docs disagree."""

import re
import sys
from pathlib import Path

import yaml

root = Path(__file__).resolve().parent.parent
skills = yaml.safe_load((root / "repertoire.yaml").read_text())["catalog"]["skills"]
table = dict(re.findall(r"^\| `([^`]+)` \| (\d+\.\d+\.\d+) \|", (root / "docs/skills.md").read_text(), re.M))
readme = (root / "README.md").read_text()
problems = []

folders = {path.parent.name for path in root.glob("skills/*/SKILL.md")}
if folders != set(skills):
    problems.append(f"repertoire.yaml lists {sorted(skills)}, skills/ has {sorted(folders)}")
if set(table) != set(skills):
    problems.append(f"docs/skills.md lists {sorted(table)}, repertoire.yaml has {sorted(skills)}")

for name, entry in skills.items():
    manifest = root / entry["path"] / "SKILL.md"
    if not manifest.is_file():
        problems.append(f"{name}: {manifest.relative_to(root)} is missing")
        continue
    front = yaml.safe_load(manifest.read_text().split("---\n")[1])
    version = front.get("metadata", {}).get("version")
    if front.get("name") != name:
        problems.append(f"{name}: SKILL.md is named {front.get('name')}")
    if version != table.get(name):
        problems.append(f"{name}: SKILL.md is {version}, docs/skills.md says {table.get(name)}")
    if f"| `{name}` |" not in readme:
        problems.append(f"{name}: missing from the README table")
    for instruction in entry.get("instructions", {}).get("agents", []):
        if not (root / instruction["source"]).is_file():
            problems.append(f"{name}: {instruction['source']} is missing")

if problems:
    sys.exit("\n".join(problems))
print(f"{len(skills)} skills agree with the catalog and the docs.")
