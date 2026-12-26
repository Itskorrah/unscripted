"""Evenly shape one flat row."""
import argparse

def plan(start, target):
    if not 1 <= start <= 5000 or not 1 <= target <= 10000:
        raise ValueError("Use 1–5000 starting stitches and 1–10000 final stitches.")
    changes = abs(target - start)
    op, cost = ("KFB", 1) if target > start else ("K2tog", 2)
    plain = start - changes * cost
    if plain < 0:
        raise ValueError("Too large a change for one row. Use an intermediate count.")
    gaps = changes + 1
    used = 0
    for i in range(1, gaps + 1):
        end = (2 * plain * i + gaps) // (2 * gaps)
        if end > used:
            yield "K", end - used
        used = end
        if i < gaps:
            yield op, 1

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", type=int)
    parser.add_argument("target", type=int)
    args = parser.parse_args()
    try:
        print(", ".join("K"+str(n) if op=="K" else op
                        for op,n in plan(args.start,args.target)))
    except ValueError as error:
        parser.error(str(error))
