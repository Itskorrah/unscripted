"""Package checks for maintainers. Requires PyYAML for tests only."""

import subprocess
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("unscripted-guided", "unscripted", "unscripted-free", "unscripted-open")


def read_skill(folder):
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    header, body = text.removeprefix("---\n").split("\n---\n", 1)
    if not text.startswith("---\n") or not body.strip():
        raise ValueError(f"Missing frontmatter or body in {folder}")
    return yaml.safe_load(header), body


class Packages(unittest.TestCase):
    def test_rendered_files_match_sources(self):
        subprocess.run([sys.executable, ROOT / "tools/build.py", "--check"], check=True)

    def test_only_expected_files_ship(self):
        for host in ("shared", "claude"):
            files = {"SKILL.md", "references/skills.md"}
            if host == "shared":
                files.add("agents/openai.yaml")
            base = ROOT / host
            paths = [p for p in base.rglob("*") if p.is_file()]
            self.assertEqual({p.relative_to(base).as_posix() for p in paths},
                             {f"{n}/{f}" for n in NAMES for f in files})
            self.assertFalse(any(p.is_symlink() for p in paths))

    def test_manual_invocation_and_body_parity(self):
        bodies = set()
        for name in NAMES:
            with self.subTest(name=name):
                shared = ROOT / "shared" / name
                meta, body = read_skill(shared)
                self.assertEqual(set(meta), {"name", "description"})
                self.assertEqual(meta["name"], name)
                self.assertIn(f"explicit invocation of {name} ", meta["description"])
                self.assertLessEqual(len(meta["description"]), 1024)
                self.assertIn(f"`{name}` itself", body)
                self.assertIn("(references/skills.md)", body)
                self.assertLess(len(body.encode("utf-8")), 24000)
                bodies.add(body)
                claude, other = read_skill(ROOT / "claude" / name)
                self.assertIs(claude.pop("disable-model-invocation"), True)
                self.assertEqual((claude, other), (meta, body))
                config = yaml.safe_load((shared / "agents/openai.yaml").read_text(encoding="utf-8"))
                self.assertIs(config["policy"]["allow_implicit_invocation"], False)
                self.assertEqual(config["interface"]["default_prompt"], "$" + name)
                self.assertTrue(25 <= len(config["interface"]["short_description"]) <= 64)
        self.assertEqual(len(bodies), len(NAMES))

    def test_same_boundaries_and_skill_instructions(self):
        shared = ROOT / "shared"
        boundaries, references = set(), set()
        for name in NAMES:
            _, body = read_skill(shared / name)
            boundaries.add(body.split("## Boundaries\n", 1)[1])
            references.add((shared / name / "references/skills.md").read_text(encoding="utf-8"))
            self.assertEqual("UNSCRIPTED.md" in body, name in NAMES[:2])
        self.assertEqual(len(boundaries), 1)
        self.assertEqual(len(references), 1)
        self.assertIn(".unscripted/skills/<name>/", references.pop())


if __name__ == "__main__":
    unittest.main()
