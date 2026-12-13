"""Verify the filtered counterexample with Python 3 and exact integer arithmetic.

Run without -O. The optional argument --triples prints all 17 witnesses.
"""
import json
import sys
from itertools import product
from math import gcd, prod
from pathlib import Path


P = 12652397835823190028869
SMALL = [2, 3, 20, 1, 18, 1463, 104, 75]


def primes():
    """Lucas primality test. Each row gives g and all prime factors of n-1."""
    path = Path(__file__).with_name('primality.json')
    data = json.loads(path.read_text(encoding="utf-8"))
    checked = {2}
    for n in sorted(map(int, data)):
        g, factors = data[str(n)]
        assert n > 2 and 1 < g < n
        assert set(factors) <= checked and prod(factors) == n - 1
        assert pow(g, n - 1, n) == 1
        for q in set(factors):
            assert pow(g, (n - 1) // q, n) != 1
        checked.add(n)
    return checked


def square_divisors(n, checked):
    """Factor n over the certified primes and enumerate every divisor of n^2."""
    residual, powers = n, []
    for q in sorted(checked):
        if residual % q:
            continue
        row = [1]
        while residual % q == 0:
            row.extend([row[-1] * q, row[-1] * q**2])
            residual //= q
        powers.append(row)
    assert residual == 1
    return sorted(prod(t) for t in product(*powers))


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O so the certificate checks are enabled.")
    p, checked = P, primes()
    assert p > 31**2 and p % 8 == 5 and p in checked
    seen = {1: set(), 2: set()}

    def record(kind, delta, triple):
        x, y, z = t = tuple(sorted(triple))
        assert x > 0 and 4*x*y*z == p*(x*y + x*z + y*z)
        multiples = [u for u in t if u % p == 0]
        assert len(multiples) == kind
        if kind == 1:
            assert 4*min(u for u in t if u % p) - p == delta
        else:
            assert 4*(min(multiples)//p) - 1 == delta
        assert t not in seen[kind]
        seen[kind].add(t)
        if "--triples" in sys.argv:
            print("  Type", kind, t)

    for c, h in zip(range(3, 32, 4), SMALL, strict=True):
        x, y = (p+c)//4, (1+c)//4
        assert 4*x == p+c and 4*y == 1+c
        assert x % h == 0 and x//h in checked
        first = [d for d in square_divisors(x, checked) if (4*d+1) % c == 0]
        second = [d for d in range(1, y*y+1) if y*y % d == 0 and (p*d+y) % c == 0]
        print(f"delta {c:2d}   Type I {first}   Type II {second}")
        for d in first:
            record(1, c, (x, (p*x + p*p*d)//c, (p*x + x*x//d)//c))
        for d in second:
            record(2, c, ((p*y + y*y//d)//c, p*y, p*((y+p*d)//c)))
    assert (len(seen[1]), len(seen[2])) == (8, 9)
    assert gcd(p, 4) == 1
    print(f"Verified for p = {p}, X = 31. Type I = 8, Type II = 9.")


if __name__ == "__main__":
    verify()
