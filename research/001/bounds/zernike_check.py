"""Cross-check the small angular integrals by two-variable Laurent arithmetic.

Run this file with Python 3, with limits.py and weighted.py in this directory
or its parent. The two imports supply only the routines under test.

For A = 2 cos v, store the Laurent coefficients of
    P_n = 2 C^n T_n(A cos u / C).
Then P_0 = 2, P_1 = (2 cos v)(2 cos u), and
    P_{n+1} = P_1 P_n - C^2 P_{n-1}.
For C >= 2 the coefficient at (ell,p) gives the full-circle integral
multiplied by 2 C^n. For C = 1 use instead the coefficients at (ell,v)
and integrate the remaining variable over |2 cos v| <= 1. At even
frequency k this integral is 1/3 for k = 0, and otherwise
    -2 sin(k pi/3)/(pi k).
The table (0,1,-1)[k % 3] equals -2 sin(k pi/3)/sqrt(3) for even k.
"""
from collections import defaultdict
from math import lcm
from pathlib import Path
import sys

if not Path(__file__).with_name("limits.py").is_file():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from limits import integral
from weighted import twice


def direct(limit=64):
    den = lcm(*range(1, 3 * limit + 1))
    count = 0
    before = {(0, 0): 2}
    current = {(u, v): 1 for u in (-1, 1) for v in (-1, 1)}
    for n in range(1, limit + 1):
        coeffs = defaultdict(list)
        for (u, v), a in current.items():
            if a and 0 <= u < n:
                coeffs[u].append((v, a))
        for ell in range(n % 2, n, 2):
            for p in range(ell, 2 * n + 1, 2):
                rational = current.get((ell, -p), 0)
                irrational = sum(
                    a * (den // (p + v)) * (0, 1, -1)[(p + v) % 3]
                    for v, a in coeffs[ell] if p + v
                )
                if integral(n, ell, p, den) != (rational, irrational):
                    raise ArithmeticError((n, ell, p))
                count += 1
        following = defaultdict(int, {key: -v for key, v in before.items()})
        for (u, v), a in current.items():
            for du, dv in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                following[u + du, v + dv] += a
        before, current = current, following
    print("Independent Laurent comparisons", count, "max n", limit)


def weighted_direct(limit=48):
    count = 0
    for C in range(2, 13):
        before = {(0, 0): 2}
        current = {(u, v): 1 for u in (-1, 1) for v in (-1, 1)}
        for n in range(1, limit + 1):
            for ell in range(n % 2, n, 2):
                for p in range(ell, n + 1, 2):
                    if twice(n, ell, p, C) != current.get((ell, p), 0):
                        raise ArithmeticError((C, n, ell, p))
                    count += 1
            following = defaultdict(int, {key: -C*C*v for key, v in before.items()})
            for (u, v), a in current.items():
                for du, dv in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                    following[u + du, v + dv] += a
            before, current = current, following
    print("Independent weighted comparisons", count, "max n", limit)


if __name__ == "__main__":
    direct()
    weighted_direct()
