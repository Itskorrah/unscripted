"""Exercise the installer against disposable home directories."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="test home ")
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.skills = self.home / ".agents/skills"

    def install(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, ROOT / "install.py", *args],
            cwd=self.home, capture_output=True, text=True,
            env=dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home)),
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result

    def test_preview_and_repeat(self):
        self.install("--dry-run")
        self.assertFalse(self.skills.exists())
        self.install()
        expected = ROOT / "shared"
        installed = [p for p in self.skills.rglob("*") if p.is_file()]
        self.assertEqual(len(installed), 12)
        for p in installed:
            self.assertEqual(p.read_bytes(), (expected / p.relative_to(self.skills)).read_bytes())
        self.assertEqual(self.install().stdout.count("Already present"), 4)

    def test_single_mode(self):
        self.install("--only", "open")
        self.assertEqual([p.name for p in self.skills.iterdir()], ["unscripted-open"])
        self.assertTrue((self.skills / "unscripted-open/references/skills.md").is_file())

    def test_standalone_ide(self):
        target = self.home / ".gemini/config/skills"
        self.install("--antigravity-ide", "--dry-run")
        self.assertFalse(target.exists())
        self.install("--antigravity-ide", "--only", "open")
        self.assertFalse(self.skills.exists())
        self.assertEqual([p.name for p in target.iterdir()], ["unscripted-open"])
        self.install("--antigravity-ide")
        self.assertEqual(len(list(target.glob("*/SKILL.md"))), 4)
        self.assertFalse(self.skills.exists())

    def test_conflicting_install_preserves_everything(self):
        existing = self.skills / "unscripted-open"
        existing.mkdir(parents=True)
        old = existing / "SKILL.md"
        old.write_text("local edit", encoding="utf-8")
        self.install(success=False)
        self.assertEqual(old.read_text(encoding="utf-8"), "local edit")
        self.assertEqual(list(self.skills.iterdir()), [existing])

    @unittest.skipIf(os.name == "nt", "Symlink creation may require extra Windows privileges")
    def test_dangling_link(self):
        self.skills.mkdir(parents=True)
        target = self.home / "elsewhere"
        (self.skills / "unscripted").symlink_to(target, target_is_directory=True)
        self.install(success=False)
        self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
