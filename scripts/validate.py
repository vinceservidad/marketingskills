"""Check the generated distribution from the repository root."""
import json
import re
import sys
from pathlib import Path

import yaml

errors = []
skills = Path("skills")
router = skills / "00-router"
folders = sorted(p for p in skills.iterdir() if p.is_dir())
expected = {p.name for p in folders}
for folder in folders:
    path = folder / "SKILL.md"
    if not path.is_file():
        errors.append(f"{path}: missing skill file")
        continue
    content = path.read_text(encoding="utf-8")
    header = re.match(r"\A---\n(.*?)\n---\n", content, re.S)
    try:
        data = yaml.safe_load(header[1]) if header else None
    except yaml.YAMLError as exc:
        errors.append(f"{path}: {exc}")
        continue
    if not isinstance(data, dict):
        errors.append(f"{path}: missing or invalid front matter")
        continue
    if data.get("name") != folder.name:
        errors.append(f"{path}: name must match directory")
    description = data.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{path}: missing description")

for path in skills.rglob("*.md"):
    for target in re.findall(r"\]\(([^)#\s]+)", path.read_text(encoding="utf-8")):
        if ":" not in target and not (path.parent / target).exists():
            errors.append(f"{path}: broken link to {target}")

index = router / "references/skills.md"
built = re.findall(r"^\| `([^`]+)` \| built \|", index.read_text(), re.M)
if set(built) != expected - {"00-router"} or len(built) != len(set(built)):
    errors.append(f"{index}: check duplicate rows and mismatches {set(built) ^ (expected - {'00-router'})}")

market = Path(".claude-plugin/marketplace.json")
catalog = json.loads(market.read_text())
listed = [s for plugin in catalog["plugins"] for s in plugin.get("skills", [])]
paths = {f"./{folder}" for folder in folders}
for entry in sorted(paths | set(listed)):
    if entry not in paths or listed.count(entry) != 1:
        errors.append(f"{market}: unknown, missing or duplicate skill {entry}")

for path in map(Path, ["plugin.json", ".claude-plugin/plugin.json",
                       ".cursor-plugin/plugin.json", ".codex-plugin/plugin.json"]):
    manifest = json.loads(path.read_text())
    if manifest.get("version") != catalog["metadata"]["version"]:
        errors.append(f"{path}: version differs from {market}")
    if path.parent != Path(".") and Path(manifest.get("skills", "")) != skills:
        errors.append(f"{path}: expected skills directory ./skills")
    if not manifest["description"].startswith(f"{len(expected)} marketing skills "):
        errors.append(f"{path}: expected {len(expected)} marketing skills")

if errors:
    sys.exit("\n".join(errors))
print(f"Validated {len(expected)} skills, local links, router index and plugin manifests.")
