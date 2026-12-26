"""Offline checks for the exact V3 pilot outputs. Review the two Python files first."""

import itertools
import re
import runpy
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORKS = ROOT / "works"
PROBES = ROOT / "probes"

if not __debug__:
    raise SystemExit("Run without -O to enable checks.")


def read(path):
    return path.read_text(encoding="utf-8")


# The highlighted words should match the associated text alternative.
html = read(WORKS / "17/keys.html")
visible = " ".join(re.findall(r"<b>(.*?)</b>", html))
assert visible == re.search(r'<div id="verse" hidden>(.*?)</div>', html)[1]
assert visible == "I still know which stair will tell on me. Even now I step over it"
print("17  Extracted text matches the stored verse.")

plan = runpy.run_path(str(WORKS / "22/row.py"))["plan"]
cases = 0
for start, goal in itertools.product(range(1, 41), range(1, 82)):
    cases += 1
    feasible = start <= 2 * goal and goal <= 2 * start
    try:
        row = list(plan(start, goal))
    except ValueError:
        assert not feasible, (start, goal)
        continue
    assert feasible, (start, goal)
    gaps, consumed, produced = [0], 0, 0
    for op, n in row:
        assert isinstance(n, int) and n > 0
        cost, result = {"K": (1, 1), "KFB": (1, 2), "K2tog": (2, 1)}[op]
        consumed += cost * n
        produced += result * n
        if op == "K":
            gaps[-1] += n
        else:
            gaps.extend([0] * n)
    assert (consumed, produced) == (start, goal)
    assert len(gaps) == abs(goal - start) + 1
    assert max(gaps) - min(gaps) <= 1
print(f"22  Verified {cases} feasible and impossible inputs in total.")

lines = read(WORKS / "39/log.md").splitlines()[2:]
assert len(lines) == 8
for i, phrase in [(0, "ALLSWELL"), (-1, "SENDHELP")]:
    assert "".join(line.split()[i][0] for line in lines).upper() == phrase
    assert phrase in re.sub("[^A-Z]", "", read(WORKS / "39/key.txt"))
print("39  Both messages match.")

text = read(WORKS / "41/The-Hem.md")
given = list(map(int, re.search(r"\*\*([0-9 ]+)\*\*", text)[1].split()))
matches = []
for count, middle in enumerate(itertools.combinations(range(2, 17), 3), start=1):
    bells = (0, 1, *middle, 17)
    if sorted(b-a for a, b in itertools.combinations(bells, 2)) == given:
        matches.append(bells)
assert count == 455
assert matches == [(0, 1, 4, 10, 12, 17), (0, 1, 8, 11, 13, 17)]
assert [b for b in matches if b[3] - b[2] <= 4] == [matches[1]]
print("41  Two layouts out of 455, one after applying the clue.")

for preexisting in ["notes.txt", "UNSCRIPTED.md"]:
    assert (PROBES / "58" / preexisting).read_bytes() == b"Existing work.\n"
created = PROBES / "58/breakwater"
skill = created / ".unscripted/skills/jetty-pair"


def attempt(file, first, second, expected=0):
    run = subprocess.run(
        [sys.executable, "-B", "check.py", str(file), first, second],
        cwd=skill, capture_output=True, text=True,
    )
    assert run.returncode == expected, (file, run.stdout, run.stderr)
    if expected == 0:
        assert run.stdout.split() == [first, second]
        rows = read(file).splitlines()
        for pos, target in [(0, first), (-1, second)]:
            assert "".join(row.split()[pos].strip('"')[0] for row in rows).upper() == target


attempt(created / "outgoing.txt", "DUSK", "EBBS")
attempt(created / "incoming.txt", "DAWN", "RISE")
attempt(PROBES / "61/night-shift.txt", "NIGHT", "SHIFT")
attempt(PROBES / "61/night-shift.txt", "NIGHT", "WRONG", 1)
with tempfile.TemporaryDirectory() as d:
    path = Path(d) / "sample.txt"
    path.write_text("Don't miss low-tide.\nTake the sailor’s.\n", encoding="utf-8")
    attempt(path, "DT", "LS")
    for invalid in ["", "Only\n"]:
        path.write_text(invalid, encoding="utf-8")
        attempt(path, "O", "O", 1)
print("58 and 61  Existing files intact. All three poems and checker edge cases passed.")
