[Back to the attempt](README.md) · [Local verification](verify_c5.py)

# Allowing higher degrees in the pentagon proof

The [prior work review](literature.md#what-we-rediscovered) links an earlier proof covering this statement.

**Proposition.** Every nonempty finite simple graph of minimum degree at least three with a spanning family of disjoint 5-cycles has a simple cycle whose length is a power of two.

The [cubic proof](README.md#2-a-short-proof-for-cubic-graphs-with-a-pentagon-factor) uses the fact that each vertex of a pentagon has only one edge leaving it. With higher degrees, two edges can hit the same vertex. Here a modified choice of turns and a finite local check handle these collisions.

## General proof allowing higher degrees

Suppose there is no cycle whose length is a power of two. We call such lengths dyadic. There are no chords of a prescribed pentagon, so each vertex has an edge to another pentagon. Grow a chain of distinct pentagons joined successively by a single selected edge. Start with any edge between two pentagons. At the current pentagon an attempted move d in {1,2} tests the two vertices at distance d from the incoming vertex. If either has an external edge to an unvisited pentagon, use such an edge. Otherwise each has a return edge to an earlier pentagon. Choose one from each in this case and call the attempt blocked.

Use the following rule.

* Make two successful 1-moves, then try a 2-move.
* If the 2-move succeeds, start over. If blocked, make one 1-move, then retry the 2-move. After a successful retry start over.

We show that no required 1-move and no retry can be blocked. Consequently this rule extends the chain indefinitely, contradicting finiteness.

### A bound on single returns

A return spanning r pentagons uses r−1 prescribed turns, including the current attempt, plus a closing turn d in {0,1,2} on the oldest pentagon. Distance 0 means both edges meet the very same vertex. Only the zero-length arc may be used there. Let t count the 2-moves among the prescribed turns. The word of these moves read backwards contains none of 22, 212, 1111 by construction. Thus

    floor((r−1)/4) ≤ t ≤ ceil((r−1)/3).

For r ≥ 9 we have t ≥ 2. When d is positive set x = t + [d=2]. The same interval [A,B] = [2r+x,5r−x] as in the cubic proof is available. If d = 0 the interval instead is [A,B] = [2r−1+t,5r−4−t]. All lengths in each interval are attained because the unit increments from the 2-moves fill the gaps between consecutive increments of 3.

Let D = 2A−B. For positive d we have D = 3x−r ≤ 4. For d = 0 we have D = 3t−r+2 ≤ 3. If the interval misses every power of two, the preceding power p satisfies 2p > B and p ≤ A−1. It follows that D is 3 or 4 and p = A−1. For positive d this gives 3p = 7r+D−3, congruent to 0 or 1 modulo 7. For d = 0 it gives 3p = 7r+D−8, congruent to 2 modulo 7 since D = 3. Both are impossible since 3 times a power of two is 3, 6 or 5 modulo 7.

For 2 ≤ r ≤ 8 direct arc choices leave only the following triples (r,t,d) if no dyadic cycle occurs.

    (2,0,0)   (3,0,1)   (3,1,0)   (5,1,1)   (7,1,0)

This small check is included in [verify_c5.py](verify_c5.py). For each permissible word the lengths start at r and one adds either a or 5−a for each positive turn a, and 0 for each zero turn.

### Two simultaneous returns

Number the pentagons of the chain backwards from the current one as 0,1,2,… . Label their vertices 5i through 5i+4 in cyclic order. On pentagon 0 the incoming vertex is 0. On each older pentagon i the outgoing vertex towards pentagon i−1 is 5i, and the incoming vertex if needed is 5i+`w[i]`. The word w lists the attempted move and then previous successful moves in reverse chronological order using zero-based indices. Reflection of individual pentagons allows these conventions.

Write r ≤ s for the two return lengths. By reflecting pentagon 0, the current vertices `w[0]` and 5−`w[0]` have selected return edges to 5(r−1)+p and 5(s−1)+q respectively, where p,q lie in {0,…,4}. Use only the first s−1 letters of w. The five triples above bound s by 7. The following table lists all possibilities remaining after testing the graph formed by the s pentagons, the s−1 chain edges and the two selected return edges for dyadic cycles.

| w | r | p | s | q |
|---|---:|---:|---:|---:|
| 21 | 3 | 0 | 3 | 0 |
| 1112 | 3 | 1 | 5 | 1 or 4 |
| 2111 | 5 | 1 | 5 | 1 |
| 2111 | 5 | 4 | 5 | 4 |
| 111211 | 5 | 4 | 7 | 0 |
| 112111 | 5 | 4 | 7 | 0 |

To reproduce this table, run `python3 -B verify_c5.py` from this directory. The finite routine enumerates the words satisfying the three exclusions and all port choices, rejecting any single return already giving a dyadic cycle. The remaining graphs have at most 35 vertices. A depth-first search checks lengths 4,8,16,32 by extending paths through unused vertices and testing the closing edge. The least-numbered vertex of a sought cycle may always be the starting vertex. Extra edges in G do not affect a positive witness.

In particular, on the first attempt at a 2-move after exactly two 1-moves only row 1 is possible if it fails. Indeed 2111 requires three preceding 1-moves. Thus both tested vertices are adjacent to the outgoing vertex two pentagons back. Each occurrence of 111 in a backwards word marks just such a failure at its leftmost 1, since the third 1-move is used only after a failed first 2-move. If that index is i, writing b = `w[i]` for i > 0 and b = 0 for i = 0, we know that vertices

    5i + ((b+2) mod 5)   and   5i + ((b+3) mod 5)

are both adjacent to 5(i+2). These extra edges give the following explicit cycles, with the final edge back to the first vertex understood.

| Case | Cycle |
|---|---|
| 1112, either q | 1 2 10 11 |
| 2111, p=q=1 | 0 1 2 3 21 20 16 17 18 19 15 9 8 7 6 5 |
| 2111, p=q=4 | 0 1 2 24 23 22 21 20 16 17 18 19 15 8 9 5 |
| 111211 | 0 1 24 20 17 18 19 15 11 12 13 14 10 2 3 4 |
| 112111 | 0 1 24 20 16 17 18 25 19 15 12 13 14 10 6 5 |
| 21 on a retry, extending the word to 2111 | 0 1 2 10 11 15 9 5 |

Thus any blocked 1-move or retry forces the desired cycle. This proves the proposition.
