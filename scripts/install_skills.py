#!/usr/bin/env python3
"""Copy selected Agent Skills from a checked-out source tree into a destination."""
from __future__ import annotations
import argparse
import shutil
import sys
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description="Install selected skills from a pinned local checkout.")
    parser.add_argument("--source", type=Path, required=True, help="Checkout of this repository at the desired tag or commit.")
    parser.add_argument("--dest", type=Path, required=True, help="Destination skills directory, or project root with --project-root.")
    parser.add_argument("--skills", nargs="*", default=[], help="Skill folder names to install.")
    parser.add_argument("--project-root", action="store_true", help="Install into DEST/.agents/skills.")
    parser.add_argument("--list", action="store_true", help="List available skills and exit.")
    args = parser.parse_args()
    source_skills = args.source.resolve() / ".agents" / "skills"
    if not source_skills.is_dir():
        print(f"ERROR: skills directory not found: {source_skills}", file=sys.stderr)
        return 2
    available = sorted(p.name for p in source_skills.iterdir() if p.is_dir() and (p / "SKILL.md").is_file())
    if args.list:
        print("\\n".join(available))
        return 0
    if not args.skills:
        parser.error("provide one or more --skills names unless using --list")
    unknown = sorted(set(args.skills) - set(available))
    if unknown:
        print("ERROR: unknown skill(s): " + ", ".join(unknown), file=sys.stderr)
        print("Available: " + ", ".join(available), file=sys.stderr)
        return 2
    destination = args.dest.resolve()
    if args.project_root:
        destination = destination / ".agents" / "skills"
    destination.mkdir(parents=True, exist_ok=True)
    for name in args.skills:
        src, dst = source_skills / name, destination / name
        if dst.exists():
            print(f"ERROR: destination already exists; refusing to overwrite: {dst}", file=sys.stderr)
            return 3
        shutil.copytree(src, dst)
        print(f"Installed {name} -> {dst}")
    print(f"Installed {len(args.skills)} skill(s). Source revision is the checked-out Git ref in {args.source}.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
