#!/usr/bin/env python3
"""Identify signed Boyd lifts in two samples by exact multiplication."""
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path
import sys
from boyd import member, L, H, exceeds
from sparse import multiply, phi, witnesses
from samples import high_degree, mossinghoff


def masks():
    orders = [7, 12, 14, 15, 30]
    for k in range(4):
        for selected in combinations(orders, k):
            u = [1]
            for n in selected:
                u = multiply(u, phi(n))
            if len(u) <= 15:
                yield selected, u


def match(p, choices):
    for selected, u in choices:
        v = multiply(p, u)
        if sum(x != 0 for x in v) != 7:
            continue
        m = (len(v)-1)//2
        b, a = [m-i for i in range(1, m) if v[i]]
        if a+b != m or gcd(a, b) != 1 or abs(v[m]) != 1:
            continue
        s, t = v[m-a]*v[m], v[m-b]*v[m]
        if abs(s) == abs(t) == 1 and v == [s*t*x for x in member(a, b, s, t)]:
            return selected, (a, b, s, t)
    return None


def high(path):
    counts, degrees = Counter(), []
    choices = list(masks())
    for line, d, p in high_degree(path):
        result = match(p, choices)
        if result is None:
            degrees.append(d)
            if not exceeds(p, 12):
                raise ArithmeticError((line, d))
            counts["extra, large"] += 1
        else:
            orders, (a, b, s, t) = result
            if a+b >= 64:
                counts["analytic, large"] += 1
            elif p == L or p == H:
                counts["L" if p == L else "H"] += 1
            elif exceeds(p, 12):
                counts["small degree, large"] += 1
            else:
                raise ArithmeticError((line, d))
    print("Other degrees", degrees)
    print("verified", sum(counts.values()), dict(counts))
    if degrees != [12, 16, 32] or counts["L"] != 1 or counts["H"] != 1:
        raise ArithmeticError((degrees, counts))


def small(path):
    # This part requires python-flint. It also checks the rows outside
    # the analytic families directly by root squaring and exact identities.
    from six import classify, fmpz_poly

    counts, matches = Counter(), Counter()
    choices = list(masks())
    ms = witnesses()["M"]
    for line, d, p in mossinghoff(path):
        size = sum(x != 0 for x in multiply(p, ms[line]))
        is_boyd = match(p, choices) is not None
        if size <= 5:
            matches["five"] += 1
        if is_boyd:
            matches["Boyd"] += 1
        if is_boyd and size <= 5:
            matches["both"] += 1
        label = classify(fmpz_poly(p))
        if label != "large":
            print(line, d, label)
        counts[label] += 1
    print("verified", sum(counts.values()), dict(counts), dict(matches))
    if counts != {"large": 10234, "L": 1, "H": 1}:
        raise ArithmeticError(counts)
    if matches != {"five": 6110, "Boyd": 3095, "both": 6}:
        raise ArithmeticError(matches)


if __name__ == "__main__":
    high(Path(sys.argv[1]))
    if len(sys.argv) > 2:
        small(Path(sys.argv[2]))
