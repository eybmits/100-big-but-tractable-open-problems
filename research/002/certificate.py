"""Erdos--Straus, Bradford Type II obstruction, exact standard-library check."""
from math import gcd, isqrt

p = 8813281
assert all(p % i for i in range(2, isqrt(p) + 1))
assert p % 24 == 1


def divisor(n, modulus):
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            for s in (d, n // d):
                if (s + 1) % modulus == 0:
                    return s
    return None


# If a,b,t >= 131, 4tab - (a+b)/h >= 4*131**3 - 2*131.
assert 4 * 131**3 - 2 * 131 > p
for h in (1, 2, 4):
    for i in range(1, 131):
        # If i = a or b, use (4hti-1)b = hp+i (interchanging a,b).
        assert divisor(h*p+i, 4*h*i) is None
        # If i = t, use (4hia-1)(4hib-1) = 4h^2ip+1.
        assert divisor(4*h*h*i*p+1, 4*h*i) is None
    print("No Type II with h =", h)


# Explicit Type I in Bradford's notation.
A, ell = 20999, 20
M = 4 * ell * (4*A-ell) // gcd(4, ell)**2
assert A % 4 == 3 and 1 <= ell <= 2*A and gcd(A, ell) == 1
assert (A*p+1) % M == 0
x, y, z = (A*p+1)//(4*A-ell), (A*p+1)//ell, p*((A*p+1)//4)
assert 4*x*y*z == p*(y*z+x*z+x*y)
print("Type I", A, ell, M, (x, y, z))


# Restoring unrestricted h permits a Type II solution at h=5 (Dahan).
h, a, s = 5, 1, 2099
b, t = divmod(h*p+a, s)[0], (s+1)//(4*h*a)
assert 4*h*t*a*b == h*p + a + b
x, y, z = t*a*b, p*h*t*a, p*h*t*b
assert 4*x*y*z == p*(y*z+x*z+x*y)
print("Unrestricted Type II", h, a, b, t, (x, y, z))
