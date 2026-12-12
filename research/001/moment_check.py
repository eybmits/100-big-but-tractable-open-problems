#!/usr/bin/env python3
"""Exact auxiliary-polynomial and constant-term checks for the six-term bound."""
from fractions import Fraction as R
from math import comb, gcd

P = [-6200, 99835, -681795, 839352, -283231, 29901]
DEN = 10**6


def nonnegative(polynomial, upper, depth=20):
    """Prove nonnegativity on [0, upper] by subdividing Bernstein coefficients."""
    d = len(polynomial)-1
    bern = [sum(R(comb(k, j), comb(d, j))*upper**j*polynomial[j]
                for j in range(k+1)) for k in range(d+1)]

    def split(row, remaining):
        if min(row) >= 0:
            return 1
        if not remaining:
            raise ArithmeticError("Subdivision inconclusive")
        left, right = [row[0]], [row[-1]]
        while len(row) > 1:
            row = [(a+b)/2 for a, b in zip(row, row[1:])]
            left.append(row[0])
            right.append(row[-1])
        return split(left, remaining-1)+split(right[::-1], remaining-1)

    return split(bern, depth)


def polynomial_test():
    print("Subintervals below one", nonnegative([-a for a in P], R(1)))
    # Multiply the desired inequality by DEN*(1-u²)^5, where z=1/(1-u²).
    # Atanh(u) is bounded below by the first 25 positive terms.
    q = [R(0)]*60
    for i in range(25):
        for j in range(6):
            q[2*i+1+2*j] += R(DEN*(-1)**j*comb(5, j), 2*i+1)
    for i, a in enumerate(P):
        for j in range(6-i):
            q[2*j] -= a*(-1)**j*comb(5-i, j)
    print("Subintervals above one", nonnegative(q, R(866026, 1000000)))


def moment(j, a, b, s, t):
    return R(sum(comb(2*j, j+p)*comb(2*j, j+q)*s**abs(p-q)*t**abs(p)
                 for p in range(-j, j+1) for q in range(-j, j+1)
                 if p*(a+b)+q*(a-b) == 0), 4**j)


def test_all():
    outcomes = []
    for b in range(2, 12):
        for a in range(1, b):
            if gcd(a, b) != 1:
                continue
            for s in (-1, 1):
                for t in (-1, 1):
                    avg = sum(c*moment(j, a, b, s, t) for j, c in enumerate(P))/DEN
                    outcomes.append((avg, a, b, s, t))
    print("Smallest certified mean and parameters", min(outcomes))
    if min(outcomes)[0] < R(19, 100):
        raise ArithmeticError("Mean bound fails")


if __name__ == "__main__":
    polynomial_test()
    test_all()
