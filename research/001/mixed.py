#!/usr/bin/env python3
"""Check all six-term normalized coefficient cases beyond the signed scan."""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
from math import gcd
from six import X, classify


def run(lo, hi):
    counts = Counter()
    reduced = 0
    magnitudes = [(i, j) for i in range(1, 6) for j in range(1, 12) if (i, j) != (1, 1)]
    for m in range(lo, hi+1):
        bases = {sign: X**(2*m) + sign for sign in (-1, 1)}
        pairs = {(a, sign): X**(m+a) + sign * X**(m-a)
                 for a in range(1, m) for sign in (-1, 1)}
        for b in range(2, m):
            for a in range(1, b):
                if gcd(a, b, m) != 1:
                    continue
                for sign, s, t in product((-1, 1), repeat=3):
                    twin = (s*(-1)**(m+b), t*(-1)**(m+a))
                    if twin < (s, t):
                        continue
                    size = 1 if twin == (s, t) else 2
                    for i, j in magnitudes:
                        p = bases[sign] + (s*i)*pairs[b, sign] + (t*j)*pairs[a, sign]
                        label = classify(p)
                        counts[label] += size
                        reduced += 1
                        if label in ("L", "H", "unresolved"):
                            print(label, m, b, a, sign, s*i, t*j, size, flush=True)
        if m % 4 == 0:
            print("through", m, sum(counts.values()), "tuples", reduced, "orbits", dict(counts), flush=True)
    if counts["unresolved"]:
        raise ArithmeticError(counts)
    print("verified", lo, hi, sum(counts.values()), "tuples in", reduced,
          "sign orbits", dict(counts))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--lo", type=int, default=3)
    parser.add_argument("--hi", type=int, default=92)
    args = parser.parse_args()
    run(args.lo, args.hi)
