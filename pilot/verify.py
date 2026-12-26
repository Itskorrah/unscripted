"""Independent checks of a few concrete claims. Run using Python 3.9+."""

import re
from collections import Counter
from itertools import combinations, product
from pathlib import Path

WORKS = Path(__file__).resolve().parent / "works"


def read(path):
    return (WORKS / path).read_text(encoding="utf-8")


def shape(plan):
    # The same plan may be rotated or reflected.
    return min(tuple(sorted((direction * i + k) % 12 for i in plan))
               for direction in (-1, 1) for k in range(12))


def verify_court():
    plans = list(combinations(range(12), 4))
    valid = {t for t in plans if sorted(min(b-a, 12-b+a) for a, b in combinations(t, 2))
             == [1, 2, 3, 4, 5, 6]}
    shapes = Counter(map(shape, valid))
    assert len(plans) == 495 and sorted(shapes.values()) == [24, 24]
    assert sorted(max(j-i-1 for i, j in zip(s, s[1:] + (s[0]+12,))) for s in shapes) == [4, 5]
    for t in valid:
        opposite = [tuple(sorted((set(t) - {p}) | {(p+6) % 12})) for p in t]
        assert sum(u in valid and shape(u) != shape(t) for u in opposite) == 2
    print("25  495 layouts, 48 solutions, two shapes, two one-move changes per solution")


def verify_routes():
    words = re.search(r'const words="([^"]+)"', read("53/Parallax.html"))[1].split()

    def paths(word):
        if word == "A":
            yield [word]
        for v in words:
            if len(v) == len(word)-1 and any("".join(c) == v for c in combinations(word, len(v))):
                for tail in paths(v):
                    yield [word] + tail

    routes = list(paths("PLANETS"))
    scores = Counter(sum(len(set(x) - set(y)) for x, y in zip(a, b))
                     for a, b in product(routes, repeat=2))
    assert len(routes) == 16 and max(scores) == 7 and scores[7] == 16
    print("53  16 paths, 256 ordered pairs, 16 ways to reach the maximum of 7")


def verify_text():
    sections = re.findall(r'<section .*?>(.*?)</section>', read("58/Twice-Round.html"), re.S)
    a, b = (re.findall(r"<b>([^<]+)</b>(.*)", s) for s in sections)
    assert len(a) == len(b) == 21 and all(x == y and n != m for (n, x), (m, y) in zip(a, b))
    groups = re.findall(r"[ABC][123] [ABC][123] [ABC][123]", read("64/reply.md"))
    pairs = Counter(pair for g in groups for pair in combinations(sorted(g.split()), 2))
    assert len(pairs) == 36 and set(pairs.values()) == {1}
    words = re.findall(r"^\*\*([A-Z]+)\*\*", read("68/reply.md"), re.M)
    assert len(words) == 6
    assert [w.replace(c, "", 1) for w, c in zip(words, "ELPTN")] == words[1:]
    swaps = re.findall(r"'([a-z]+)', '([a-z]+)'", read("97/small-hours.html"))
    assert "".join(good[0] for bad, good in swaps) == "redcoat"
    for bad, good in swaps:
        assert any(bad[:i]+bad[i:i+2][::-1]+bad[i+2:] == good for i in range(len(bad)-1))
    print("58  21 swapped speakers    64  36 unique pairs    68  5 deletions    97  7 swaps")


if __name__ == "__main__":
    verify_court()
    verify_routes()
    verify_text()
