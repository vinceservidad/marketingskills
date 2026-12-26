"""Check the generated distribution from the repository root."""
import json
import re
import sys
from pathlib import Path

# The source generator already validates front matter before copying each skill.
# Its build image has only the Python standard library.
generated = sys.argv[1:] == ["--generated"]
if not generated:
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
    if generated:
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

readme = Path("README.md").read_text()
if not readme.startswith("# MKT Skills\n"):
    errors.append("README.md: expected the public brand heading '# MKT Skills'")
if "https://mktskills.com" not in readme:
    errors.append("README.md: expected a link to https://mktskills.com")
if "https://mktskills.com/mcp" not in readme.splitlines():
    errors.append("README.md: expected the canonical MCP URL on its own line")
if "python3 scripts/validate.py" not in readme:
    errors.append("README.md: missing local validation instructions")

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
