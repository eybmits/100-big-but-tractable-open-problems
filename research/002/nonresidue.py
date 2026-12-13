"""A minimum-product nonresidue need not supply the desired divisor."""
from math import gcd, isqrt

p = 908041
assert p % 24 == 1 and all(p % i for i in range(2, isqrt(p)+1))


def divisors(n):
    return {d for i in range(1, isqrt(n)+1) if n % i == 0 for d in (i, n//i)}


def negative(n):
    return pow(n, (p-1)//2, p) == p-1


for a in range(1, 6):
    for b in range(1, 5//a+1):
        if gcd(a, b) > 1:
            continue
        n = a*p+b
        ds = divisors(n)
        assert not any((d+1) % (4*a*b) == 0 or (d+p) % (4*a*b) == 0 for d in ds)
        ns = [d for d in ds if negative(d)]
        if (a, b) == (5, 1):
            assert n == 2*3*11*68791
            assert {q for q in ns if len(divisors(q)) == 2} == {11, 68791}
            assert {d % 5 for d in ds} == {1, 2, 3}
        else:
            assert not ns
c, r = 76, 7
assert negative(c) and (-p) % c == r and (c+1) % r == 0
h, t = 11, 2987
assert p+r == 4*t*c
x, y, z = t*c, p*h*t, p*h*t*c
assert 4*x*y*z == p*(y*z+x*z+x*y)
print(p, x, y, z)
