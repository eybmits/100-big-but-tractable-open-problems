"""Finite exclusions in the one-parameter family of general.md."""
from math import isqrt, gcd

Q, B = 180, 7
step = 2*11*17*43


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def A(r):
    return r*(B+r)-Q


rt = [(r, Q*r//A(r)) for r in range(1, 2*Q+B+1)
      if A(r) > 0 and Q*r % A(r) == 0]
rv = [(r, A(r)**2//r**3) for r in divisors(Q**2) if A(r)**2 % r**3 == 0]
tv = [(t, V//t) for t in divisors(Q) if (V := (Q//t-B)**2+4*Q) % t == 0]
print("rt", rt, "rv", rv, "tv", tv)
for r, t in rt:
    assert Q*(B+r) % gcd(Q*Q*step, r*t)
for r, v in rv:
    assert (B+r)**2 % gcd(v, Q*step)
for t, v in tv:
    assert v*t != 4*Q and isqrt(v*t)**2 != v*t

for r in divisors(Q):
    d = Q//r-B-r
    if d <= 0:
        continue
    works = r in (2, 3, 5, 9, 10)
    assert all((((Q*m+B+r)**2 % d) == 0) == works for m in range(0, d*step, step))
    print("II", r, d, works)
