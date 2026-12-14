[Session report](README.md) · [Problem 003](../../problems/003.md) · [PDF](report.pdf)

# Lonely runners

**Open · Session interrupted.** We found no proof or counterexample for either formulation. The finite computations below concern explicit speed ranges. No argument here bounds all possible speeds. The proposed lemmas and reductions are working notes and carry no claim of priority or independent proof review.

| What to inspect | Evidence | Limitation |
| --- | --- | --- |
| [Exact search](#bounded-search-results) | Eleven searches exhausted their bounded pools | One more reached its node limit |
| [Modular methods](gate.md) | Explicit residue tests and a failed lifting argument | A prescribed grid can miss every good time |
| [Interval methods](farey.md) | Necessary conditions on a smallest counterexample | Comparable large speeds remain possible |
| [Coloring](criteria/flat.md) | A finite coloring with consistent increments would give a time | [Greedy coloring can fail](criteria/cycle.md) |
| [Fourier analysis](criteria/dilation.md) | A formulation using all integer dilations | No construction for arbitrary dimension |
| [Structure of the speeds](structure/dilates.md) | Draft argument for replacements in a dilated block | No reduction of general tuples to this shape |

## Timing and recovery

The 14 December slot started early at 22:29:27 CET on 13 December and expired at 01:29:27 CET on 14 December. The three hours measure elapsed time. Workspace credit exhaustion interrupted agent work twice. The first gap lasted about 18 minutes. The team resumed at about 23:00 and the last saved agent outputs date to about 23:16. The [seven checkpoints](README.md#research-log) have gaps because logging also stopped. Local searches kept running after the interruptions. The final bounded search wrote its limit record at about 00:54. The report was recovered after the deadline from saved notes and outputs. No extra solving time was added.

## Which denominator?

Take a unit track, a common starting point and $n+1$ distinct constant velocities. For one runner, subtract its velocity and take absolute values. With $\|x\|$ denoting distance to the nearest integer, the question concerns

$$
\min_i\|v_it\|\ge 1/q
$$

at some positive time depending on that runner. Equal absolute values impose identical conditions. The [spreadsheet](../../data/2026-12-11.csv) uses the **total** number $k=n+1$ in $1/(k+1)$, giving $q=n+2$. The classical conjecture uses $q=n+1$. We consider both. A proof for $q=n+1$ implies the spreadsheet bound. To refute the spreadsheet one must show the maximum is strictly less than $1/(n+2)$.

The classical constant cannot increase. For speeds $1,\ldots,n$ take $t=1/(n+1)$. Conversely the $n+1$ points $0,t,\ldots,nt$ on the circle have a consecutive gap at most $1/(n+1)$. Subtract the indices of its endpoints, taking absolute value, to obtain a speed at most that far from an integer. In particular, testing only strict inequality can produce a false counterexample.

## Primary sources and scope

[Sungkawichai and Trakulthongchai, Conjectures 1.1 and 1.2 and Theorem 1.3](https://arxiv.org/pdf/2604.23906) distinguish the two runner counts and prove the classical result through twelve relative speeds. [Allikvere, Theorem 1.1](https://arxiv.org/pdf/2609.02604) reports computer-assisted proofs with thirteen and fourteen relative speeds. These are results for fixed numbers of runners. We did not independently repeat their computations. [Hu and Jing, Theorem 1.1](https://arxiv.org/pdf/2610.23790) give a constant improvement over $1/(2n)$. To infer $1/(n+2)$ from $(1+c)/(2n)$ alone would require $c\ge(n-2)/(n+2)$, which tends to one.

## Rounding and a finite-field lift

See [the two-parameter test](gate.md). When the target denominator is prime, one can turn a sufficiently accurate simultaneous return into a witness if each speed divisible by the prime rounds to a nonzero residue. The example $1,2,3,5$ at denominator five shows why existence of such a return cannot be assumed.

## Looking for a disproof

A disproof for a specified $q$ needs the open sets $\{t:\|vt\|<1/q\}$ to cover the unit circle. Each is a union of arcs with right endpoints $(qj+1)/(qv)$. It suffices to check these endpoints. If the complement is nonempty, its first point after zero must be a right endpoint, since the finite union contains zero. At time $a/b$ the exact test for coverage by $w$ is $q\min(r,b-r)<b$, with $r=aw\bmod b$. Endpoints where two arcs merely touch are uncovered unless a third arc covers them.

### Two search methods

* [Local exchanges](walk.cpp) use necessary rows at reduced fractions of denominator at most $2q$. For denominators at most $q$, one fraction suffices since a hit requires divisibility. A row is the list of speeds in the pool covering that time. The algorithm exchanges selected speeds for unselected ones, increasing the weights of missed rows. For a tuple hitting every current row, it tests exact right endpoints and adds up to 120 missed rows. It accepts a cover only after a full endpoint pass. [The driver](experiment.py) also checks any proposed cover by independently sorting rational intervals.
* [Branch search](branch.cpp) forms the rows for all right endpoints of all speeds through $M$. A cover must hit them all. Hitting every row includes the selected speeds' endpoints and so is sufficient. The search deletes duplicate rows and supersets of other rows. It branches on which speed first hits a shortest remaining row, excluding earlier alternatives from later branches. For a budget of $b$ more speeds, $b+1$ disjoint unmet rows are impossible, as is a number of unmet rows greater than $b$ times the maximum number a single available speed hits. Only exhaustion rules out a bounded pool. A node limit proves nothing about the unvisited branches.

The local search used $q-1$ speeds. A strict cover by $q-2$ speeds would persist on adjoining another speed. Any counterexample with positive integer speeds can be realized by adjoining a stationary runner.

| Pool in the driver | Inclusive range of $q$ | Exchange limit per run | Result |
| --- | ---: | ---: | --- |
| dense | 16–200 | 500,000 | No cover found |
| products | 16–160 | 450,000 | No cover found |
| divisors | 16–114 | 350,000 | No cover found |
| squares | 16–175 | 500,000 | No cover found |
| upper | 16–185 | 550,000 | Every pool has a common safe time |

For the last family the time $1/q^2$ works for the entire pool $[q,9q]$. The first four rows describe heuristic attempts. The number of steps does not certify exclusion. To reproduce them from this directory, compile with a C++17 compiler and pass the mode, lower bound, upper bound and exchange limit to the driver. Random tie breaking can depend on the standard library.

```sh
c++ -O3 -std=c++17 walk.cpp -o walk
c++ -O3 -std=c++17 branch.cpp -o branch
python3 experiment.py dense 16 200 500000
./branch 19 54 18 1000000
```

## Bounded search results

In the [saved output](records/branches.txt), each search used the entire pool $\{1,\ldots,M\}$ and a budget of $n=q-1$ distinct speeds. There is no restriction on which subset is selected. Exhaustion means the search found no strict cover after excluding every branch within this particular pool. The node count measures states in the search tree. Several runs are nested.

| $q$ | $n$ | Largest speed allowed $M$ | Nodes visited | Outcome |
| ---: | ---: | ---: | ---: | --- |
| 20 | 19 | 90 | 22,903,043 | Exhausted |
| 20 | 19 | 105 | 194,186,508 | Exhausted |
| 21 | 20 | 117 | 1,349,637,637 | Exhausted |
| 23 | 22 | 92 | 39,344,390 | Exhausted |
| 23 | 22 | 107 | 297,240,415 | Exhausted |
| 25 | 24 | 116 | 1,080,068,402 | Exhausted |
| 29 | 28 | 93 | 5,922,991 | Exhausted |
| 29 | 28 | 110 | 137,555,325 | Exhausted |
| 31 | 30 | 121 | 1,507,726,005 | Exhausted |
| 37 | 36 | 100 | 1,215,342 | Exhausted |
| 37 | 36 | 124 | 164,319,509 | Exhausted |
| 41 | 40 | 139 | 1,450,000,000 | **Limit reached** |

For example, the two runs at $q=20$ say that 19 distinct positive integers chosen from 1 through 105 always admit a time with all distances at least $1/20$. This gives the weaker $1/21$ in the list too. A single speed above 105 puts a tuple outside those searches. The final row makes no exclusion for the entire pool at $q=41$.

Compile as above. The arguments to `./branch` are $q,M,n$ and the node limit, recorded as `cap`. The [control script](verify.py) compares the decision with brute force over subsets, using an independent implementation of rational interval unions. It matched on 147 small cases with $3\le q\le 9$, $q\le M\le 12$ and $n=q-2,q-1,q$. We did not independently repeat the large runs.

```sh
python3 verify.py
./branch 20 105 19 670000000
```

### Other attempts to find a counterexample

* **Groups of related speeds.** The [group search](grouped/notes.md) chose prefixes within each group. It matched all 150 small controls. One batch covered $19\le q\le80$ with $M=10q$, grouping by the powers of two and three dividing each speed. The search exhausted every case in that batch without finding a strict cover. Other batches include unfinished branches. A separate local search exchanged one or two speeds at a time in existing covers to see whether a speed could be removed.
* **Fixed substitutions.** In the [shifted construction](https://arxiv.org/pdf/2609.23952#page=4), runners can begin at different positions. A [test near a removed speed's return](grouped/notes.md) explains why simply replacing a fixed list of speeds, with no phase shifts, fails as the number of runners grows.
* **Blocks, residue classes and multiples.** We tried selecting one speed per block, selecting entire residue classes within ranges, and combining an initial run of even speeds with selected odd speeds. The [experiments and input lists](templates/README.md) include inconclusive optimization runs. None supplied a counterexample.

## Attempts at a general proof

### From real speeds to integers

The [projection argument](reduction.md) explains why it suffices to solve all the integer cases, including smaller numbers of speeds. If the real speeds have rational rank at least two, a projection can merge two of them without creating a zero speed. Applying the lower-dimensional bound then leaves slack for approximation. Density by itself would miss a witness attained only at equality.

### Arithmetic and interval geometry

The [congruence tests](gate.md) also examine a proposed proof by induction. Adjoining a modulus that divides the existing least common multiple can leave the new residue fixed outside its allowed interval. For the six speeds $1,5,6,7,19,20$, no multiple of $1/49$ reaches the target $1/7$ simultaneously, yet $79/343$ works. Failure on a prescribed grid is insufficient to disprove the conjecture.

Testing [rational endpoints](farey.md) forces divisibility conditions. One very large multiple can pass every one of those tests. Deleting a speed in a minimal counterexample restricts the width of the surviving interval and hence the ratio of the two fastest speeds. This still permits unbounded heights.

### Lattices, Fourier coefficients and dilation

[Weighted minimization](lattice/notes.md) gives a time, but the winning interval need not contain a time at the target distance. A finite cyclic example in the same note and a separate [five-dimensional distribution](harmonic/dual.md) show that positivity of Fourier coefficients and selected uniform projections can hold for distributions confined to the bad set. Neither distribution describes a valid set of runners.

[Requiring invariance under all integer dilations](criteria/dilation.md) removes this defect and gives an equivalent separation problem. The missing step is a construction of the separating trigonometric polynomials for every dimension and all thresholds just below the desired gap.

### Structure near consecutive speeds

Starting with a [dilated consecutive block](structure/dilates.md), we studied how many speeds a putative counterexample would have to replace. The draft uses tests near fractions whose denominators are missing from the block. The claim about a block twice as long also uses [Dumitru and Nacu, Theorem 1.2](https://hexagonmath.org/pdf/2612.01658v1). The argument is included as a draft. Even if all its estimates hold, we have no reason to assume an arbitrary strict cover must be close to one of these blocks. The conjecture still requires dealing with irregular sets of speeds.

### The remaining construction

The [coloring argument](criteria/flat.md) replaces the time search with a finite problem on consecutive integers. Vertices at a speed's distance must have different colors. Around each square, the two paths must have equal sums of positive color increments as integers. This condition permits extension and averaging. Starting the coloring is the unresolved part. Even [permuting a greedy coloring](criteria/cycle.md) fails on $1,4,5$, despite the good time $1/3$. A full proof by this route needs an initial coloring for every speed set at the requested number of colors.

### Incomplete experiments

The session also explored stationary points of weighted trigonometric products and alternative local rules for choosing color increments. No general implication or complete run record survived for these approaches. We draw no conclusion from them.
