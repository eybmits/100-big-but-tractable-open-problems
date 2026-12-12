#!/usr/bin/env python3
"""Dependency-free checks for the cyclic-resultant examples. Coefficients start at x^0."""
from fractions import Fraction


def determinant(matrix):
    """Fraction-free elimination with row interchanges, on a private copy."""
    a = [list(row) for row in matrix]
    d = len(a)
    previous = sign = 1
    for k in range(d - 1):
        pivot = next((i for i in range(k, d) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        for i in range(k + 1, d):
            for j in range(k + 1, d):
                num = a[i][j] * a[k][k] - a[i][k] * a[k][j]
                a[i][j], rem = divmod(num, previous)
                if rem:
                    raise ArithmeticError("Inexact Bareiss division")
            a[i][k] = 0
        previous = a[k][k]
    return sign * a[-1][-1]


def resultants(poly, stop):
    """Return |det(x^n - 1)| in Z[x]/poly for n = 1,...,stop."""
    if poly[-1] != 1:
        raise ValueError("The test expects a monic polynomial")
    d = len(poly) - 1
    rows = [[int(i == j) for j in range(d)] for i in range(d)]
    values = []
    for _ in range(stop):
        # Row i is the residue of x^(n+i) in the monomial basis.
        t = rows[-1]
        new = [a - t[-1] * b for a, b in zip([0] + t[:-1], poly)]
        rows = rows[1:] + [new]
        values.append(abs(determinant(
            [[a - int(i == j) for j, a in enumerate(row)] for i, row in enumerate(rows)]
        )))
    return values


def at(poly, x):
    acc = 0
    for a in reversed(poly):
        acc = acc * x + a
    return acc


def check(poly, first, value):
    d = len(poly) - 1
    # phi(k) >= sqrt(k/2) by the prime-power formula, so every possible
    # root-of-unity order in a degree d polynomial is at most 2d^2.
    values = resultants(poly, max(first, 2 * d**2))
    if min(values) == 0:
        raise ArithmeticError("Cyclotomic factor")
    previous = max(values[:first - 1])
    if not (previous < 3**d <= values[first - 1] == value):
        raise ArithmeticError("Wrong first crossing")
    print(f"d={d}  previous max={previous}  target={3**d}  n={first}  result={value}")


if __name__ == "__main__":
    lehmer = [1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1]
    row162 = [1, 1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1, 1]
    check(lehmer, 48, 178929)
    check([(-1)**i * a for i, a in enumerate(lehmer)], 47, 316969)
    check(row162, 60, 692224)
    check([0] * 4 + lehmer, 77, 5340721)

    # L(x) = x^5 T(x + 1/x). Check as a polynomial identity by interpolation.
    trace = [3, 4, -5, -5, 1, 1]
    for x in map(Fraction, range(1, 12)):
        if at(lehmer, x) != x**5 * at(trace, x + 1/x):
            raise ArithmeticError("Trace identity")
    points = [-2, Fraction(-17, 10), -1, 0, 1, 2, 3]
    print("Trace signs", [int(at(trace, x) > 0) - int(at(trace, x) < 0) for x in points])
    changes = [a for a, b in zip(points, points[1:]) if at(trace, a) * at(trace, b) < 0]
    if len(changes) != 5 or changes[-1] != 2:
        raise ArithmeticError("Trace root count")
    lo = Fraction("1.1762808182599")
    hi = Fraction("1.1762808182600")
    if not (at(lehmer, lo) < 0 < at(lehmer, hi)):
        raise ArithmeticError("Root interval")
    print("1.1762808182599 < M(L) < 1.1762808182600")
