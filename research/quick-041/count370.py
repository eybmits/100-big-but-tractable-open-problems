"""Count simple cycles up to length 66 in a published cubic graph.

Input: Prixkuri/Erdos-64, computations/erdos64_370_edges.txt at 55cfce1.
Block sizes follow the construction in computations/verify_erdos64_370.py.
The counting code uses only the edge list and these sizes. Python 3.10+.
"""
import hashlib
import sys
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path

CAP = 66
SIZES = [7 if c == 's' else 15 for c in 'sLsLLsLLssLLLLsLLLsLLsLLsLLLLs']
DIGEST = 'f80e602b22be70b1ada19fe4ee227644ab6f36616086a3b5c07dc58a06cf9640'


def read_graph(file):
    raw = Path(file).read_bytes()
    if hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError('Check the input file against the pinned GitHub version')
    block = [i for i, size in enumerate(SIZES) for _ in range(size)]
    adj = [set() for _ in block]
    ports = [{} for _ in SIZES]
    assert len(block) == 370 and len(raw.splitlines()) == 555
    for line in raw.splitlines():
        a, b = map(int, line.split())
        assert 0 <= a < b < len(block)
        u, v = block[a], block[b]
        if u == v:
            assert b not in adj[a]
            adj[a].add(b)
            adj[b].add(a)
        else:
            assert v not in ports[u]
            ports[u][v] = a
            ports[v][u] = b
    for u, neighbors in enumerate(ports):
        assert len(neighbors) == len(set(neighbors.values())) == 3
    for i, u in enumerate(block):
        assert len(adj[i]) + (i in ports[u].values()) == 3
    return adj, ports


def internal_cycles(adj):
    # The smallest label fixes the starting point. Order its two neighbors.
    def visit(path):
        for v in adj[path[-1]]:
            if v == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield len(path)
            if v > path[0] and v not in path:
                yield from visit(path + [v])
    return Counter(n for start in range(len(adj)) for n in visit([start]))


def turns(adj, ports):
    def extend(path, target):
        if path[-1] == target:
            yield len(path)  # Internal path length plus one crossing edge.
            return
        for v in adj[path[-1]]:
            if v not in path:
                yield from extend(path + [v], target)
    data = {}
    for u, neighbors in enumerate(ports):
        for a, b in combinations(neighbors, 2):
            poly = tuple(sorted(Counter(extend([neighbors[a]], neighbors[b])).items()))
            assert poly and poly[0][0] >= 3
            data[a, u, b] = data[b, u, a] = poly
    return data


def base_cycles(ports, table):
    # Cost accounts for all internal turns except the two ends of the path.
    def visit(path, cost):
        first, last = path[0], path[-1]
        if cost + 6 > CAP:
            return
        for w in ports[last]:
            if w == first and len(path) >= 3 and path[1] < last:
                yield path
            if w > first and w not in path:
                extra = table[path[-2], last, w][0][0] if len(path) > 1 else 0
                yield from visit(path + [w], cost + extra)
    for v in range(len(ports)):
        yield from visit([v], 0)


@cache
def product(factors):
    if not factors:
        return ((0, 1),)
    out = Counter()
    for a, count in product(factors[:-1]):
        for b, mult in factors[-1]:
            if a + b <= CAP:
                out[a+b] += count * mult
    return tuple(sorted(out.items()))


def main(file):
    adj, ports = read_graph(file)
    counts = internal_cycles(adj)
    table = turns(adj, ports)
    choices = Counter()
    shortest = Counter()
    to64 = Counter()
    from66 = Counter()
    for path in base_cycles(ports, table):
        factors = tuple(sorted(table[a,b,c] for a,b,c in zip(path[-1:]+path[:-1], path, path[1:]+path[:1])))
        terms = product(factors)
        if terms:
            shortest[terms[0][0]] += 1
        if any(length == 64 for length, _ in terms):
            for length, number in terms:
                to64[length] += number
        if terms:
            from66[terms[0][0]] += dict(terms).get(66, 0)
        for length, number in terms:
            counts[length] += number
            choices[length] += 1
    print('Minimum length of a crossing cycle:', min(shortest))
    for k in (4, 8, 16, 32, 33, 34, 36, 64, 66):
        print(f'{k:2}: {counts[k]:,} simple cycles, {choices[k]:,} contributing base cycles')
    print('Cycles on base routes also admitting 64:', {k: to64[k] for k in (34, 36, 66)})
    print('66-cycles on routes with minimum 65 or 66:', from66[65], from66[66])
    assert to64[34] == counts[34] and to64[36] == counts[36]
    assert all(counts[k] == 0 for k in (4, 8, 16, 32)) and counts[64] > 0


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions by running without -O')
    main(sys.argv[1])
