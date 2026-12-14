"""Small independent checks. Run with python3 check.py, without -O."""

from itertools import permutations, product
from math import factorial
from pathlib import Path


def powers(lengths):
    return {i for i in lengths if i >= 4 and i & (i - 1) == 0}


def pentagons():
    # Build actual arc choices, including the edge to the next pentagon.
    def lengths(turns):
        sums = {0}
        for t in turns:
            sums = {a + b for a in sums for b in (1 + t, 6 - t)}
        return sums

    pattern = (1, 1, 1, 2)
    for r in range(3, 9):
        bad = set()
        for phase in range(4):
            path = [pattern[(phase + j) % 4] for j in range(r - 1)]
            for last in (1, 2):
                turns = path + [last]
                if not powers(lengths(turns)):
                    bad.add(turns.count(2))
        assert bad == {3: {0}, 5: {1}}.get(r, set())
    assert all(16 in lengths(ts) or 8 in lengths(ts)
               for ts in product((1, 2), repeat=4))
    # For r+4 the bound on 3x-r improves by one.
    for r in range(9, 13):
        assert (r-1)//4 >= 2 and 3*((r+2)//4+1) <= r+2


def cycles(adj):
    # Independent undirected simple-cycle enumeration for the 8-vertex example.
    def visit(path):
        for v in adj[path[-1]]:
            if v == path[0] and len(path) >= 3:
                yield len(path)
            elif v > path[0] and v not in path:
                yield from visit(path + [v])
    return {n for i in range(len(adj)) for n in visit([i])}


def obstruction():
    adj = [set() for _ in range(8)]
    for ring in ([0, 1, 2], [3, 4, 5, 6, 7]):
        for a, b in zip(ring, ring[1:] + ring[:1]):
            adj[a].add(b)
            adj[b].add(a)
    for a, b in [(0, 3), (1, 5)]:
        adj[a].add(b)
        adj[b].add(a)
    assert cycles(adj) == {3, 5, 6, 7}


def classify(g):
    # Traverse the actual orbits. Check mixed cycles by following runs
    # along each layer between crossings, instead of vertex-by-vertex DFS.
    m = len(g)
    remaining = set(range(m))
    sizes = []
    inv = [None] * m
    while remaining:
        v = next(iter(remaining))
        size = 0
        while v in remaining:
            remaining.remove(v)
            inv[g[v]] = v
            v = g[v]
            size += 1
        sizes.append(size)
    if min(sizes) < 3:
        return 0
    if powers(sizes + [m]):
        return 1
    layers = ([(i + 1) % m for i in range(m)], [(i - 1) % m for i in range(m)]), (g, inv)

    def visit(i, layer, n, used):
        # The target is vertex 'root' on layer 0. Start after one crossing.
        for step in layers[layer]:
            j = i
            path = used
            for k in range(n + 1, cap + 1):
                j = step[j]
                if layer == 0 and j == root:
                    if k in (4, 8, 16):
                        return True
                    break
                bit = 1 << (j + m * layer)
                if path & bit:
                    break
                path |= bit
                other = 1 << (j + m * (1 - layer))
                if k+2 <= cap and not (path & other):
                    if visit(j, 1-layer, k+1, path | other):
                        return True
        return False

    for result, cap in ((2, 8), (3, 16)):
        for root in range(m):
            if visit(root, 1, 1, (1 << root) | (1 << (root + m))):
                return result
    raise AssertionError(g)


def check_table():
    lines = (Path(__file__).parent / "counts.txt").read_text().splitlines()
    cases = {(m, d) for m in range(25, 32) for d in range(1, 7) if m % d == 0}
    total = valid = checked = 0
    for line in lines[1:]:
        m, d, count, *groups = map(int, line.split())
        cases.remove((m, d))
        assert count == factorial(d) * (m//d)**d == sum(groups)
        assert groups[-2:] == [0, 0]
        total += count
        valid += count - groups[0]
        if d <= 3:
            tally = [0]*4
            # Choose the first d images directly, one in each residue class.
            for image in permutations(range(m), d):
                if len({v % d for v in image}) == d:
                    g = [(image[i % d] + i - i % d) % m for i in range(m)]
                    tally[classify(g)] += 1
            assert tally == groups[:4]
            checked += count
    assert not cases
    print(f"{total:,} parameter choices, {valid:,} valid, {checked:,} independently replayed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    pentagons()
    obstruction()
    check_table()
