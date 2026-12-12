"""Independent exact six-term divisibility check using pairs of remainders."""
from collections import defaultdict
from math import gcd
from boyd import L, H


def test(f, step, twist):
    # Modulus f(twist * X**step). Both target degrees are even.
    d = step * (len(f)-1)
    modulus = [0]*d
    for i, c in enumerate(f[:-1]):
        modulus[step*i] = c * twist**i
    remainders = [(1,) + (0,)*(d-1)]
    for _ in range(400):
        v = remainders[-1]
        remainders.append(tuple(x - v[-1]*y for x, y in zip((0,)+v[:-1], modulus)))
    for m in range(3, 201):
        for sign in (-1, 1):
            def pair(i):
                return tuple(u + sign*v for u, v in zip(remainders[m+i], remainders[m-i]))
            target = pair(m)
            previous = defaultdict(list)
            for b in range(1, m):
                current = pair(b)
                for A in (-1, 1):
                    wanted = tuple(-x-A*y for x, y in zip(target, current))
                    for a, B in previous[wanted]:
                        if gcd(a, b, m) == 1:
                            yield m, b, a, sign, A, B
                for B in (-1, 1):
                    previous[tuple(B*x for x in current)].append((b, B))


def cyclotomic_cofactor(key, f, step, twist):
    m, b, a, sign, A, B = key
    p = [0]*(2*m+1)
    p[0], p[m-a], p[m-b] = sign, sign*B, sign*A
    p[-1], p[m+a], p[m+b] = 1, B, A
    d = step*(len(f)-1)
    q = [0]*(2*m-d+1)
    for i in range(len(q)-1, -1, -1):
        q[i] = p[i+d]
        for j,c in enumerate(f):
            p[i+step*j] -= q[i]*twist**j*c
    if any(p):
        raise ArithmeticError("Inexact division")
    # Use Kronecker via exact root squaring and eventual repetition.
    seen = set()
    for _ in range(40):
        v = tuple(q)
        if v in seen:
            return True
        if max(map(abs, q)).bit_length() > len(q):
            return False
        seen.add(v)
        q = [(-1)**(len(v)-1)*sum((-1)**j*v[j]*v[2*i-j]
             for j in range(max(0,2*i-len(v)+1),min(len(v),2*i+1))) for i in range(len(v))]
    raise ArithmeticError("Unclassified cofactor")


if __name__ == "__main__":
    for name, f in (("L",L),("H",H)):
        hits = set()
        good = set()
        for step in (1, 2):
            for twist in (-1,1):
                for key in test(f,step,twist):
                    hits.add(key)
                    if cyclotomic_cofactor(key,f,step,twist):
                        good.add(key)
        print(name, "divisible", len(hits), "unit cofactor", len(good), "largest m",max(k[0] for k in good))
        if len(good) != {"L":30,"H":8}[name]:
            raise ArithmeticError(good)
