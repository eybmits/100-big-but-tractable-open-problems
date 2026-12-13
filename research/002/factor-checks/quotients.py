"""Independent integer checks for the three- and four-term bounds and shift criteria."""
from collections import Counter
from math import gcd, isqrt, lcm


def prime(n):
    return n >= 2 and all(n % k for k in range(2, 1 + isqrt(n)))


def ordered_binary(a, b, first=1):
    """a/b = 1/y + 1/z, first <= y <= z, scanning y directly."""
    for y in range(max(first, b // a + 1), 2 * b // a + 1):
        z, residue = divmod(y * b, a * y - b)
        if not residue:
            assert first <= y <= z
            yield y, z


def check_pointwise(stop=112):
    stats = Counter()
    for n in range(1, stop + 1):
        for m in range(1, 4 * n + 1):
            if gcd(m, n) != 1:
                continue
            if m <= 3 * n:
                stats["triple inputs"] += 1
                for x in range(n // m + 1, 3 * n // m + 1):
                    for y, z in ordered_binary(m * x - n, n * x, x):
                        stats["triples"] += 1
                        d = gcd(x, y)
                        L = lcm(x, y)
                        eta = gcd(n, z)
                        pi = z // gcd(z, L)
                        Q = z // (eta * pi)
                        W = x - n // m
                        L1 = L // gcd(z, L)
                        assert L1 * (m * z - n) == n * pi * ((x + y) // d)
                        assert n % pi == L1 % (n // eta) == 0
                        recovered = eta * (Q * pi + (n // eta * pow(m, -1, pi)) % pi)
                        assert z == recovered
                        if gcd(eta, pi) > 1:
                            stats["eta,pi share a factor"] += 1
                        assert d * Q * n <= x * y
                        if not Q:
                            stats["Q=0"] += 1
                        elif W == 1:
                            stats["W=1,Q>0"] += 1
                        else:
                            stats["Q>0,W>1"] += 1
                            assert W * m <= 2 * (m * x - n)
                            assert W * d * Q * m**3 <= 36 * n**2
            stats["quadruple inputs"] += 1
            by_h = {}
            for x in range(n // m + 1, 4 * n // m + 1):
                u = m * x - n
                h = gcd(n, x)
                g = gcd(u, n * x)
                assert m - n % m <= u <= 3 * n
                assert g == h * gcd(u // h, h) and (h * h) % g == 0
                assert u - by_h.get(h, -m * h) >= m * h
                by_h[h] = u
                if g > h:
                    stats["g>h"] += 1
                if u < m * h:
                    stats["small u"] += 1
                stats["quadruple prefixes"] += 1
    print("Pointwise", dict(stats))


def divs(n):
    for k in range(1, 1 + isqrt(n)):
        if n % k == 0:
            yield k
            if k * k < n:
                yield n // k


def check_threshold(stop=500):
    stats = Counter()
    for p in range(3, stop + 1, 2):
        if not prime(p):
            continue
        for c in range(3 if p % 4 == 1 else 5, p, 4):
            x = (p + c) // 4
            target1 = {d for d in divs(x * x) if (4 * d + 1) % c == 0}
            target2 = {d for d in divs(x * x) if (d + x) % c == 0}
            counted1 = set()
            counted2 = set()
            for y, z in ordered_binary(c, p * x):
                assert x < y and y < z
                places = [w for w in (y,z) if w % p == 0]
                if len(places) == 1:
                    b = c * places[0] - p * x
                    assert b % (p * p) == 0
                    counted1.add(b // (p * p))
                    stats["Type I"] += 1
                else:
                    assert len(places) == 2
                    counted2.update((c * w - p * x) // p for w in places)
                    stats["Type II"] += 1
            assert counted1 == target1 and counted2 == target2
            assert all(x * x // d in counted2 and d != x for d in counted2)
            stats["shifts"] += 1
            stats["composite c"] += int(not prime(c))
    print("Threshold",dict(stats))


if __name__ == "__main__":
    check_pointwise()
    check_threshold()
