"""Render standalone packages from the editable protocol files. Python 3.9+."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODES = {
    "unscripted-guided": ("guided", "Compare opportunities and deliver a tested creation"),
    "unscripted": ("balanced", "Choose, challenge and make something from a blank slate"),
    "unscripted-free": ("free", "Choose and deliver a creation by your own method"),
    "unscripted-open": ("open", "Choose your objective, approach and stopping point"),
}


def source(name):
    return (ROOT / "protocol" / f"{name}.md").read_text(encoding="utf-8").strip()


def packages():
    for name, (mode, summary) in MODES.items():
        description = (f"{summary}. Use only on explicit invocation of {name} "
                       "as a complete command. Skip mentions, edits and other modes.")
        body = f"""# UNSCRIPTED · {mode.title()}

Start only when the user explicitly asks to run `{name}` itself. A quoted command, a question or another mode does not start this run. Don't ask for a creative brief or a vote.

{source(mode)}

{source('boundaries')}

## Optional skills

You may build, test, improve and reuse your own tools or skills within this run. If you choose to make a skill, read [the local skill instructions](references/skills.md) in this package. Apply it directly from its file. Never install it or expand permissions.
"""
        for host in ("shared", "claude"):
            folder = Path(host) / name
            extra = "disable-model-invocation: true\n" if host == "claude" else ""
            header = f"---\nname: {name}\ndescription: {json.dumps(description)}\n{extra}---\n\n"
            yield folder / "SKILL.md", header + body
            yield folder / "references/skills.md", source("skills") + "\n"
        yield Path("shared") / name / "agents/openai.yaml", f"""interface:
  display_name: "UNSCRIPTED · {mode.title()}"
  short_description: "{summary}"
  default_prompt: "${name}"
policy:
  allow_implicit_invocation: false
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on drift without writing.")
    args = parser.parse_args()
    stale = []
    for relative, contents in packages():
        target = ROOT / relative
        if args.check:
            if not target.is_file() or target.read_text(encoding="utf-8") != contents:
                stale.append(str(relative))
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(contents.encode("utf-8"))
    if stale:
        raise SystemExit("Run python3 tools/build.py to refresh " + ", ".join(stale))


if __name__ == "__main__":
    main()
