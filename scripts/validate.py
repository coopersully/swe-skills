# /// script
# requires-python = ">=3.10"
# dependencies = ["PyYAML>=6,<7"]
# ///
"""Validate this repository's portable skill packages without external API calls."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parents[1]


def validate():
    errors = []
    skills = sorted((ROOT / "skills").iterdir())
    for directory in skills:
        if not directory.is_dir():
            errors.append(f"Unexpected non-directory in skills: {directory.name}")
            continue
        entry = directory / "SKILL.md"
        if not entry.is_file():
            errors.append(f"{directory.name}: missing SKILL.md")
            continue
        text = entry.read_text()
        match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
        if not match:
            errors.append(f"{directory.name}: missing YAML frontmatter")
            continue
        try:
            metadata = yaml.safe_load(match.group(1))
        except yaml.YAMLError as error:
            errors.append(f"{directory.name}: invalid YAML: {error}")
            continue
        if not isinstance(metadata, dict):
            errors.append(f"{directory.name}: frontmatter must be a mapping")
            continue
        name = metadata.get("name")
        if name != directory.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", str(name)) or len(str(name)) > 64:
            errors.append(f"{directory.name}: invalid or mismatched name")
        description = metadata.get("description")
        if not isinstance(description, str) or not description.strip() or len(description) > 1024:
            errors.append(f"{directory.name}: invalid description")
        if not text[match.end():].strip():
            errors.append(f"{directory.name}: empty instructions")

    for path in sorted((ROOT / "skills").rglob("*")):
        if not path.is_file() or path.suffix not in {".md", ".py", ".yaml"}:
            continue
        text = path.read_text()
        # This explicitly personal skill names its operator; private paths and
        # unrelated source-project identifiers remain prohibited everywhere.
        personal_host_skill = path.relative_to(ROOT / "skills").parts[0] == "mac-mini-hosting"
        identity_pattern = r"occupi|\bOCC-\d|/Users/|C0AN1UVNBGW|U0A9UT3KR7A"
        if not personal_host_skill:
            identity_pattern += r"|\bCooper\b"
        if re.search(identity_pattern, text, re.I):
            errors.append(f"{path.relative_to(ROOT)}: source-project identity remains")
        if re.search(r"\[TODO:|\bFIXME\b", text):
            errors.append(f"{path.relative_to(ROOT)}: unfinished scaffold")

    for path in sorted(ROOT.rglob("*.md")):
        if any(part in {".git", ".venv", ".context"} for part in path.parts):
            continue
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", path.read_text()):
            if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
                continue
            local = unquote(target.split("#", 1)[0])
            if not (path.parent / local).exists():
                errors.append(f"{path.relative_to(ROOT)}: broken link {target}")
    return len(skills), errors


if __name__ == "__main__":
    count, errors = validate()
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        sys.exit(1)
    print(f"Validated {count} skill packages, local links, and portability checks.")
