#!/usr/bin/env python3
"""Copy selected Agent Skills from a checked-out source tree into a destination."""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install selected skills from a pinned local checkout."
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Checkout of this repository (defaults to this script's repository).",
    )
    parser.add_argument(
        "--dest",
        type=Path,
        help="Destination skills directory, or project root with --project-root.",
    )
    parser.add_argument("--skills", nargs="*", default=[], help="Skill folder names to install.")
    parser.add_argument(
        "--project-root",
        action="store_true",
        help="Install into DEST/.agents/skills.",
    )
    parser.add_argument("--list", action="store_true", help="List available skills and exit.")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Replace destination folders for the selected skills. Existing contents will be deleted.",
    )
    args = parser.parse_args()

    source_root = args.source.expanduser().resolve()
    source_skills = source_root / ".agents" / "skills"
    if not source_skills.is_dir():
        print(f"ERROR: skills directory not found: {source_skills}", file=sys.stderr)
        return 2

    available = sorted(
        path.name
        for path in source_skills.iterdir()
        if path.is_dir() and (path / "SKILL.md").is_file()
    )
    if args.list:
        print("\n".join(available))
        return 0

    if args.dest is None:
        parser.error("--dest is required unless using --list")
    if not args.skills:
        parser.error("provide one or more --skills names unless using --list")

    if len(args.skills) != len(set(args.skills)):
        print("ERROR: duplicate skill names were supplied.", file=sys.stderr)
        return 2

    unknown = sorted(set(args.skills) - set(available))
    if unknown:
        print("ERROR: unknown skill(s): " + ", ".join(unknown), file=sys.stderr)
        print("Available: " + ", ".join(available), file=sys.stderr)
        return 2

    destination = args.dest.expanduser().resolve()
    if args.project_root:
        destination = destination / ".agents" / "skills"

    # Installing into the source tree would recursively copy the repository into itself.
    if destination == source_skills or source_skills in destination.parents:
        print(
            f"ERROR: destination must not be inside the source skills directory: {destination}",
            file=sys.stderr,
        )
        return 2

    destinations = [destination / name for name in args.skills]
    conflicts = [path for path in destinations if path.exists() or path.is_symlink()]
    if conflicts and not args.force:
        print("ERROR: refusing to overwrite existing destination folder(s):", file=sys.stderr)
        for path in conflicts:
            print(f" - {path}", file=sys.stderr)
        print("Use --force to replace the selected skill folders.", file=sys.stderr)
        return 3

    destination.mkdir(parents=True, exist_ok=True)

    for name, dst in zip(args.skills, destinations):
        src = source_skills / name
        if dst.exists() or dst.is_symlink():
            if dst.is_dir() and not dst.is_symlink():
                shutil.rmtree(dst)
            else:
                dst.unlink()
        shutil.copytree(src, dst)
        print(f"Installed {name} -> {dst}")

    print(f"Installed {len(args.skills)} skill(s) from checkout {source_root}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
