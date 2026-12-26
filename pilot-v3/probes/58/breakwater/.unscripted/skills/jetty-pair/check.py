import re
import sys
from pathlib import Path

file, first, second = sys.argv[1:]
lines = Path(file).read_text(encoding="utf8").splitlines()
words = [re.findall(r"[A-Za-z]+(?:[-’'‐‑][A-Za-z]+)*", line) for line in lines if line.strip()]
if not words or any(len(row) < 2 for row in words):
    sys.exit("Give each line at least two words.")
pair = ["".join(row[i][0] for row in words).upper() for i in (0, -1)]
print(*pair)
sys.exit(pair != [first.upper(), second.upper()])
