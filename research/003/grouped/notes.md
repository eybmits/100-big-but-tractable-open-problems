[Technical notebook](../notes.md) · [Session report](../README.md)

# Searching for strict covers by groups of related speeds

Write $q$ for the denominator. The target is a strict cover of the unit circle by $q-1$ distinct positive speeds, with each speed $v$ covering $\|vt\|<1/q$. A strict cover by at most $q-2$ speeds would also refute the weaker normalization.

## Why the shifted replacement rule cannot transfer directly

[Poliakova's Theorem 7](https://arxiv.org/pdf/2609.23952#page=4) saves a runner by removing, rephasing or adding a fixed list of speeds in a dilated initial segment. The rephasings include constant terms $1/2$ and $1/4$. The following obstacle applies to any fixed unshifted replacement. Take the baseline speeds $g,2g,\ldots,Ng$, let $r$ be a fixed index to remove, and set $\delta=1/(N+1)$. Choose $s$ with $1/2<s<1$ and inspect $t=(1+s\delta)/(gr)$. For every fixed positive integer speed $w\ne gr$ one has $\|wt\|>\delta$ for large $N$. If $gr\nmid w$, the limit is positive. For $w=kgr$, $k\ge 2$, the distance is $ks\delta$ for large $N$. Even the unchanged speeds $gj$ with $1\le j\le N$, $j\ne r$, cannot cover this test for large $N$. Indeed a hit requires $|j+s\delta j-rm|\le r\delta$ for some integer $m$, and $s\delta j<s$. Once $r\delta<1-s$, this requires $r\mid j$, in which case $s j>r$ prevents a hit.

Thus a direct finite substitution with no rephasings fails even at the non-strict covering threshold. Searching substitutions that change with $q$ and act on whole groups of speeds avoids this particular obstruction.

## Exact search

In `tower.cpp`, group the integers $v\le M$ by writing $v=db$ with $d$ the part supported on primes dividing $P$ and $(b,P)=1$. Speeds with the same $d$ and $b\bmod m$ form a list in increasing order for parameter `order=0`. Choose an initial segment of each list, with the sum of the segment lengths at most $q-1$. With $P=6,m=1$ the allowed cutoffs are independent at every $2^a3^b$.

A time gives one constraint. In each list $j$ record the first rank $r$ strictly covering that time, if any. At least one of the conditions $x_j\ge r$ must hold for the chosen lengths $x_j$. The branch search recursively enforces a first such condition and forbids earlier choices. To bound remaining costs, give each list its own array of unit costs for new positions. For a constraint using some remaining alternatives, let $c$ be the minimum over those alternatives of the number of uncharged positions up to the required rank. Charge $c$ fresh positions in each corresponding list and increase the lower bound by $c$. Any extension must use at least $c$ new charged positions by satisfying one alternative, and these charges never reuse positions. A nonpositive $c$ needs no charge. The program stores the charged prefix length in each list.

When the current segment lengths meet all stored constraints, inspect the actual cover, jumping from each covered time to the right endpoint of an open arc containing it. Until a hole is found this makes strict progress over a finite set of rational endpoints. A hole adds its constraint to the search. Reaching past $1/2$ certifies coverage by reflection. All membership tests and jumps use integer arithmetic. The independent Python check in `driver.py` sorts exact rational intervals.

To reproduce the grouped searches, run from this directory. Keep Python assertions enabled.

```sh
c++ -O3 -std=c++17 tower.cpp -o tower
./tower 19 80 10 6 300000
python3 driver.py validate
python3 driver.py towers
python3 driver.py residue
```

The first batch after compilation, saved in `t6.txt`, finished every case $19\le q\le80$ with $M=10q$, $P=6$ and $m=1$. No strict cover appeared. The restriction to initial segments within each group matters. This result gives no exclusion for arbitrary choices of coefficients in those groups. Rows marked `limited` in other runs are inconclusive.

### Which searches finished?

| File | Exhausted | Limit reached |
| --- | ---: | ---: |
| [Powers of 2 and 3](t6.txt) | 62 | 0 |
| [Other prime factors and speed ceilings](towers.txt) | 786 | 72 |
| [Residue classes](residue.txt) | 279 | 106 |

Each row of output begins with $q,M,P,m$, the ordering option and the speed budget. These batches overlap in parameters. The [validation log](validate.txt) includes positive controls with more than $q-1$ speeds. Its final `ok` records agreement with a brute-force check on all 150 small tests.

### Trying to remove one speed

The [exchange program](island.cpp) starts from sets of $q$ speeds that already strictly cover the circle. It looks for a replacement of one or two speeds that preserves coverage and eventually lets us remove a speed. It tests fractions with denominators at most twice the speed ceiling, justified in [the notes on the finite test](../templates/README.md).

The recorded [first batch](island1.txt) has $19\le q\le24$, $M=6q$. The [second](island2.txt) has $15\le q\le60$, $M=8q$. Both used depth two. Neither found a smaller cover. Exhaustion here concerns only the explored exchanges. The exact starting dilation limits and queue caps were not recorded. The output shows each visited batch size. To run another check, compile with C++17 and pass the first and last $q$, speed multiplier, exchange depth, queue cap and maximum starting dilation in that order. The random generator uses seed $12331q$.
