#!/usr/bin/env python3
"""Validate Agent Skill folders and SKILL.md frontmatter using only Python's standard library."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".agents" / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)


def parse_frontmatter(text: str):
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None, "missing or malformed YAML frontmatter"

    values = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            return None, f"invalid frontmatter line: {line!r}"
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip().strip("'").strip('"')
        if key in values:
            return None, f"duplicate frontmatter field: {key}"
        values[key] = value
    return values, None


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("ERROR: .agents/skills directory not found")
        return 1

    errors = []
    seen_names = set()
    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))

    if not skill_files:
        errors.append("No skill folders containing SKILL.md were found.")

    for skill_file in skill_files:
        folder_name = skill_file.parent.name
        text = skill_file.read_text(encoding="utf-8")
        metadata, error = parse_frontmatter(text)

        if error:
            errors.append(f"{skill_file.relative_to(ROOT)}: {error}")
            continue

        name = metadata.get("name", folder_name)
        description = metadata.get("description", "")

        if not NAME_RE.fullmatch(name):
            errors.append(f"{skill_file.relative_to(ROOT)}: invalid skill name {name!r}")
        if name != folder_name:
            errors.append(
                f"{skill_file.relative_to(ROOT)}: frontmatter name {name!r} "
                f"does not match folder {folder_name!r}"
            )
        if name in seen_names:
            errors.append(f"{skill_file.relative_to(ROOT)}: duplicate skill name {name!r}")
        seen_names.add(name)

        if not description:
            errors.append(f"{skill_file.relative_to(ROOT)}: description is required")
        elif len(description) > 1024:
            errors.append(f"{skill_file.relative_to(ROOT)}: description exceeds 1024 characters")

        body = text[FRONTMATTER_RE.match(text).end():].strip()
        if not body:
            errors.append(f"{skill_file.relative_to(ROOT)}: instruction body is empty")
        if len(text.encode("utf-8")) > 46_080:
            errors.append(f"{skill_file.relative_to(ROOT)}: file exceeds Antigravity's 45 KiB read ceiling")

    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(skill_files)} skills successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
