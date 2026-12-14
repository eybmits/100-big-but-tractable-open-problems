[Problem 041](../../problems/041.md) · [One-page PDF](report.pdf) · [All 100 problems](../../README.md)

# Erdős–Gyárfás · Can a sum of cycle lengths be replaced by one cycle?

**Open · 14 December 2026.** This is an extra attempt outside the numbered daily sessions. We seek a simple cycle of length 4, 8, 16, 32, … in every nonempty finite simple graph of minimum degree at least three. Neither the general proof nor a counterexample was obtained. No novelty or Lean verification is claimed.

**Follow-up · 15 December 2026.** Earlier sources cover both results below, including the same turn pattern in the cubic proof. See the [literature and attribution review](literature.md) and [two independent counts on the 370-vertex construction](routes.md).

The two arguments below have different limitations. The first gives the right length for a *collection* of cycles. The second gives a *single* cycle under an extra hypothesis. A [construction search](#construction-search) provides a separate check.

## 1. A parity argument that works for every input

**Claim.** Every graph in the question contains a nonempty collection of edge-disjoint simple cycles whose lengths sum to a power of two. In a cubic graph these cycles are vertex-disjoint.

Work in one connected component. Replace each vertex of degree $r$ by a path of $r-2$ vertices, distributing its original incident edges so all new degrees are three. For $r=3$ use one vertex. For a longer path put two edges at each end and one at each interior vertex. Give original edges weight one and path edges weight zero. This produces a connected cubic graph on an even number $N$ of vertices. The zero-weight edges form a forest.

Let $q$ be the largest power of two at most $N/2$. We first find a subgraph $H$ with fewer than $3q$ vertices and binary cycle space dimension $d$ at least $q$.

- If $N<3q$, take the whole cubic graph. Its cycle rank is $N/2+1$.
- Otherwise delete a connected set of $k=N-3q+1$ vertices, obtainable by growing a tree. At least $k-1$ edges are internal to that set, so at most $2k+1$ edges disappear. Accounting for the removed vertices, the cycle rank falls by at most $k+1$. Thus $d$ is at least $N/2-k=3q-1-N/2$, which is at least $q$ because $N$ is even and $N<4q$.

Parametrize the even edge sets of $H$ by $d$ binary coordinates. Each edge bit is a linear form in these coordinates. For the weight-one edge bits only, let $e_j$ denote the elementary symmetric polynomial of degree $j$. For an even edge set of weight $w$, its value is the parity of the number of ways of choosing $j$ of those $w$ edges. In characteristic two, the coefficient of $t^{2^i}$ in $(1+t)^w$ is bit $i$ of $w$, by factoring the polynomial according to the binary expansion of $w$.

Consequently the polynomial

$$
P=\prod_{0\le i<\log_2 q}(1+e_{2^i})
$$

indicates that $q$ divides $w$. Its degree is at most $q-1<d$. The sum of its values over the binary cube is zero modulo two, since each monomial misses a coordinate and is counted in pairs. The empty set contributes one, so another even edge set qualifies.

A nonempty such set has positive weight because the zero-weight edges form a forest. Its components with edges are cycles, since $H$ is subcubic. The weight is therefore at most the number of vertices of $H$, strictly less than $3q$. The only possibilities are $q$ and $2q$. Contracting the paths preserves even degree at every original vertex. Decompose the resulting nonempty edge set into simple cycles. Their total length is the claimed power of two.

### The gap can occur even inside a 2-connected graph

Take a triangle and a pentagon and join them by two edges with distinct endpoints on each side. Put the two endpoints on the pentagon at distance two. The two rings total eight edges. A cycle using both joining edges has length $2+a+b$ with $a$ in $\{1,2\}$ and $b$ in $\{2,3\}$. The entire spectrum is $\{3,5,6,7\}$. This example has degree-two vertices, so it only blocks the inference from an even edge set to a single cycle. Any full argument still needs to use the extra edges guaranteed by the minimum degree.

## 2. A short proof for cubic graphs with a pentagon factor

**Claim.** If the vertices of a cubic graph can be partitioned into disjoint 5-cycles, the graph contains a single cycle of power-of-two length.

Contract the chosen pentagons. Each pentagon vertex has one other edge. A loop in the contraction represents a chord, giving a 4-cycle in the original graph. For a pair of parallel edges, the distances between their endpoints on the two pentagons are 1 or 2. Distances $(1,1)$ give a 4-cycle. For $(1,2)$ choose arcs of lengths 4 and 2, and for $(2,2)$ choose 3 and 3. Both give an 8-cycle. We may assume the contracted graph is simple.

At each vertex on a cycle of length $r$ in the contraction, measure the shorter distance between the incoming and outgoing ports. Call this a turn. A turn of distance 1 contributes 2 or 5 edges including the outgoing edge. A turn of distance 2 contributes 3 or 4. With $x$ turns of distance 2 the attainable lengths are exactly

$$
2r+x+3j+i,\qquad 0\le j\le r-x,\quad 0\le i\le x.
$$

These choices are independent because each pentagon is used just once. When $x$ is at least two the intervals for successive $j$ meet or are consecutive, giving every integer from $A=2r+x$ to $B=5r-x$.

Grow a simple path in the contraction, taking turns **1, 1, 1, 2** periodically. Start with any edge. Whenever possible choose an exit to an unvisited vertex. When stuck, both exits at the required distance lead back to the path. Since the contraction is simple, the two resulting cycles have different lengths. In each, all but the closing turn form a consecutive segment of the pattern.

For $r$ at least 9 we have at least two turns of distance 2, and $x$ is at most $\lceil(r-1)/4\rceil+1$. This gives $3x\le r+2$ by checking $r=9,10,11,12$ and increasing $r$ by four. Thus $B\ge 2A-2$. The first power of two at least $A$ is at most $2A-2$, since the preceding power is at most $A-1$.

For shorter returns the same length formula gives the following table. Only values of $x$ that can occur in the pattern with one free closing turn are listed.

| $r$ | Possible $x$ | Values missing a power |
| --- | --- | --- |
| 3 | 0, 1, 2 | 0 |
| 4 | 0, 1, 2 | none |
| 5 | 1, 2 | 1 |
| 6 | 1, 2, 3 | none |
| 7 | 1, 2, 3 | none |
| 8 | 1, 2, 3 | none |

If both returns fail, their lengths must be 3 and 5. Their two closing edges and the two path edges between the respective return vertices form a 4-cycle. Every 4-cycle lifts successfully, even without the pattern. For $x=0$ take length 8, for $x=1$ take $9+6+1=16$, and for $x$ from 2 through 4 the interval includes 16. This proves the claim.

### What happens at higher degrees?

[The extension](pentagons.md) removes the cubic hypothesis. When two different edges may reach the same vertex, use two turns of distance 1, then attempt a turn of distance 2. If both exits return to old pentagons, try a turn of distance 1 before retrying distance 2. The proof bounds the length of any problematic return by seven pentagons. A [finite check](verify_c5.py) handles all remaining pairs of returns.

The proof still needs a spanning family of disjoint pentagons. Minimum degree alone supplies no such family. For instance, bipartite graphs have no pentagons.

## Construction search

We also looked for counterexamples in cubic graphs on $2m$ vertices, $25\le m\le31$. One layer is the standard $m$-cycle. In the other layer join $i$ to $g(i)$ for a permutation $g$ of the residues modulo $m$ with no cycles of size one or two. Match corresponding vertices of the layers. For each divisor $d$ of $m$ from 1 through 6, require $g(i+d)=g(i)+d$ modulo $m$.

A permutation of the $d$ residue classes and a shift in each class specify $g$, giving $d!(m/d)^d$ choices. A class orbit of size $l$ and total shift $s$ gives cycles of size $l(m/d)/\gcd(m/d,s)$. After checking cycles in each layer, it suffices to start mixed cycles with a matching edge at a representative of each residue class, by translation. The search tracks visited vertices, so only simple cycles count.

| Stage | Parameter choices |
| --- | ---: |
| Generated | 12,627,494 |
| Excluded for a fixed point or transposition | 3,344,568 |
| Power of two within one layer | 523,354 |
| Mixed cycle of length 4 or 8 | 8,361,058 |
| Mixed cycle of length 16 after earlier tests | 398,514 |
| Remaining | 0 |

Of the 9,282,926 valid choices, all failed as counterexamples. These counts include repetitions of the same graph. This family covers only a small fraction of cubic graphs.

### Reproduce

From this directory, with C++17 and Python 3, run

```sh
c++ -O3 -std=c++17 periodic.cpp -o /tmp/eg041-periodic
/tmp/eg041-periodic | diff -u counts.txt -
python3 check.py
python3 verify_c5.py
```

[The enumerator](periodic.cpp) gives the [full counts](counts.txt). The [separate check](check.py) reconstructs the short-turn table, enumerates cycles in the eight-vertex obstruction, verifies the parameter totals and replays all 11,750 choices with $d\le3$ by following runs along each layer. It does not independently replay the larger periods.

## Context and other routes

- The [problem statement](https://mathworld.wolfram.com/Erdos-GyarfasConjecture.html) concerns finite simple graphs. In a counterexample of minimum order, every edge belongs to a cycle whose length is one more than a power of two, as proved by [Ducoffe and Dumitru, Lemma 2.1](https://arxiv.org/pdf/2609.28594). The same identification works for any two vertices with no common neighbor. Identifying them preserves minimum degree, and a power-of-two cycle in the smaller graph must lift to a path between the two originals. With a common neighbor there is already a two-edge path. These paths need not combine into a simple cycle.
- [Garcia, Section 3](https://arxiv.org/pdf/2609.04686) gives the general rule for adding path lengths through replacements. [Gebendorfer](https://doi.org/10.5281/zenodo.21444606) uses prescribed turns and first returns for a different family built from 12-cycles. These related methods are why the arguments here carry no priority claim.
