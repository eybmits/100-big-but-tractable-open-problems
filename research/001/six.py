#!/usr/bin/env python3
"""Finite exact scan of primitive six-term signed polynomials through outer frequency R.

All tuples are (m, b, a, sign, A, B) with 0 < a < b < m and gcd(m,b,a) = 1.
The degree is 2m. sign is 1 for reciprocal or -1 for anti-reciprocal.
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
from math import gcd
from boyd import H
from five import X, LEHMER, exceeds, fmpz_poly

SECOND = fmpz_poly(H)


def classify(p):
    if exceeds(p):
        return "large"
    content, factors = p.factor()
    residue = fmpz_poly([content])
    for f, multiplicity in factors:
        if not f.is_cyclotomic():
            residue *= f**multiplicity
    if residue == 1:
        return "unit"
    step = gcd(*(j for j, a in enumerate(residue) if a))
    if step > 1:
        residue = residue.deflate(step)
    if residue in (LEHMER, LEHMER(-X)):
        return "L"
    if residue in (SECOND, SECOND(-X)):
        return "H"
    if exceeds(residue):
        return "large"
    # The 12-step bound can remain inconclusive for large degrees.
    # Run 3 extra steps before reporting an unresolved case.
    q = residue
    d = residue.degree()
    for j in range(1, 16):
        q = (q * q(-X)).deflate(2)
        n = 2**j
        if q.degree() != d:
            raise ArithmeticError("Unexpected degree change")
        if (100**n << (q.height_bits()-1)) > (119**n << d):
            return "large"
    print("Unresolved", p, "residue", residue, flush=True)
    return "unresolved"


def run(lo, hi):
    counts = Counter()
    reduced = 0
    for m in range(lo, hi+1):
        bases = {sign: X**(2*m) + sign for sign in (-1, 1)}
        pairs = {(a, sign): X**(m+a) + sign * X**(m-a)
                 for a in range(1, m) for sign in (-1, 1)}
        for b in range(2, m):
            for a in range(1, b):
                if gcd(a, b, m) != 1:
                    continue
                for sign, A, B in product((-1, 1), repeat=3):
                    twin = (A*(-1)**(m+b), B*(-1)**(m+a))
                    if twin < (A, B):
                        continue
                    orbit = sorted({(A, B), twin})
                    p = bases[sign] + A*pairs[b, sign] + B*pairs[a, sign]
                    label = classify(p)
                    counts[label] += len(orbit)
                    reduced += 1
                    if label in ("L", "H"):
                        print(label, m, b, a, sign, orbit, flush=True)
        if m % 10 == 0:
            print("through", m, sum(counts.values()), "tuples", dict(counts), flush=True)
    if counts["unresolved"]:
        raise ArithmeticError(counts)
    print("verified", lo, hi, sum(counts.values()), "tuples in", reduced,
          "sign orbits", dict(counts))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--lo", type=int, default=3)
    parser.add_argument("--hi", type=int, default=200)
    args = parser.parse_args()
    run(args.lo, args.hi)
