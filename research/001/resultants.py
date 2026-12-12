#!/usr/bin/env python3
"""Certify the maximum first crossing of 3^d in one pinned list, including both signs.

Requires python-flint 0.9.0. Pass a local path to either pinned dataset.
Only polynomial coefficients enter the test. The decimal measures are ignored.
"""
import argparse
from fractions import Fraction
from pathlib import Path
from flint import fmpz_poly
from samples import high_degree, mossinghoff

X = fmpz_poly([0, 1])


def scan(rows):
    best = Fraction(0)
    ties = []
    tests = 0
    count = 0
    for line, d, coeff in rows:
        p = fmpz_poly(coeff)
        target = 3**d
        even = {}
        for sign, g in [(1, p), (-1, p(-X))]:
            count += 1
            # Find any witness strictly below the running record. If one
            # exists, the exact first crossing cannot affect the maximum.
            last = (d*best.numerator-1)//best.denominator
            hit = False
            # Test a nearby even index first so the two signs share its value.
            first = last - (last % 2) if last > 1 else last
            order = ([first] if first >= 1 else []) + ([last] if last > first else [])
            for n in (*order, *range(first - 1, 0, -1)):
                if n in even:
                    value = even[n]
                else:
                    value = abs(int(g.resultant((X**n-1) % g)))
                    tests += 1
                    if n % 2 == 0:
                        even[n] = value
                if value >= target:
                    hit = True
                    break
            if hit:
                continue
            # Every smaller positive index was checked. Find the first hit.
            for n in range(max(1, last+1), 32*d+1):
                value = abs(int(g.resultant((X**n-1) % g)))
                tests += 1
                if n % 2 == 0:
                    even[n] = value
                if value >= target:
                    ratio = Fraction(n, d)
                    if ratio > best:
                        best, ties = ratio, []
                    ties.append((line, sign, d, n, value))
                    print("record", best, ties[-1], flush=True)
                    break
            else:
                raise RuntimeError(f"No crossing through 32d on line {line}, sign {sign}")
        if count % (100 if len(rows) <= 1000 else 2000) == 0:
            print("processed", count, "signs,", tests, "resultants", flush=True)
    print("polynomials", count, "exact evaluations", tests)
    print("maximum", best, "all maximizers (line, sign, degree, index, absolute resultant)", ties)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    args = parser.parse_args()
    samples = high_degree if args.data.suffix == ".csv" else mossinghoff
    scan(samples(args.data))
