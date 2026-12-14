"""Independent replay using the construction data instead of the edge file.

Source for the block assignments and port conventions:
Prixkuri/Erdos-64, computations/verify_erdos64_370.py, revision 55cfce1.
The local graph definitions are from Garcia, arXiv:2609.04686, section 3.
Use Python 3.10+ without -O.
"""

from collections import Counter
from functools import cache
from itertools import combinations

ASSIGN = (1, 5, 0, 5, 3, 1, 4, 5, 2, 2, 4, 4, 4, 3, 0,
          5, 5, 4, 1, 3, 3, 2, 5, 3, 2, 5, 5, 3, 4, 1)


def profiles():
    # Count internal paths by endpoint and subset of visited vertices.
    small = [(0, 5), (0, 6), (1, 3), (1, 5), (2, 4), (2, 6),
             (3, 4), (3, 5), (4, 6)]
    large = small + [(a+7, b+7) for a,b in small] + [(1, 8), (2, 14), (9, 14)]
    out = {}
    for kind, (n, edges, ports) in enumerate(((7, small, (0, 1, 2)), (15, large, (14, 7, 0)))):
        adj = [[] for _ in range(n)]
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        for i,j in combinations(range(3), 2):
            start, end = ports[i], ports[j]
            states = Counter({(1 << start, start): 1})
            tally = Counter()
            while states:
                new = Counter()
                for (used, u), mult in states.items():
                    if u == end:
                        tally[used.bit_count()] += mult
                    else:
                        for v in adj[u]:
                            if used & (1 << v) == 0:
                                new[used | (1 << v), v] += mult
                states = new
            lo, hi = min(tally), max(tally)
            assert set(tally) == set(range(lo, hi+1))
            out[kind, i, j] = tally
    return out


def base_supports():
    # 30-cycle plus 15 chords. Choose every subset of chords and the
    # closing rim edge. Even parity then determines the remaining rim.
    chords = [((a+s) % 30, (b+s) % 30)
              for s in range(0, 30, 6) for a,b in [(29, 12), (28, 7), (26, 3)]]
    chord = {u: v for x,y in chords for u,v in [(x,y), (y,x)]}
    ports = []
    for u, code in enumerate(ASSIGN):
        neighbors = sorted([(u-1) % 30, (u+1) % 30, chord[u]])
        first = neighbors.pop(code % 3)
        ports.append({first: 0, neighbors[0]: 1, neighbors[1]: 2})
    for mask in range(1, 1 << 16):
        selected = [[] for _ in range(30)]
        for j, (u, v) in enumerate(chords + [(29, 0)]):
            if mask & (1 << j):
                selected[u].append(v)
                selected[v].append(u)
        for u in range(29):
            if len(selected[u]) == 1:
                selected[u].append(u+1)
                selected[u+1].append(u)
        vertices = [u for u in range(30) if selected[u]]
        assert all(len(selected[u]) == 2 for u in vertices)
        start = vertices[0]
        seen = {start}
        prev, here = start, selected[start][0]
        while here != start:
            seen.add(here)
            a, b = selected[here]
            prev, here = here, b if prev == a else a
        if len(seen) == len(vertices):
            yield tuple(sorted((ASSIGN[u]//3, *sorted(ports[u][v] for v in selected[u]))
                               for u in vertices))


def main():
    prof = profiles()

    @cache
    def coefficient(turns, target):
        if not turns:
            return int(target == 0)
        if target < 3*len(turns):
            return 0
        return sum(mult * coefficient(turns[1:], target - cost)
                   for cost, mult in prof[turns[0]].items() if cost <= target)

    counts, reroutable, bases = Counter(), Counter(), Counter()
    for turns, copies in Counter(base_supports()).items():
        lo = sum(min(prof[t]) for t in turns)
        hi = sum(max(prof[t]) for t in turns)
        assert lo > 32
        for length in (34, 36, 64, 66):
            value = coefficient(turns, length)
            if value:
                counts[length] += copies * value
                bases[length] += copies
                if lo <= 64 <= hi:
                    reroutable[length] += copies * value
    print('Counts', sorted(counts.items()))
    print('Base cycles', sorted(bases.items()))
    print('Admit length 64 on same route', sorted(reroutable.items()))
    assert counts == {34: 488, 36: 16613, 64: 1634643485999, 66: 3830514044943}
    assert bases == {34: 72, 36: 90, 64: 1547, 66: 1841}
    assert reroutable == {**counts, 66: counts[66]-2190}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions by running without -O')
    main()
