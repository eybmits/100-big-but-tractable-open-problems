"""Independent checks for the pointwise, line, and determinant arguments.
Run from the session directory with python3 factor-checks/verify.py
"""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, isqrt
from random import Random


def scale(x):
    return 1 << (x.bit_length() - 1)


def solutions(m, n):
    for x in range(n // m + 1, 3 * n // m + 1):
        u, v = m * x - n, n * x
        for y in range(max(x, v // u + 1), 2 * v // u + 1):
            z, rem = divmod(v * y, u * y - v)
            if rem == 0:
                assert z >= y
                yield x, y, z


def convergent(c, a, numerator, denominator):
    """Integer recurrence for a short vector with w = c r (mod a)."""
    X = isqrt(numerator // denominator)
    if X == 0:
        return 0, a
    if X >= a:
        return a, 0
    p, pp, q, qq, t, u = 0, 1, 1, 0, c, a
    while t:
        quot, rem = divmod(u, t)
        nq = quot * q + qq
        if nq > X:
            return q, c * q - a * p
        p, pp, q, qq, t, u = quot * p + pp, p, nq, q, rem, t
    raise AssertionError("The reduced denominator should be a > X")


def check_lines(m, n, A, B, C, a, b, c, d, counts):
    R, S = gcd(B, C), gcd(A, C)
    s, t = c * d, b * d
    f, g = m * a * s - A, m * a * t - B
    F, G = scale(f), scale(g)
    assert f * g == A * B + C * m * a**2 * d
    assert b * f == B * c + C * a and c * g == A * b + C * a
    assert gcd(m * a, R * S) == gcd(a, A * S) == gcd(a, B * R) == 1
    s0, t0 = A * pow(m * a, -1, R) % R, B * pow(m * a, -1, S) % S
    i, j = (s - s0) // R, (t - t0) // S
    assert s == s0 + R * i and t == t0 + S * j
    slope = -B * R * pow(A * S, -1, a) % a
    shift = -(B * s0 + A * t0) * pow(A * S, -1, a) % a
    assert (j - slope * i - shift) % a == 0
    P, Q0 = a * F * S, G * R
    r, w = convergent(slope, a, P, Q0)
    assert r or w
    assert (w - slope * r) % a == 0
    assert r * r * Q0 <= P and w * w * P <= a * a * Q0
    h = r * j - w * i
    assert (h - r * shift) % a == 0
    D = R * r * t0 - S * w * s0 + R * S * h
    assert D == R * r * t - S * w * s and D % d == 0
    if D == 0:
        gcd0 = gcd(S * w, R * r)
        assert b == S * w // gcd0 and c == R * r // gcd0
    counts["D=0" if D == 0 else "D!=0"] += 1
    counts["tilted" if r and w else "axis"] += 1
    # Tests of the alternative CRT coordinates from pointwise §4.
    f0, g0 = (m * a * s0 - A) % (m * a * R), (m * a * t0 - B) % (m * a * S)
    ii, jj = (f - f0) // (m * a * R), (g - g0) // (m * a * S)
    assert (f0 * g0 - A * B) % (m * a) == 0
    assert (B * R * ii + A * S * jj - (f0 * g0 - A * B) // (m * a)) % a == 0
    return f, g, R, S


def check_triple(m, n, x, y, z, counts):
    xs = (x, y, z)
    gs = tuple(gcd(n, den) for den in xs)
    A, B, C = (n // gi for gi in gs)
    u, v, w = (den // gi for den, gi in zip(xs, gs))
    d = gcd(u, v, w)
    a, b, c = gcd(u, v) // d, gcd(v, w) // d, gcd(u, w) // d
    assert gcd(A, B, C) == gcd(a, b) == gcd(a, c) == gcd(b, c) == 1
    assert (u, v, w) == (a * c * d, a * b * d, b * c * d)
    assert A * b >= B * c >= C * a
    assert m * a * b * c * d == A * b + B * c + C * a
    f, g, R, S = check_lines(m, n, A, B, C, a, b, c, d, counts)
    check_lines(m, n, A, C, B, c, b, a, d, counts)
    T = gcd(A, B)
    assert gcd(R, S) == gcd(R, T) == gcd(S, T) == 1
    assert n % (A * B * C // (R * S * T)) == 0
    b0, c0 = B // (R * T), C // (R * S)
    assert n % (A * R * b0 * c0) == 0
    ell = m * b * c * d - C
    assert ell % T == 0 and a * ell == A * b + B * c
    U, V, W, H, F, G = map(scale, (a, b, c, d, f, g))
    assert m * U * W * H <= 3 * A and A < 8 * m * U * W * H
    assert F * V <= 4 * B * W and B * W < 4 * F * V
    if min(U * W, U * H, W * H)**2 * m > n:
        counts["hard"] += 1
        assert m * max(U, W, H)**2 <= 9 * n
        assert min((A * B * T * W**2)**2, (A * C * S * U**2)**2) <= m * n * (R * S * T * U**2 * W**2)**2
    # The Q,W,D keys and the direct CRT formula for z.
    D = gcd(x, y)
    L = x * y // D
    zL = gcd(z, L)
    eta, pi, Lp = gcd(n, z), z // zL, L // zL
    Q0, shift = z // (eta * pi), x - n // m
    assert D % (a * d) == 0 and n % pi == Lp % (n // eta) == 0
    assert m * z % eta == 0
    assert z == eta * (Q0 * pi + (pow(m, -1, pi) * (n // eta)) % pi)
    assert D * Q0 * n <= x * y
    if Q0 and shift > 1:
        assert shift * D * Q0 * m**3 <= 36 * n**2
    counts["triples"] += 1
    counts["ties"] += int(x == y or y == z)


def check_first_terms(m, n, counts):
    if gcd(m, n) != 1:
        return
    exceptional = set()
    prev = {}
    ustar = m - (n % m)
    for x in range(n // m + 1, 4 * n // m + 1):
        u = m * x - n
        h = gcd(n, x)
        g = gcd(u, n * x)
        assert u >= ustar and h * h % g == 0
        if u < m * h:
            assert h not in exceptional
            exceptional.add(h)
            counts["exceptional"] += 1
        if h in prev:
            assert u - prev[h] >= m * h
        prev[h] = u
        counts["first"] += 1


def determinant(mat):
    a = [list(map(Q, row)) for row in mat]
    d = Q(1)
    for i in range(len(a)):
        row = next((r for r in range(i, len(a)) if a[r][i]), None)
        if row is None:
            return Q(0)
        if row != i:
            a[i], a[row] = a[row], a[i]
            d *= -1
        d *= a[i][i]
        for j in range(i + 1, len(a)):
            q = a[j][i] / a[i][i]
            for k in range(i, len(a)):
                a[j][k] -= q * a[i][k]
    return d


def check_dets(reps=400):
    rng = Random(20261213)
    nonsingular = 0
    for _ in range(reps):
        L = rng.randint(8, 200)
        La = rng.randint(1, L ** 6)
        D = rng.randint(7, L - 1)
        alpha, beta = Q(rng.randrange(17), 17), Q(rng.randrange(-9, 10), 11)
        old = []
        new = []
        X = L + alpha
        delta = Q(0)
        for v in rng.sample(range(D + 1), 8):
            i = L + v
            j = int(Q(La * L, i + alpha) - beta) + rng.randrange(-2, 4)
            err = j + beta - Q(La * L, i + alpha)
            delta = max(delta, abs(err))
            old.append((1, i, i*i, i**3, i**4, j, i*j, i*i*j))
            rem = Q(-La * L * v**5, (v + X) * X**5)
            new.append((1, v, v*v, v**3, v**4, rem + v*v*err/(X*X),
                        (v+X)*err, v*(v+X)*err))
        a, b = determinant(old), determinant(new)
        assert a == b
        bound = 40320 * 4 * (Q(La, L**5)*(delta*L)**2 * D**16 + delta**3 * D**13)
        assert abs(b) <= bound
        nonsingular += bool(a)
    print("determinant identities:", reps, "nonzero:", nonsingular)


if __name__ == "__main__":
    counts = Counter()
    for n in range(1, 129):
        for m in range(1, 4 * n + 1):
            if gcd(m, n) != 1:
                continue
            check_first_terms(m, n, counts)
            if m > 3 * n:
                continue
            counts["targets"] += 1
            for triple in solutions(m, n):
                check_triple(m, n, *triple, counts)
        if n == 96:
            print("n<=96", sorted(counts.items()))
    print("n<=128", sorted(counts.items()))
    check_dets()
