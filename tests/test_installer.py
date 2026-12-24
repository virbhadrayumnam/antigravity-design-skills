from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts" / "install_skills.py"


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "source"
        self.skills = self.source / ".agents" / "skills"
        self.skills.mkdir(parents=True)
        for name in ("alpha-skill", "beta-skill"):
            folder = self.skills / name
            folder.mkdir()
            (folder / "SKILL.md").write_text(
                f"---\nname: {name}\ndescription: Test skill.\n---\n\n# {name}\n",
                encoding="utf-8",
            )
        self.destination = self.root / "destination"

    def run_installer(self, *args):
        return subprocess.run(
            [sys.executable, str(INSTALLER), "--source", str(self.source), *map(str, args)],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_list_prints_one_skill_per_line(self):
        result = self.run_installer("--list")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), ["alpha-skill", "beta-skill"])

    def test_existing_destination_is_preflighted_before_copy(self):
        existing = self.destination / "beta-skill"
        existing.mkdir(parents=True)
        result = self.run_installer(
            "--dest", self.destination, "--skills", "alpha-skill", "beta-skill"
        )
        self.assertEqual(result.returncode, 3)
        self.assertFalse((self.destination / "alpha-skill").exists())
        self.assertTrue(existing.is_dir())

    def test_duplicate_skill_names_are_rejected(self):
        result = self.run_installer(
            "--dest", self.destination, "--skills", "alpha-skill", "alpha-skill"
        )
        self.assertEqual(result.returncode, 2)
        self.assertFalse((self.destination / "alpha-skill").exists())

    def test_project_root_destination(self):
        project = self.root / "project"
        result = self.run_installer(
            "--dest", project, "--project-root", "--skills", "alpha-skill"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((project / ".agents" / "skills" / "alpha-skill" / "SKILL.md").is_file())


if __name__ == "__main__":
    unittest.main()
