"""Install V3 for Codex and the Antigravity App/CLI, or the standalone Antigravity IDE."""

import argparse
import sys
from pathlib import Path

SHARED = Path(__file__).resolve().parent / "shared"
MODES = {
    "guided": "unscripted-guided",
    "balanced": "unscripted",
    "free": "unscripted-free",
    "open": "unscripted-open",
}
FILES = ("SKILL.md", "references/skills.md", "agents/openai.yaml")


def install(root, names, dry_run=False):
    # Check the entire selection before making changes. Preserve local edits and older versions.
    pending = {}
    for name in names:
        source, target = SHARED / name, root / name
        files = {p: (source / p).read_bytes() for p in FILES}
        if target.is_symlink() or target.exists():
            if (not target.is_symlink() and target.is_dir() and
                    all((target / p).is_file() and (target / p).read_bytes() == data
                        for p, data in files.items())):
                print(f"Already present  {target}")
                continue
            raise FileExistsError(f"Move the existing {target} outside the skills directory first.")
        pending[target] = files

    for folder, files in pending.items():
        if dry_run:
            print(f"Would install  {folder}")
            continue
        folder.mkdir(parents=True, exist_ok=False)
        for relative, data in files.items():
            path = folder / relative
            path.parent.mkdir(exist_ok=True)
            with path.open("xb") as stream:
                stream.write(data)
        print(f"Installed  {folder}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=MODES, help="Install only this mode (default is all four).")
    parser.add_argument("--antigravity-ide", action="store_true",
                        help="Target ~/.gemini/config/skills for the standalone Antigravity IDE.")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing.")
    args = parser.parse_args()
    selection = [MODES[args.only]] if args.only else MODES.values()
    try:
        root = ".gemini/config/skills" if args.antigravity_ide else ".agents/skills"
        install(Path.home() / root, selection, args.dry_run)
    except OSError as error:
        sys.exit(str(error))
