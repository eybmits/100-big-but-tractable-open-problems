#!/usr/bin/env python3
"""Certify small primitive phase relations for the signed six-term limit theorem.

Python 3 standard library only. Integer arithmetic throughout.
"""
from functools import lru_cache
from math import comb, gcd, isqrt, lcm

COS2 = [2, 1, -1, -2, -1, 1]  # 2 cos(p*pi/3)
SIN = [0, 1, 1, 0, -1, -1]   # 2 sin(p*pi/3)/sqrt(3)


def quotient(a, b):
    q, remainder = divmod(a, b)
    if remainder:
        raise ArithmeticError("Inexact division")
    return q


def atan_inv(x, scale):
    """Integer interval for scale times arctan(1/x)."""
    lo = hi = 0
    power = x
    i = 0
    while True:
        t = scale // ((2*i+1)*power)
        if not t:
            return lo-1, hi+1
        if i % 2:
            lo, hi = lo-t-1, hi-t
        else:
            lo, hi = lo+t, hi+t+1
        power *= x*x
        i += 1


@lru_cache(maxsize=None)
def constants(N):
    scale = 1 << (4*N+64)
    a, b = atan_inv(5, scale)
    c, d = atan_inv(239, scale)
    pi_lo, pi_hi = 16*a-4*d, 16*b-4*c
    root = isqrt(3*scale*scale)
    return lcm(*range(1, 3*N+1)), pi_lo, pi_hi, root


@lru_cache(maxsize=5000)
def middle(p, D):
    # Evaluate the resonant integral J_p(p) by the binomial theorem.
    b = 0
    coefficient = 1
    for i in range(1, p+1):
        coefficient = coefficient*(p+1-i)//i
        if i % 3:
            b -= coefficient * SIN[2*i % 6] * (D//(2*i))
    return b


def integral(n, ell, p, D):
    """Compute I = A/6 + B sqrt(3)/(2*pi*D) as an exact pair A,B."""
    if (n-ell) % 2:
        return 0, 0
    if not (ell < n and ell <= p and (p-ell) % 2 == 0):
        raise ArithmeticError((n, ell, p))
    q = (n-ell)//2
    coeff = (-1)**q * quotient(n*comb(n-q, q), n-q)
    a = b = total_a = total_b = 0
    for k in range(n % 2, n+1, 2):
        if k == p:
            a, b = 1, middle(p, D)
        else:
            num = 4*k*(k-1)
            den = k*k-p*p
            a = quotient(a*num, den)
            b = quotient(b*num + D*(p*SIN[p % 6]-k*COS2[p % 6]), den)
        if k >= ell:
            total_a += a*coeff
            total_b += b*coeff
            if q:
                j = (k-ell)//2
                coeff = quotient(-coeff*(n-q)*q, (ell+j+1)*(j+1))
                q -= 1
    return total_a, total_b


def check(r, s, t, N):
    """Lower bounds in millionths. Require log measure strictly above 0.23."""
    D, pi_lo, pi_hi, root = constants(N)
    count = N//r
    H = count*r
    if H < 100 or H > 2000:
        raise ArithmeticError(H)
    # beta = b*pi/2. For odd relation sum, b=1 and b=3 are equivalent.
    phases = [0, 2, 1] if (r+s+t) % 2 else [0, 2]
    sums = {b: [0, 0] for b in phases}
    for j in range(1, count+1):
        n = j*r
        a, c = integral(n, j*(s-t), j*(s+t), D)
        for b in phases:
            sign = -(-1)**n * (1, 0, -1, 0)[(j*b) % 4]
            sums[b][0] += sign * (D//n) * a
            sums[b][1] += sign * (D//n) * c
    lower = {}
    for b, (a, c) in sums.items():
        if (r,s,t,b) == (4,3,3,2):
            continue  # Exactly the signed Boyd two-variable measure.
        y, z = (root, pi_hi) if c >= 0 else (root+1, pi_lo)
        corr = (10**6 * (a*D*z + 3*c*y)) // (3*D*D*z)
        tail = 2100000//(r*isqrt(H))+1
        lower[b] = 322000 + corr - tail
    return lower


def main():
    smallest = 1000000
    num = 0
    for r in range(2, 10):
        for s in range(1, r+1):
            for t in range(s+1):
                if gcd(r,s,t) != 1 or (r,s,t) == (2,1,1):
                    continue
                for N in [144, 324, 676, 1600]:
                    bounds = check(r, s, t, N)
                    if min(bounds.values()) > 230000:
                        break
                else:
                    raise ArithmeticError((r, s, t, bounds))
                smallest = min(smallest, *bounds.values())
                num += len(bounds)
                if N > 144:
                    print("refined", (r,s,t), N, bounds, flush=True)
        print("through r =", r, "cases", num, "minimum lower bound", smallest, flush=True)
    print("verified", num, "bounds in millionths, minimum", smallest)


if __name__ == "__main__":
    main()
