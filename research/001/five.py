#!/usr/bin/env python3
"""Exact finite check for integer polynomials with at most five terms.

Requires python-flint 0.9.0. All large lower bounds are integer comparisons.
"""
from collections import Counter
from math import gcd
from flint import fmpz_poly
from boyd import L

X = fmpz_poly([0, 1])
LEHMER = fmpz_poly(L)
THRESHOLDS = [(119**(2**j), 100**(2**j)) for j in range(1, 13)]


def exceeds(p):
    d = p.degree()
    q = p
    for numerator, denominator in THRESHOLDS:
        # q(z) q(-z) is even. Deflation is substitution of X for z^2.
        q = (q * q(-X)).deflate(2)
        if q.degree() != d:
            raise ArithmeticError("Unexpected degree change")
        # A nonzero integer of bit length k has modulus at least 2^(k-1).
        if (denominator << (q.height_bits() - 1)) > (numerator << d):
            return True
    return False


def classify(p):
    if exceeds(p):
        return "large"
    # Determine the residuals by polynomial identities only. Repeated
    # cyclotomic factors are allowed, and a failure never certifies a case.
    for n in range(1, 13):
        f = fmpz_poly.cyclotomic(n)
        while p.degree() >= f.degree():
            q, r = divmod(p, f)
            if r:
                break
            if q*f != p:
                raise ArithmeticError("Inexact division")
            p = q
    if p == 1:
        return "unit"
    if p == LEHMER or p == LEHMER(-X):
        return "L"
    raise ArithmeticError(f"Unclassified polynomial {p}")


def main():
    counts = Counter()
    reduced = 0
    for m in range(2, 150):
        for a in range(1, m):
            if gcd(a, m) != 1:
                continue
            for A in [1, -1, 2, -2, 3, -3, 4, -4]:
                if abs(A) == 1:
                    if m+a >= 64:
                        continue
                    params = [(b, 1) for b in (-3, -2, -1, 1, 2, 3)]
                else:
                    params = [(b, 1) for b in range(-7, 8)] + [(0, -1)]
                for B, sign in params:
                    # Multiplying P(-z) by its leading sign preserves M.
                    twin = (A*(-1)**(m+a), B*(-1)**m)
                    if twin < (A, B):
                        continue
                    orbit = sorted({(A, B), twin})
                    p = X**(2*m) + A*X**(m+a) + B*X**m + sign*A*X**(m-a) + sign
                    label = classify(p)
                    counts[label] += len(orbit)
                    reduced += 1
                    if label != "large":
                        print(m, a, sign, orbit, label, flush=True)
        if m % 25 == 0:
            print("through", m, sum(counts.values()), "tuples", flush=True)
    if counts != {"unit": 26, "L": 4, "large": 661758} or reduced != 344544:
        raise ArithmeticError((counts, reduced))
    print("verified", sum(counts.values()), "tuples in", reduced, "sign orbits", dict(counts))


if __name__ == "__main__":
    main()
