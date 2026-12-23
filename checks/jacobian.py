#!/usr/bin/env python3
"""Check the counterexample to the Jacobian conjecture in dimension 3 with exact integers.

A polynomial is a dict {(i, j, k): coefficient of x^i y^j z^k}.
"""
from itertools import permutations


def add(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


def mul(*ps):
    r = {(0, 0, 0): 1}
    for p in ps:
        s = {}
        for a, v in r.items():
            for b, w in p.items():
                k = tuple(i + j for i, j in zip(a, b))
                s[k] = s.get(k, 0) + v * w
        r = {k: v for k, v in s.items() if v}
    return r


def num(n):
    return {(0, 0, 0): n}


def diff(p, i):
    return {tuple(e - (j == i) for j, e in enumerate(k)): v * k[i] for k, v in p.items() if k[i]}


def value(p, point):
    return sum(v * point[0] ** k[0] * point[1] ** k[1] * point[2] ** k[2] for k, v in p.items())


x, y, z = {(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1}
u = add(num(1), mul(x, y))                # 1 + xy
w = add(num(4), mul(num(3), x, y))        # 4 + 3xy
F = [
    add(mul(u, u, u, z), mul(y, y, u, w)),
    add(y, mul(num(3), x, u, u, z), mul(num(3), x, y, y, w)),
    add(mul(num(2), x), mul(num(-3), x, x, y), mul(num(-1), x, x, x, z)),
]
det = {}
for s in permutations(range(3)):
    sign = (-1) ** sum(s[j] > s[i] for i in range(3) for j in range(i))
    det = add(det, mul(num(sign), *(diff(F[i], s[i]) for i in range(3))))

a, b = (0, 2, -16), (1, -1, 5)
image_a, image_b = (tuple(value(f, p) for f in F) for p in (a, b))
assert det == num(-2), det
assert image_a == image_b == (0, 2, 0), (image_a, image_b)
print('The Jacobian determinant is -2 everywhere.')
print(f'F{a} = F{b} = {image_a}, so F has no inverse.')
