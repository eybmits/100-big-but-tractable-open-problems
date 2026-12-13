"""Verify the prime-square example with Python 3.9+ and no external packages.

Use python3 square_check.py without -O. A complete factorization of N-1
certifies primality by finding an element of order N-1 in (Z/NZ)*.
"""
from math import gcd, isqrt, prod


def small_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def lucas(n, g, factors):
    assert prod(factors) == n - 1
    assert all(map(small_prime, factors))
    assert pow(g, n - 1, n) == 1
    for r in set(factors):
        assert gcd(pow(g, (n - 1) // r, n) - 1, n) == 1


def check(n, x, y, z):
    assert x > 0 and y > 0 and z > 0
    assert 4*x*y*z == n*(x*y + x*z + y*z)


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    sign = 1
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if a % 4 == n % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions when checking this certificate")
    q = 163
    assert small_prime(q)
    factors = [2, 22189] + [r for r in range(3, q) if small_prime(r)]
    p = 1 + 4*prod(factors)
    k = (p + 3)//4
    lucas(p, 163, factors + [2, 2])
    lucas(k, 3, factors)
    assert p % 24 == 1 and p % q == q - 1 and k % 3 == 1
    for c in range(3, q, 4):
        assert jacobi(p, c) == 1
        # Independently exclude a Type II divisor witness of modulus c.
        m = (c + 1)//4
        for a in range(1, m + 1):
            for t in range(1, m//a + 1):
                if m % (a*t) == 0:
                    assert (p*t + a) % c
    h, v = (q + 1)//4, (p + 1)//q
    check(p, h*v, p*h, p*h*v)
    y = (p + 15)//4
    assert y % (2*373) == 0
    check(p, y, 25*p*y//2, 25*p*y//373)
    x = (p*p + q)//4
    check(p*p, x, p*x*v, p*p*x*v)
    print("p =", p)
    print("(p+3)/4 =", k)
    print("First shift at p^2 and first Type II modulus at p =", q)


if __name__ == "__main__":
    main()
