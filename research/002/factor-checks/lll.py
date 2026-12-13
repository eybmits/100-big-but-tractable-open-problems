"""Small independent exact LLL test for the reciprocal-curve bases.

Only Python's standard library is needed. One tube is synthetic. Another
contains a constructed Egyptian fraction triple with all three elementary
box bounds at least the three-term target. No solution counts are claimed.
"""
from fractions import Fraction as F
from math import gcd, prod
from random import Random


def add(*polynomials):
    out = {}
    for p in polynomials:
        for i, t in p.items():
            out[i] = out.get(i, 0) + t
    return {i: t for i, t in out.items() if t}


def scale(p, t):
    return {i: a * t for i, a in p.items() if a * t}


def mul(p, q):
    out = {}
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            ij = (a + c, b + d)
            out[ij] = out.get(ij, 0) + x * y
    return {i: t for i, t in out.items() if t}


def value(p, v, j):
    return sum(t * v**a * j**b for (a, b), t in p.items())


def columns(L, X, D, xi, beta, La, Y, r):
    # Use v = i-i_0 as original coordinate. This is a unimodular change.
    assert L <= xi < 2 * L and 0 < D <= L / X and X >= 1
    delta = F(Y, L)
    h0 = F(La * L, xi)
    J = lambda x, k: {(i, 0): x * F(-1, xi)**i for i in range(k + 1)}
    v = lambda i: {(i, 0): F(1)}
    y = {(0, 1): F(1), (0, 0): beta}
    w = add(mul(add(v(1), scale(v(0), xi)), y), scale(v(0), -La * L))
    p = 4 if r else 5
    k = r if r else 4
    m = [(i, 0) for i in range(p + 1)] + [(i, 1) for i in range(k + 1)]
    jy = add(y, J(-h0, p), mul(w, J(F(-1, xi), k - 1)))
    cols = [v(i) for i in range(p + 1)] + [jy] + [mul(v(i), w) for i in range(k)]
    bounds = [D**i for i in range(p + 1)]
    if r:
        bounds += [F(La, X**5) + F(delta, X**r)] + [3 * Y * D**i for i in range(r)]
    else:
        assert delta * X**4 <= La
        bounds += [F(2 * La, X**6)] + [3 * Y * D**i for i in range(4)]
        m += [(i, 2) for i in range(3)]
        tj = J(h0, 5)
        jsquared = mul(tj, tj)
        pure = {(i, 0): jsquared[i, 0] - 7 * h0 * tj[i, 0] for i in range(6)}
        lin = mul(add(scale(tj, 2), scale(v(0), -7 * h0)), J(F(1, xi), 3))
        lin = {i: x for i, x in lin.items() if i[0] <= 3}
        cy = add(mul(y, y), scale(y, -7 * h0), scale(pure, -1), scale(mul(w, lin), -1))
        ky = mul(w, add(y, J(-h0, 3)))
        my = mul(w, w)
        cols += [cy, ky, my]
        bounds += [F(5 * La**2, X**7), F(6 * Y * La, X**4), 9 * Y**2]
    assert len(m) == len(cols) == len(bounds)
    assert all(set(c).issubset(m) for c in cols)
    return m, cols, bounds


def inverse(m, cols):
    # Rows are the transformed columns expressed in the original monomials.
    h = len(m)
    a = [[F(c.get(t, 0)) for t in m] + [F(i == j) for j in range(h)]
         for i, c in enumerate(cols)]
    det = F(1)
    for i in range(h):
        j = next(j for j in range(i, h) if a[j][i])
        if j != i:
            a[i], a[j] = a[j], a[i]
            det = -det
        det *= a[i][i]
        a[i] = [x / a[i][i] for x in a[i]]
        for j in range(h):
            if j != i and a[j][i]:
                a[j] = [x - a[j][i] * y for x, y in zip(a[j], a[i])]
    assert det == 1
    return [row[h:] for row in a]


def lll(m, cols, bounds):
    # Rows are the columns W U^(-1), each representing a polynomial.
    h = len(m)
    z = [[int(i == j) for j in range(h)] for i in range(h)]
    vectors = [[t * b for t, b in zip(row, bounds)] for row in inverse(m, cols)]
    mu = [list(map(F, u)) for u in z]
    sq = [F(0)] * h
    for i in range(h):
        for j in range(i + 1):
            dot = sum(x * y for x, y in zip(vectors[i], vectors[j]))
            dot -= sum(mu[i][t] * mu[j][t] * sq[t] for t in range(j))
            if i == j:
                sq[i] = dot
            else:
                mu[i][j] = dot / sq[j]
    swaps = 0

    def reduce_row(i, j):
        q = round(mu[i][j])
        if q:
            for t in range(j + 1):
                mu[i][t] -= q * mu[j][t]
            z[i] = [x - q * y for x, y in zip(z[i], z[j])]

    k = 1
    while k < h:
        p = k - 1
        reduce_row(k, p)
        a = mu[k][p]
        b = sq[k] + a * a * sq[p]
        if b >= F(3, 4) * sq[p]:
            for t in reversed(range(p)):
                reduce_row(k, t)
            k += 1
            continue
        swaps += 1
        z[k], z[p] = z[p], z[k]
        mu[k][:p], mu[p][:p] = mu[p][:p], mu[k][:p]
        mu[k][p] = a * sq[p] / b
        sq[k], sq[p] = sq[k] * sq[p] / b, b
        for i in range(k + 1, h):
            u, v = mu[i][p], mu[i][k]
            mu[i][k] = u - a * v
            mu[i][p] = v + mu[k][p] * mu[i][k]
        k = max(1, p)

    # Recompute the full Gram matrix from the integer polynomial vectors.
    vec = [[sum(x * y for x, y in zip(u, row)) for row in zip(*vectors)] for u in z]
    norms = []
    for i in range(h):
        assert all(abs(mu[i][j]) <= F(1, 2) for j in range(i))
        if i:
            assert sq[i] + mu[i][i - 1]**2 * sq[i - 1] >= F(3, 4) * sq[i - 1]
        for j in range(i + 1):
            dot = sum(x * y for x, y in zip(vec[i], vec[j]))
            assert dot == sum(mu[i][t] * mu[j][t] * sq[t] for t in range(j + 1))
        norms.append(dot)
    assert prod(sq) == prod(bounds)**2
    assert prod(norms) <= (2**(h * (h - 1) // 2)) * prod(sq)
    return swaps, [dict(zip(m, u)) for i, u in enumerate(z) if norms[i] * h < 1]


def synthetic(q=4, seed=2012):
    # Z=2^q, Gamma=Z^3, X=Z^13, Y=Z^-5, Lambda comparable to Z^44.
    rng = Random(seed)
    Z = 2**q
    X, Ga, Y = Z**13, Z**3, F(1, Z**5)
    L = X * Ga
    D = F(Ga, 2)
    xi = L + F(rng.randrange(Z**18), Z**18)
    beta = F(rng.randrange(Z**18), Z**18)
    j0 = rng.randrange(Z**44, 2 * Z**44)
    e0 = F(Y, 2 * L)
    La = xi * (j0 + beta - e0) / L
    assert j0 + beta == La * L / xi + e0
    return (L, X, D, xi, beta, La, Y), j0


def unit_fraction(q=4):
    # A true hard box. Choose the factors of m*d=(k*c-w)(k*c+w)/r
    # so f=c^2-r divides m*d*c^2+1. The gcd identities follow from
    # k^2*f-1=r*m*d and f*b=n*c+1.
    assert q >= 4 and q % 2 == 0
    Z = 2**q
    k, t = Z**4 - 1, 2**(3 * q // 2 - 1)
    w = 1 + t * k**2
    r = (w*w - 1) // (k*k)
    ell = Z**4 + 1
    while gcd(ell, r*k) != 1:
        ell += 2
    # c integral and k*c+w divisible by ell.
    s = (-w * pow(r, -1, k)) % k
    s += k * ((-(2*w + r*s) * pow(r*k, -1, ell)) % ell)
    s += k * ell * ((65 * Z**14 // (64*ell) - s) // (k*ell))
    c, d = (w + r*s) // k, s * ell
    m = (k*c + w) // ell
    b = m*d + k*k - c
    f = c*c - r
    n = m*c*d - f
    assert k*k*f - 1 == r*m*d and f*b == n*c + 1
    assert gcd(m*b*c*d, n) == gcd(b, c) == 1
    x, y, z = c*d, b*d, n*b*c*d
    assert x <= y <= z and F(m, n) == F(1, x) + F(1, y) + F(1, z)
    H, V, W, A = [1 << (p.bit_length()-1) for p in (d, b, c, f)]
    I = F(A, m)
    K = F(V*W*H, n)
    assert m**48 >= n**14 and min(I, H, K)**48 * m**48 >= n**31
    D, L = 2**(3*q - 3), I
    X = 2**(14*q - 1)  # round X down for rational upper bounds on columns
    assert (X*m)**48 <= n**31 < (2*X*m)**48
    assert (2*D)**48 * n**31 < (L*m)**48
    xi, beta = F(f, m), F(-n, m)
    La, Y = F(n*n, m*A), F(8*H, m)
    j0 = b*d
    assert j0 + beta - La*L/xi == F(d, f) <= Y/L
    print(f"true solution n={n} m={m} x={x} y={y} z={z}", flush=True)
    return (L, X, D, xi, beta, La, Y), j0


def example(q, seed):
    data, j0 = synthetic(q, seed) if seed else unit_fraction(q)
    for r in [1, 2, 3, 0]:
        L, X, D, xi, beta, La, Y = data
        # Use the coarser scale Gamma in the three linear tests.
        m, cols, bounds = columns(L, X, F(L, X) if r else D, xi, beta, La, Y, r)
        swaps, short = lll(m, cols, bounds)
        linear = [p for p in short if not any(j == 2 and a for (i, j), a in p.items())]
        print(f"q={q} seed={seed} rank={len(m)} swaps={swaps} short={len(short)} linear={len(linear)}", flush=True)
        for p in short:
            assert value(p, 0, j0) == 0
        if not r and not linear:
            assert len(short) >= 2
            def top(p):
                return {(i, 0): t for (i, j), t in p.items() if j == 2}
            for i, p in enumerate(short):
                for b in short[:i]:
                    rel = add(mul(top(p), b), scale(mul(top(b), p), -1))
                    assert rel and max(j for i, j in rel) < 2
                    assert value(rel, 0, j0) == 0
            print(f"independent eliminations={len(short)*(len(short)-1)//2}", flush=True)


if __name__ == "__main__":
    example(4, 2012)
    example(4, 0)
