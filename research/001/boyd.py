#!/usr/bin/env python3
"""Verify the finite part of the signed Boyd family bound using Python integers.

No floating-point operations or external libraries are used. Coefficients start
at degree zero. Run with Python 3.10+ as python3 boyd.py.
"""
from collections import Counter
from itertools import product
from math import gcd
from sparse import multiply, phi

L = [1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1]
H = [1, -1, 1, -1, 0, 0, -1, 1, -1, 1, -1, 1, -1, 0, 0, -1, 1, -1, 1]


def member(a, b, s, t):
    m = a + b
    p = [0] * (2*m + 1)
    p[m] = 1
    for exponent, sign in ((a, s), (b, t), (m, s*t)):
        p[m-exponent] += sign
        p[m+exponent] += sign
    while p and not p[-1]:
        p.pop()
    if not p:
        raise ArithmeticError("Zero specialization")
    return p


def square(p):
    # Coefficients of q := E(X)^2 - X O(X)^2 when p := E(X^2) + X O(X^2).
    # Multiply by (-1)^deg p if desired. The sign never affects the bounds.
    q = [0] * len(p)
    for parity in [0, 1]:
        v = p[parity::2]
        sign = 1 - 2*parity
        for i, a in enumerate(v):
            if a:
                q[2*i+parity] += sign*a*a
                for j in range(i):
                    q[i+j+parity] += sign*2*a*v[j]
    return q


def exceeds(p, steps):
    """Prove M(p)>1.19 from the sum of absolute coefficients after squaring."""
    q = p
    for j in range(1, steps+1):
        q = square(q)
        n = 2**j
        if sum(map(abs, q))*100**n > (2**(len(p)-1))*119**n:
            return True
    return False


def check_bounds(p, lo, hi, denom, steps):
    q = p
    for _ in range(steps):
        q = square(q)
    n = 2**steps
    lhs = sum(map(abs, q))*denom**n
    if not 2**(len(p)-1)*lo**n < lhs < hi**n:
        raise ArithmeticError("Insufficient interval certificate")


def identify(p):
    """Match the residuals up to global sign against a short explicit list."""
    if p == [0, -1] or p == [0, 1]:
        return "unit"
    if p[-1] < 0:
        p = [-x for x in p]
    for label, base in [("unit", [1]), ("L", L), ("H", H)]:
        for sign in [1, -1]:
            for factors in [(), (7,), (12,), (14,), (15,), (30,),
                            (7, 12), (12, 14), (14, 15), (7, 30)]:
                q = [x*sign**i for i, x in enumerate(base)]
                for order in factors:
                    q = multiply(q, phi(order))
                if p == q:
                    return label
    raise ArithmeticError(("Unclassified member", p))


def main():
    check_bounds(L, 117, 118, 100, 13)
    check_bounds(H, 118, 119, 100, 13)
    counts = Counter()
    for m in range(1, 64):
        for a in range(m//2 + 1):
            b = m-a
            if gcd(a, b) != 1:
                continue
            for s, t in product([-1, 1], repeat=2):
                p = member(a, b, s, t)
                label = ">1.19" if exceeds(p, 12) else identify(p)
                counts[label] += 1
                if label != ">1.19":
                    print((a, b, s, t), label)
    if counts != {"unit": 10, "L": 6, "H": 2, ">1.19": 2442}:
        raise ArithmeticError(counts)
    print("verified", sum(counts.values()), dict(counts))


if __name__ == "__main__":
    main()
