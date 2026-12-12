#!/usr/bin/env python3
"""Check all signed additive frequency triples of sum <32 and centers -5 to 0."""
from collections import Counter
from itertools import product
from math import gcd
from boyd import exceeds, member
from sparse import multiply, phi


def main():
    stats = Counter()
    units = [multiply(phi(i), phi(j)) for i, j in [(4, 4), (3, 6), (3, 8), (6, 8)]]
    units.append(phi(8))
    for m in range(2, 32):
        for a in range(1, m//2+1):
            if gcd(m, a) != 1:
                continue
            for s, t in product([-1, 1], repeat=2):
                for center in range(-5, 1):
                    p = [s*t*x for x in member(a, m-a, s, t)]
                    p[m] = s*t*center
                    if exceeds(p, 12):
                        stats["large"] += 1
                    elif p in units:
                        stats["unit"] += 1
                        print(m, a, s, t, center, "unit")
                    else:
                        raise ArithmeticError(p)
    if stats != {"large": 3688, "unit": 8}:
        raise ArithmeticError(stats)
    print("verified", sum(stats.values()), dict(stats))


if __name__ == "__main__":
    main()
