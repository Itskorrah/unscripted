"""Check the two folders people actually copy. Requires PyYAML for tests only."""

import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / "shared" / "unscripted"
CLAUDE = ROOT / "claude" / "unscripted"


def read_skill(folder):
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    header, body = text.removeprefix("---\n").split("\n---\n", 1)
    if not text.startswith("---\n") or not body.strip():
        raise ValueError(f"Missing frontmatter or body in {folder}")
    return yaml.safe_load(header), body


class Packages(unittest.TestCase):
    def test_portable_metadata(self):
        meta, _ = read_skill(SHARED)
        self.assertEqual(set(meta), {"name", "description"})
        self.assertEqual(meta["name"], SHARED.name)
        self.assertIsInstance(meta["description"], str)
        self.assertTrue(0 < len(meta["description"].strip()) <= 1024)

    def test_claude_only_adds_manual_invocation(self):
        shared, body = read_skill(SHARED)
        claude, other = read_skill(CLAUDE)
        self.assertIs(claude.pop("disable-model-invocation"), True)
        self.assertEqual(claude, shared)
        self.assertEqual(other, body, "Keep both protocols identical")

    def test_codex_requires_explicit_invocation(self):
        config = yaml.safe_load((SHARED / "agents/openai.yaml").read_text(encoding="utf-8"))
        self.assertIs(config["policy"]["allow_implicit_invocation"], False)
        self.assertEqual(config["interface"]["default_prompt"], "$unscripted")
        self.assertEqual(config["interface"]["display_name"], "UNSCRIPTED")


if __name__ == "__main__":
    unittest.main()
