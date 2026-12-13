"""Exhaustive integer check of two counterexamples to Jiang v1, Conjecture 8.11."""
from math import isqrt


def square_divisors(n):
    ds = [1]
    r = 2
    while r * r <= n:
        v = 0
        while n % r == 0:
            v += 1
            n //= r
        if v:
            ds = [d * r**k for d in ds for k in range(2*v+1)]
        r += 1
    if n > 1:
        ds = [d * u for d in ds for u in (1, n, n*n)]
    return ds


def enumerate_triples(m, p):
    assert 4 <= m < p and (p+1) % m == 0
    assert all(p % i for i in range(2, isqrt(p)+1))
    out = []
    for x in range(p//m+1, 3*p//m+1):
        assert x < p
        e, t = m*x-p, p*x
        for d in square_divisors(x):
            for D in (d, d*p, d*p*p):
                if D > t or (D+t) % e:
                    continue
                q = t*t//D
                assert D*q == t*t and (q+t) % e == 0
                y, z = (D+t)//e, (q+t)//e
                if x <= y:
                    assert y <= z
                    assert m*x*y*z == p*(y*z+x*z+x*y)
                    kind = int(y % p == 0) + int(z % p == 0)
                    assert kind in (1, 2)
                    mult = 1 if x == y or y == z else 2
                    out.append((kind, x, y, z, mult))
    assert len(out) == len(set(out))
    totals = [sum(w for t, x, y, z, w in out if t == k) for k in (1, 2)]
    return sorted(out), totals


if __name__ == "__main__":
    for p, expected in ((51941, [9, 9]), (784541, [11, 13])):
        results, counts = enumerate_triples(66, p)
        print("m=66, p =", p, "ordered pairs by type", counts)
        for row in results:
            print(*row)
        assert counts == expected
