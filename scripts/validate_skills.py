#!/usr/bin/env python3
"""Validate Agent Skill folders, frontmatter and local Markdown references."""
from __future__ import annotations

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".agents" / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)
MARKDOWN_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")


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
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        if key in values:
            return None, f"duplicate frontmatter field: {key}"
        values[key] = value
    return values, None


def markdown_target_is_local(target: str) -> bool:
    target = target.strip().split()[0].strip("<>")
    return not (
        target.startswith(("#", "/", "//"))
        or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target)
    )


def validate_markdown_links(markdown_file: Path, skill_root: Path):
    errors = []
    text = markdown_file.read_text(encoding="utf-8")
    # Ignore fenced code examples so command snippets are not mistaken for documentation links.
    text = re.sub(r"(?ms)^\s*\x60{3}.*?^\s*\x60{3}\s*$", "", text)
    for target in MARKDOWN_LINK_RE.findall(text):
        target = target.strip().split()[0].strip("<>")
        if not markdown_target_is_local(target):
            continue
        path_part = target.split("#", 1)[0].split("?", 1)[0]
        if not path_part:
            continue
        resolved = (markdown_file.parent / path_part).resolve()
        if skill_root.resolve() not in resolved.parents and resolved != skill_root.resolve():
            errors.append(f"{markdown_file.relative_to(ROOT)}: link escapes skill folder: {target}")
        elif not resolved.exists():
            errors.append(f"{markdown_file.relative_to(ROOT)}: broken local link: {target}")
    return errors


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
        try:
            text = skill_file.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{skill_file.relative_to(ROOT)}: cannot read file: {exc}")
            continue

        metadata, error = parse_frontmatter(text)
        if error:
            errors.append(f"{skill_file.relative_to(ROOT)}: {error}")
            continue

        name = metadata.get("name", "")
        description = metadata.get("description", "")

        if not name:
            errors.append(f"{skill_file.relative_to(ROOT)}: frontmatter name is required")
        elif not NAME_RE.fullmatch(name):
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

        frontmatter_match = FRONTMATTER_RE.match(text)
        body = text[frontmatter_match.end():].strip()
        if not body:
            errors.append(f"{skill_file.relative_to(ROOT)}: instruction body is empty")
        if len(text.encode("utf-8")) > 46_080:
            errors.append(f"{skill_file.relative_to(ROOT)}: file exceeds Antigravity's 45 KiB read ceiling")

        skill_root = skill_file.parent
        errors.extend(validate_markdown_links(skill_file, skill_root))

        # A reference file should be discoverable from its parent skill's main instructions.
        for reference_file in sorted((skill_root / "references").rglob("*.md")):
            relative_reference = reference_file.relative_to(skill_root).as_posix()
            if relative_reference not in text:
                errors.append(
                    f"{reference_file.relative_to(ROOT)}: reference is not linked from SKILL.md"
                )
            errors.extend(validate_markdown_links(reference_file, skill_root))

    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(skill_files)} skills and their local references successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
