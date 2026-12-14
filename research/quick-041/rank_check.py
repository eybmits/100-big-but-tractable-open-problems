"""Reproduce the two strategy tests for Erdős–Gyárfás. Use Python 3.10+ without -O."""
from collections import Counter
from itertools import combinations
from math import comb


def graph(n, edges):
    adj = [set() for _ in range(n)]
    for v, w in edges:
        assert v != w and v not in adj[w]
        adj[v].add(w)
        adj[w].add(v)
    assert all(len(ns) == 3 for ns in adj)
    return adj


def cycles(adj):
    # The start is the unique smallest label, then select one direction.
    def walk(path):
        for v in adj[path[-1]]:
            if v == path[0] and len(path) >= 3 and path[1] < path[-1]:
                yield path
            elif v > path[0] and v not in path:
                yield from walk(path + [v])
    for u in range(len(adj)):
        yield from walk([u])


def rank_counts(adj):
    """Enumerate a connected graph's binary cycle space via a spanning tree."""
    edges = [(i, j) for i in range(len(adj)) for j in sorted(adj[i]) if i < j]
    edge_bits = {e: 1 << k for k, e in enumerate(edges)}
    tree = set()
    root_paths = {0: 0}
    queue = [0]
    for v in queue:
        for w in sorted(adj[v]):
            if w not in root_paths:
                edge = tuple(sorted((v, w)))
                tree.add(edge)
                root_paths[w] = root_paths[v] ^ edge_bits[edge]
                queue.append(w)
    assert len(root_paths) == len(adj)
    basis = [root_paths[u] ^ root_paths[v] ^ bit
             for (u, v), bit in edge_bits.items() if (u, v) not in tree]
    table = Counter()
    # Consecutive Gray code vectors differ at the lowest set bit of i.
    mask = 0
    for i in range(1, 1 << len(basis)):
        mask ^= basis[(i & -i).bit_length() - 1]
        parent = list(range(len(adj)))

        def find(a):
            while parent[a] != a:
                a = parent[a]
            return a

        bits = mask
        rank = 0
        while bits:
            bit = bits & -bits
            bits ^= bit
            u, v = edges[bit.bit_length() - 1]
            a, b = find(u), find(v)
            if a == b:
                rank += 1
            else:
                parent[a] = b
        table[mask.bit_count(), rank] += 1
    assert sum(table.values()) == 2 ** (len(edges) - len(adj) + 1) - 1
    return table


def compare(adj, direct):
    tbl = rank_counts(adj)
    assert {m: count for (m, r), count in tbl.items() if r == 1} == direct
    for m in (4, 8, 16, 32):
        row = sorted((r, k) for (length, r), k in tbl.items() if length == m)
        print(f"n={len(adj)}, length={m}, total={sum(k for r,k in row)}, "
              f"simple={tbl[m, 1]}, counts by rank={dict(row)}")


def test_scale():
    # Three branches between 0 and 1. Each contains two diamonds in parallel.
    edges = []
    for i in (2, 12, 22):
        edges.extend([(0, i), (1, i+9)])
        for a in (i+1, i+5):
            edges.extend([(i, a), (i+9, a+3)])
            edges.extend(e for e in combinations(range(a, a+4), 2) if e != (a, a+3))
    adj = graph(32, edges)
    for skip in range(32):
        seen = {(skip+1) % 32}
        todo = list(seen)
        while todo:
            for v in adj[todo.pop()] - seen - {skip}:
                seen.add(v)
                todo.append(v)
        assert len(seen) == 31
    all_cycles = list(cycles(adj))
    counts = Counter(map(len, all_cycles))
    assert max(counts) == 14 and counts[4] == 6 and counts[8] == 12
    witness = next((a, b) for a in all_cycles for b in all_cycles
                   if len(a) + len(b) == 16 and set(a).isdisjoint(b))
    print("32 vertices, 2-connected cubic. Counts by cycle length", sorted(counts.items()))
    print("Disjoint cycles totaling 16 edges", witness)
    compare(adj, counts)


def test_lifts():
    # Petersen graph as the disjointness graph on pairs from a five-element set.
    vertices = list(combinations(range(5), 2))
    base = graph(10, [(i, j) for i, j in combinations(range(10), 2)
                      if set(vertices[i]).isdisjoint(vertices[j])])
    ports = [(i, j) for i in range(10) for j in sorted(base[i])]
    adj = graph(30, [(a, b) for a, b in combinations(range(30), 2)
                     if ports[a][0] == ports[b][0] or ports[a] == ports[b][::-1]])
    exact = Counter(map(len, cycles(adj)))
    predicted = Counter({3: 10})
    for c in cycles(base):
        r = len(c)
        for k in range(r+1):
            predicted[2*r+k] += comb(r, k)
    assert predicted == exact
    assert exact[4] == exact[8] == 0 and exact[16] == 165
    print("Triangle-expanded Petersen. Base counts", sorted(Counter(map(len, cycles(base))).items()))
    print("All lifted counts agree with direct enumeration", sorted(exact.items()))
    compare(adj, exact)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions by running without -O")
    test_scale()
    test_lifts()
