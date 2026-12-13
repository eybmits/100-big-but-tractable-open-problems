"""Try to reach three unit fractions by changing two terms at a time."""
from collections import deque
from functools import lru_cache
from itertools import combinations
from math import gcd
from sys import argv


def half_divisors(t):
    """All positive divisors of t squared up to and including t."""
    values = [1]
    n, r = t, 2
    while r * r <= n:
        k = 0
        while n % r == 0:
            n //= r
            k += 1
        if k:
            values = [u * r**i for i in range(2*k+1) for u in values if u * r**i <= t]
        r = 3 if r == 2 else r+2
    if n > 1:
        values = [u * n**i for i in range(3) for u in values if u * n**i <= t]
    return values


@lru_cache(maxsize=4096)
def split(a, b):
    g = gcd(a+b, a*b)
    f, t = (a+b)//g, a*b//g
    return [((t+h)//f, (t+t*t//h)//f) for h in half_divisors(t) if (t+h) % f == 0]


def explore(p, limit=500):
    start = (p,)*4
    queue = deque([start])
    paths = {start: None}
    depth = {start: 0}
    while queue and len(paths) < limit:
        x = queue.popleft()
        for i, j in combinations(range(4), 2):
            a, b = x[i], x[j]
            y = [x[k] for k in range(4) if k not in (i, j)]
            if a*b % (a+b) == 0:
                u, v, w = y + [a*b//(a+b)]
                assert 4*u*v*w == p*(u*v + v*w + w*u)
                path = []
                while x:
                    path.append(x)
                    x = paths[x]
                return len(paths), path[::-1], (u, v, w)
            for d, e in split(a, b):
                assert a*b*(d+e) == d*e*(a+b)
                z = tuple(sorted(y+[d, e]))
                if z not in paths:
                    paths[z] = x
                    depth[z] = depth[x]+1
                    queue.append(z)
    return len(paths), 'limit' if queue else 'exhausted', max(depth.values())


if __name__ == '__main__':
    for p in map(int, argv[1:] or [73, 1321]):
        result = explore(p)
        if p == 1321:
            assert result == (20, 'exhausted', 5)
        print(p, result)
