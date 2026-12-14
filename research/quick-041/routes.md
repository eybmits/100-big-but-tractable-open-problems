[Problem 041](../../problems/041.md) · [Literature review](literature.md) · [Original attempt](README.md)

# A reason to try the next higher power

**15 December 2026.** The 370-vertex example below contains 488 simple cycles of length 34 and no 32-cycle. Keeping the same sequence of pieces, each of the 488 routes can reach length 64. This is a calculation and a restricted argument about a published construction. We claim neither priority nor a general solution.

## Count the cycles on the published graph

The input is the [Prixkuri graph](https://github.com/Prixkuri/Erdos-64/blob/55cfce1e997c45b630725a16569e40396530f357/computations/erdos64_370_edges.txt). Its [construction](https://github.com/Prixkuri/Erdos-64/blob/55cfce1e997c45b630725a16569e40396530f357/docs/chapters/constructions.en.md) uses ten 7-vertex and twenty 15-vertex pieces on a 30-vertex Tutte–Coxeter base. Each piece has exactly three edges to other pieces. A simple cycle crossing its boundary must use exactly two of these three edges. Thus a cycle visiting several pieces projects to one simple cycle in the base.

For each pair of attachment vertices in a piece, count the simple paths of each length, adding one edge for the exit. For each undirected base cycle multiply the corresponding generating polynomials. The coefficient of $t^j$ counts all simple cycles of length $j$ projecting onto that base cycle. Count each base cycle once up to rotation and reversal. Distinct paths with the same length are counted separately.

| Length | Simple cycles | Distinct base cycles | Simple cycles whose base route also admits 64 |
| ---: | ---: | ---: | ---: |
| 4, 8, 16, 32 | 0 each | 0 each | 0 each |
| 34 | 488 | 72 | 488 |
| 36 | 16,613 | 90 | 16,613 |
| 64 | 1,634,643,485,999 | 1,547 | 1,634,643,485,999 |
| 66 | 3,830,514,044,943 | 1,841 | 3,830,514,042,753 |

A route fixes the sequence of base vertices and edges. The internal paths may change completely. Several original cycles may lead to the same 64-cycle. At length 66, the 2,190 exceptions use routes whose minimum lengths are 65 or 66.

## Why going up works here

Consider **any** simple cubic base whose vertices are replaced with the two pieces $H_7,H_{15}$ in [Garcia, Section 3](https://arxiv.org/pdf/2609.04686). Each has three ports $u,v,w$. Including one exit edge, the attainable lengths are intervals.

| Piece | Pair involving $u$ | Pair $v,w$ |
| --- | --- | --- |
| $H_7$ | 3 through 7 | 4 through 7 |
| $H_{15}$ | 4 through 15 | 6 through 15 |

**Observation.** If the expanded graph has no 32-cycle, any cycle of length 33 through 63 can be changed to one of length 64 on its own base route, with just one possible type of exception. That route must have nine pieces, all of type $H_7$. In particular the exception cannot occur on a bipartite base.

**Proof.** The given cycle cannot lie inside one piece. Let $r$ be the number of pieces visited and $t$ the number of large ones. The attainable lengths form an integer interval $[A,B]$ since choices in distinct pieces are independent. The table gives

$$
A\le 4r+2t,\qquad B=7r+8t.
$$

Since the interval includes a length strictly between 32 and 64 and misses 32, we have $A\ge33$. Thus $2r+t\ge17$. If $r\le8$, then $B\ge136-9r\ge64$. If $r\ge10$, then $B\ge70$. At $r=9$ we have $B=63+8t$, leaving only $t=0$ as an exception. The published graph has a bipartite base, so the conclusion applies.

## A sufficient rule for a family of replacements

This second observation applies to arbitrary sizes of the base. Suppose pieces replace vertices of a nonempty finite simple cubic base, one port per incident edge. An unreplaced vertex is allowed to serve all three incident edges. Each turn, meaning an incoming and a different outgoing edge at a vertex, should realize all integer lengths in some interval $[a,b]$ including the exit edge. Put $D=2a-b$ for that turn.

Suppose we can assign a real number $h(e)$ to each **directed** base edge. For each incoming edge $e$ require at least one non-reversing exit $f$ for which

$$
D(e,f)\le h(e)-h(f).
$$

For every non-reversing turn, also require $D(e,f)\le h(e)-h(f)+2$. Then a power-of-two simple cycle exists.

**Proof.** Start with any edge. Always take an exit satisfying the first inequality and stop the first time a vertex repeats. The portion between its occurrences is a simple cycle. Only the turn joining the last edge of this cycle to its first may need the second inequality. Along the cycle the differences of $h$ telescope. Thus $2\sum a-\sum b\le 2$. With $A=\sum a\ge3$, the interval of attainable lengths contains $[A,2A-2]$, which contains a power of two. The selected paths inside distinct pieces cannot interfere.

**Example.** Allow $H_7$, $H_{15}$, triangles and unreplaced vertices, provided the base vertices of the last two types together are an independent set. Set $h(e)=1$ if the head of $e$ is a triangle or unreplaced vertex and zero otherwise. At either of those types $D=1$ and the next head has value zero. At an $H_7$ there is always a turn through $u$ with $D=-1$, and the other turn has $D\le1$. At an $H_{15}$ every turn has $D\le-3$. These values meet both requirements.

**Limitation.** With only unreplaced vertices every turn has $D=1$. Summing the first inequalities around a closed sequence of preferred turns would give a positive number at most zero. This condition cannot by itself handle arbitrary graphs. The question is whether more general decompositions, including pieces with several simultaneous passages, can supply an alternative to this local rule.

## A second test separates cycle rank from total size

The [rank polynomial in the literature note](literature.md#two-other-mathematical-directions) records the total edge count and binary cycle rank of every even edge set.

| Cubic graph | Even edge sets of size 16 | Of rank one, hence simple 16-cycles |
| --- | ---: | ---: |
| Three branches on 32 vertices | 2,439 | 0 |
| Petersen graph with each vertex replaced by a triangle, 30 vertices | 1,125 | 165 |

In the first graph, join two vertices by three branches. Each branch has two terminals connected through two parallel copies of a diamond, a complete graph on four vertices with one edge removed. Connect each end of the missing edge to its corresponding terminal. Each terminal has one remaining edge to the appropriate end of the branch. This graph is 2-connected. Its longest cycle has length 14, and it has cycles of lengths 4 and 8.

In the second graph, a base cycle of length $r$ lifts to cycles of lengths $2r+j$ with multiplicities given by the binomial coefficients. The ten 6-cycles each contribute 15 cycles of length 16, and the fifteen 8-cycles each contribute one. This also explains the total of 165.

## Reproduce the checks

Use Python 3.10 or later, with assertions enabled, from this directory. The downloaded file contains only pairs of integer labels.

```sh
curl -fsSL https://raw.githubusercontent.com/Prixkuri/Erdos-64/55cfce1e997c45b630725a16569e40396530f357/computations/erdos64_370_edges.txt -o /tmp/eg041-370.txt
python3 count370.py /tmp/eg041-370.txt
python3 crosscheck370.py
python3 rank_check.py
```

- [First count](count370.py) reads the pinned edge list, checks its digest, enumerates simple paths in each piece and enumerates base cycles with a length bound. Every turn costs at least three. Internal cycles are counted separately.
- [Second count](crosscheck370.py) uses the [construction parameters](https://github.com/Prixkuri/Erdos-64/blob/55cfce1e997c45b630725a16569e40396530f357/computations/verify_erdos64_370.py). It counts paths by subsets of visited vertices, traverses the 65,535 nonzero vectors of the base cycle space and retains connected supports. It reproduces the four positive rows. The methods share the published construction and the mathematical projection argument.
- [Rank check](rank_check.py) enumerates all even edge sets on both small examples via a spanning-tree basis. It cross-checks the rank-one coefficients by direct simple-cycle enumeration at every length.
