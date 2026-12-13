"""Prove the filtered comparison below 31 by a finite reduction. No packages."""
from functools import cache
from math import gcd, isqrt, lcm


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


@cache
def divisors(n):
    small = [k for k in range(1, isqrt(n) + 1) if n % k == 0]
    return small + [n // k for k in reversed(small) if k*k != n]


def small(p):
    # Enumerate x <= y <= z directly. x <= 3p/4 and y <= 2/(4/p - 1/x).
    score = [0]*7
    for x in range(p//4 + 1, 3*p//4 + 1):
        for y in range(x, 2*p*x//(4*x-p) + 1):
            t = (4*x-p)*y - p*x
            if t <= 0 or p*x*y % t:
                continue
            z = p*x*y//t
            if z < y:
                continue
            multiples = [u for u in (x,y,z) if u % p == 0]
            assert len(multiples) in (1, 2)
            if len(multiples) == 1:
                delta = 4*x-p
                sign = 1
            else:
                delta = 4*(multiples[0]//p)-1
                sign = -1
            for j in range(7):
                if delta <= 4*j+3:
                    score[j] += sign
    return score


@cache
def first_bound(c, h, r):
    # r = p mod c. For q=x/h not dividing h^2, all d*q^i below are distinct.
    q = r*pow(4*h, -1, c) % c
    return sum((4*d*s+1) % c == 0 for d in divisors(h*h) for s in (1,q,q*q))


@cache
def second_bound(y, r):
    # Dropping Z >= Y can only overcount.
    return sum((r*d + y) % (4*y-1) == 0 for d in divisors(y*y))


def lower(a):
    score, total = [], 0
    for y in range(1, 8):
        c, f = 4*y-a%4, 4*y-1
        h = gcd((a+c)//4, 60)
        total += min(first_bound(c, h, r%c) - second_bound(y, r%f)
                     for r in range(a, lcm(240, c, f), 240) if gcd(r, c*f) == 1)
        score.append(total)
    return score


def exceptional(p):
    assert p > 31
    score, total = [], 0
    for y in range(1, 8):
        c, f = 4*y-p%4, 4*y-1
        x = (p+c)//4
        total += sum((4*d+1)%c == 0 for d in divisors(x*x))
        total -= second_bound(y, p%f)
        score.append(total)
    return score


def check(label, rows):
    minima = list(map(min, zip(*rows, strict=True)))
    assert len(minima) == 7 and min(minima) >= 0
    print(label, len(rows), minima)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    check("Small primes", [small(p) for p in range(7,32) if prime(p) and p%8 != 1])
    for b in (3, 5, 7):
        check(f"Mod 8 = {b}", [lower(a) for a in range(b,240,8) if gcd(a,240) == 1])
    possible = {4*x-c for x in divisors(60**3) for c in range(1,28,2)}
    check("Exceptional primes", [exceptional(p) for p in sorted(possible)
                                 if p > 31 and p%8 != 1 and prime(p)])
