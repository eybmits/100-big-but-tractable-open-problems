#!/usr/bin/env python3
"""Exact bound for the cases with an interior coefficient C from 2 through 12."""
from fractions import Fraction
from functools import lru_cache
from math import comb, gcd, isqrt
from limits import quotient


@lru_cache(maxsize=None)
def twice(n, ell, p, C):
    """Return 2*C^n times the indicated Chebyshev Fourier coefficient."""
    if (n-ell) % 2:
        return 0
    q = (n-ell)//2
    coefficient = (-1)**q * quotient(n*comb(n-q, q), n-q)
    acc = 0
    for j in range(q+1):
        k = ell+2*j
        acc *= C*C
        if k >= p:
            acc += coefficient * comb(k, (k-p)//2)
        if q:
            coefficient = quotient(-coefficient*(n-q)*q, (ell+j+1)*(j+1))
            q -= 1
    return acc


@lru_cache(maxsize=None)
def log_lower(C):
    x = Fraction(C-1, C+1)
    return int(2*10**6*sum(x**(2*i+1)/(2*i+1) for i in range(24)))


def check(r,s,t,C,N):
    H = N//r*r
    if not 100 <= H <= 2000:
        raise ArithmeticError(H)
    tail = (5600000+2200000*C)//(r*isqrt(H))+1
    phases = [0, 2, 1] if (r+s+t) % 2 else [0, 2]
    lower = {b: log_lower(C)-tail for b in phases}
    for j in range(1,N//r+1):
        n = r*j
        v = twice(n, (s-t)*j, (s+t)*j, C)
        for b in phases:
            sign = -(-1)**n * (1, 0, -1, 0)[(b*j) % 4]
            lower[b] += (10**6 * sign * v)//(n*C**n)
    return lower


def main():
    smallest = 10000000
    total = 0
    for r in range(2, 10):
        for s in range(1,r):
            for t in range(min(s,r-s)+1):
                if gcd(r,s,t) != 1 or (r,s,t) == (2,1,1):
                    continue
                for C in range(2,13):
                    for N in [144, 324, 676, 1600]:
                        bounds = check(r,s,t,C,N)
                        if min(bounds.values()) > 230000:
                            break
                    else:
                        raise ArithmeticError((r,s,t,C,bounds))
                    smallest = min(smallest, *bounds.values())
                    total += len(bounds)
                    if N > 324:
                        print("refined", (r,s,t,C), N, bounds, flush=True)
        print("through r =", r, "cases", total, "minimum lower bound", smallest, flush=True)
    print("verified", total, "bounds in millionths, minimum", smallest)


if __name__ == "__main__":
    main()
