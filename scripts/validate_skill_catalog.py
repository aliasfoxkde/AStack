"""Static contract checks for the first-party skill catalog."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def parse_frontmatter(content: str) -> dict[str, str]:
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", content, re.DOTALL)
    if match is None:
        raise ValueError("missing loader-readable YAML frontmatter")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line or line[0].isspace() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip("\"'")
    return fields


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_dir.name}: missing SKILL.md"]
    try:
        fields = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
    except ValueError as error:
        return [f"{skill_dir.name}: {error}"]
    name = fields.get("name", "")
    if not name:
        errors.append(f"{skill_dir.name}: name must be nonempty")
    elif name != skill_dir.name:
        errors.append(f"{skill_dir.name}: name must match its directory")
    if not fields.get("description"):
        errors.append(f"{skill_dir.name}: description must be nonempty")
    if "disable-model-invocation" in fields and fields["disable-model-invocation"] not in {
        "true",
        "false",
    }:
        errors.append(f"{skill_dir.name}: disable-model-invocation must be a boolean literal")

    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", skill_file.read_text(encoding="utf-8")):
        if target.startswith(("https://", "http://", "#", "mailto:")):
            continue
        relative = target.split("#", 1)[0]
        if relative and not (skill_dir / relative).resolve().is_file():
            errors.append(f"{skill_dir.name}: missing reference {relative}")
    return errors


def main() -> int:
    if not SKILLS.is_dir():
        print("skill catalog missing")
        return 1
    skill_dirs = sorted(path for path in SKILLS.iterdir() if path.is_dir())
    errors = [error for skill_dir in skill_dirs for error in validate_skill(skill_dir)]
    if errors:
        print("\n".join(errors))
        return 1
    print(f"validated {len(skill_dirs)} skill(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
