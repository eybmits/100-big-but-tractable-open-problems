"""Check all parameter tuples of measured modulus at most 4096.

Run using python3 checks/rows.py from the session directory. No third-party dependencies or random choices.
"""
from collections import Counter
from math import gcd, isqrt

LIMIT = 4096
tested = Counter()
reduced = Counter()
divisors = [[] for _ in range(LIMIT + 2)]
for value in range(1, LIMIT + 2):
    for multiple in range(value, LIMIT + 2, value):
        divisors[multiple].append(value)


def factors(n):
    if n < len(divisors):
        yield from divisors[n]
        return
    for small in range(1, isqrt(n) + 1):
        if n % small == 0:
            yield small
            if n != small**2:
                yield n // small


def split(n, q):
    exp = 0
    while n % q == 0:
        n //= q
        exp += 1
    return exp, n


def certificates(m):
    if m % 4 == 3:
        for a in factors((m + 1) // 4):
            for d in factors((m + 1) // (4 * a)):
                yield 'II.2', -4 * a**2 * d % m, a, d, m
    if m % 4:
        return
    for a in factors(m // 4):
        b = m // (4 * a)
        for f in factors(4 * a**2 * b + 1):
            yield 'I.1', -f % m, a, b, f
        for e in factors(a + b):
            if gcd(m, e) == 1:
                yield 'I.4', -pow(e, -1, m) % m, a, b, e
                yield 'II.1', -e % m, a, b, e
        for f in factors(b):
            j = b // f
            h = 4 * a * j
            if gcd(f, h) != 1:
                continue
            yield 'II.3', (-4 * a**2 * j - f) % m, a, j, f
            for x in range(-f % h, m, h):
                if (a * x + j) % f == 0:
                    yield 'I.2', x, a, j, f
                if (x**2 + 4 * a**2 * j) % f == 0:
                    yield 'I.3', x, a, j, f


def denominator_test(p, x, y, z):
    assert min(x, y, z) > 0
    assert 4 * x * y * z == p * (x * y + x * z + y * z)


def check_b(u, v, A, D, N):
    assert min(u, v, A, D) > 0 and (u + v) % A == 0
    E = (u + v) // A
    assert N == 4 * D * u * v - E
    assert N % 2 == 0 or isqrt(N)**2 != N or gcd(N, u * v) > 1
    f = 4 * A * D * u - 1
    assert f * (4 * A * D * v - 1) == 4 * A**2 * D * N + 1
    assert f * v == A * N + u
    u, v = sorted((u, v))
    assert E**2 * (u * D) * (u * A) * (D * A) <= N**2
    assert N + 4 * D * u**2 == E * (4 * D * u * A - 1)


def check_c(c, h, d, t, N):
    assert min(c, h, d, t) > 0 and (c + h) % t == 0
    assert N * t == 4 * c * d * h - 1
    c, h = sorted((c, h))
    b = (c + h) // t
    R = 4 * c * d * b - N
    assert 0 < R <= N + 2 and t * R == 4 * c**2 * d + 1
    assert (N**2 + 4 * b**2 * d) % R == (N * c + b) % R == 0
    assert t * R * (b * d)**2 * (c * b) <= 5 * N**3


def reduce_row(row, x, a, b, f, q, k):
    N = q**k
    if row in ('I.1', 'I.3', 'II.3') and (a * b) % q == 0:
        i, A = split(a, q)
        j, D = split(b, q)
        assert i + j == k and i < k and (4 * a**2 * b + 1) % f == 0
        u = (f + 1) // (4 * A * D)
        v = ((4 * a**2 * b + 1) // f + 1) // (4 * A * D)
        check_b(u, v, A, D, q**(k + i))
        assert (x - 1 + 4 * A * D * u) % N == 0
        return 'A'
    if row in ('I.2', 'I.4', 'II.1') and (a * b) % q == 0:
        (j, u), (i, A) = sorted((split(a, q), split(b, q)))
        D = (f + 1) // (4 * A * u)
        v = (q**(i - j) * A + u) // f
        assert i + j == k and f == 4 * A * u * D - 1
        check_b(u, v, A, D, q**(i - j))
        assert (f * x + 1 if row == 'I.4' else x + f) % N == 0
        return 'B'
    assert f % N == 0
    if row == 'I.2':
        c, h, d = b, a, (f + 1) // (4 * a * b)
    else:
        c, h, d = a, (f + 1) // (4 * a * b), b
    check_c(c, h, d, f // N, N)
    if row == 'I.3':
        assert (x**2 + 4 * c**2 * d) % N == 0
        return 'D'
    assert (x * h + c) % N == 0
    return 'C'


distinct = 0
for m in range(1, LIMIT + 1):
    powers = [(q, *split(m, q)) for q in factors(m) if q >= 5 and len(divisors[q]) == 2]
    squares = {i**2 % m for i in range(m)}
    residues = set()
    for row, x, a, b, f in certificates(m):
        tested[row] += 1
        assert 0 < x < m and gcd(x, m) == 1 and x not in squares
        residues.add(x)
        if row == 'I.1':
            c, e = (x + f) // m, (4 * a**2 * b + 1) // f
            v = c * e - a
            denominator_test(x, a * v * b * x, a * c * b, v * c * b)
        if row == 'II.2':
            h = (f + 1) // (4 * a * b)
            assert (h * x + a) % f == 0
            v = (h * x + a) // f
            denominator_test(x, a * b * v, a * b * h * x, v * b * h * x)
        for q, k, M in powers:
            if (x - 1) % M == 0 and (x - 1) % q:
                transfer = reduce_row(row, x, a, b, f, q, k)
                reduced[row, transfer] += 1
                reduced['exponent', k] += 1
    distinct += len(residues)

print('Bound', LIMIT, 'distinct (modulus, residue)', distinct)
print('Rows', sum(tested.values()), sorted(tested.items()))
print('Reductions', sum(v for (r, _), v in reduced.items() if r != 'exponent'), sorted(reduced.items()))
