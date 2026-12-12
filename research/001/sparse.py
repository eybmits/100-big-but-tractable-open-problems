#!/usr/bin/env python3
"""Verify the cyclotomic products in multipliers.tsv by plain integer arithmetic.

Usage: python3 sparse.py measures-200.txt measures-2000.csv
No numerical measures, root solvers, search code or external packages are used.
"""
from argparse import ArgumentParser
from collections import Counter
import csv
from functools import lru_cache
from pathlib import Path
from samples import high_degree, mossinghoff


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    nz = [(j, bj) for j, bj in enumerate(b) if bj]
    for i, ai in enumerate(a):
        if ai:
            for j, bj in nz:
                out[i + j] += ai * bj
    return out


def divide(a, b):
    """Polynomial division by a monic polynomial with an exactness check."""
    temp = a.copy()
    if b[-1] != 1:
        raise ArithmeticError("Nonmonic divisor")
    q = [0] * (len(a) - len(b) + 1)
    for k in range(len(q) - 1, -1, -1):
        q[k] = temp[k + len(b) - 1]
        for j, bj in enumerate(b):
            temp[k+j] -= q[k] * bj
    if any(temp):
        raise ArithmeticError("Inexact division")
    return q


@lru_cache(maxsize=None)
def phi(n):
    if n < 1:
        raise ValueError("Invalid order")
    p = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            p = divide(p, phi(d))
    return p


def expand(field):
    if field == "-":
        return
    for entry in field.split(","):
        a, _, b = entry.partition("-")
        yield from range(int(a), int(b or a) + 1)


def witnesses():
    data = {"M": {}, "C": {}}
    with Path(__file__).with_name("multipliers.tsv").open() as stream:
        table = csv.reader(stream, delimiter="\t")
        next(table)
        for orders, ms, cs in table:
            u = [1]
            if orders != "-":
                for n in map(int, orders.split(",")):
                    u = multiply(u, phi(n))
            for source, field in [("M", ms), ("C", cs)]:
                for line in expand(field):
                    if line in data[source]:
                        raise ValueError("Repeated input row")
                    data[source][line] = u
    return data


def verify(rows, masks, bound):
    hist, coefficients = Counter(), Counter()
    if set(masks) != {line for line, d, p in rows}:
        raise ValueError("Wrong set of input rows")
    for line, d, p in rows:
        u = masks[line]
        v = multiply(p, u)
        if len(v) != d + len(u) or v[-1] != 1:
            raise ArithmeticError(f"Bad product on line {line}")
        size = sum(t*t for t in v)
        if size > bound or max(map(abs, v)) != 1:
            raise ArithmeticError(f"Bound exceeded on line {line}")
        hist[size] += 1
        coefficients[max(map(abs, v))] += 1
    print(len(rows), "products. Squared coefficient norms", sorted(hist.items()))
    print("Maximum absolute coefficients", sorted(coefficients.items()))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("small", type=Path)
    parser.add_argument("large", type=Path)
    args = parser.parse_args()
    data = witnesses()
    verify(mossinghoff(args.small), data["M"], 17)
    verify(high_degree(args.large), data["C"], 7)
