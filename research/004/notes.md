[Session report](README.md) · [Problem 004](../../problems/004.md) · [PDF](report.pdf)

# Littlewood's conjecture

**Open.** We found no proof or counterexample. Our completed search at threshold 1/20 supplies one bound. A proof needs a way to make that bound arbitrarily small. The arguments below are working notes, with no claim of novelty or independent proof review.

## Guide to the attempts

| Route | What prevented a solution |
| --- | --- |
| [Subdivision of the unit square](#reproduction) | A finite list of thresholds cannot establish the limit. |
| [Continued fractions](recurrence.md) | Repeated blocks must be sufficiently long relative to their separation. We could not force this for every pair. |
| [Counterexample constructions](constructions.md) | Removing the shifts, using cubic norms and imposing small determinants each ran into a different obstruction. |
| [Lattice shears](shears.md) | A draft argument gives six directions, possibly at different lattices. We could not force a full line of shears at one lattice. |
| [Changing an exceptional pair](#can-one-exception-be-changed-to-produce-many-others) | The transformed pairs would need to meet two accuracy requirements at once. |
| [Sparse integer coefficients](sparsity.md) | The proposed upper bound allows the logarithmic growth we could force. |
| [Fourier analysis](overlaps.md) | Counting frequencies gives growth compatible with the assumed lower bound. |
| [Matching rectangle corners](matching.md) | The desired nonzero signed area cancels for a fixed number of sufficiently accurate matches. |

## Timing and recovery

This extra session followed the overnight start of #003. The clock ran from 11:33:22 to 14:33:22 CET on 14 December 2026. Workspace credit exhaustion interrupted Astra twice. Work resumed after the first interruption at about 12:13. The last of the [12 checkpoints](README.md#research-log) was at 12:50:16. The second interruption prevented further logged research. The three hours are elapsed time, and active model time is unknown. We recovered this report after the deadline without starting another search.

## Target and quantifiers

Write $f_n(x,y)=n\|nx\|\,\|ny\|$, with distance to the nearest integer. A rational coordinate gives zero at all multiples of its denominator. Otherwise each $f_n$ is positive, so vanishing of the infimum is equivalent to vanishing of the limit inferior. In particular a counterexample requires **one fixed pair** and a constant $c>0$ with $f_n\ge c$ for every positive integer $n$. Each coordinate must be badly approximable since $n\|nx\|\ge 2c$ and likewise for $y$. If $A x+B y=C$ for integers with $B\ne0$, take $n=|B|q$ at convergent denominators $q$ of $x$. The distances are at most $|B|/q$ and $|A|/q$, so $f_n\le |A| B^2/q$. A putative exception must therefore have $1,x,y$ rationally independent.

### Which disproofs apply?

* [Schleischitz](https://arxiv.org/abs/2603.12611) disproves a uniform formulation. A positive lower bound for $Q\min_{n\le Q}\|nx\|\,\|ny\|$ on a subsequence of scales implies at best the corresponding bound times $n/Q$ for $f_n$. That ratio can tend to zero.
* [Moshchevitin](https://arxiv.org/abs/2612.15829) uses inhomogeneous shifts. Small distance to an integer can coexist with a large distance to a half-integer. The construction does not force the unshifted product away from zero.
* [Einsiedler, Katok and Lindenstrauss](https://annals.math.princeton.edu/2006/164-2/p04) prove Hausdorff dimension zero for the exceptional set. Even a single exceptional pair would refute the claim.

## Compactness and the search for an infinite branch

Restrict by symmetry to $0\le x\le y\le 1/2$. Fix a positive integer $D$. The closed sets defined by $f_n\ge 1/D$ for all $1\le n\le N$ decrease as $N$ increases. Compactness makes nonemptiness at **all** $N$ equivalent to existence of a counterexample at this threshold. For a proof of the conjecture the required statement is that for **every** $D$ some finite $N(D)$ gives an empty set.

For a closed square of side $1/M$ with lower corner $(i/M,j/M)$ and $M=2^k$, let $r_i=n(2i+1)\bmod 2M$ and $U_i=\min(M,n+\min(r_i,2M-r_i))$. The triangle inequality gives $\|nx\|\le U_i/(2M)$. Discard the whole square when $D n U_i U_j<4 M^2$. The strict inequality protects points on the boundary. Since $U_i\ge\min(n,M)$ and $n\ge M$ gives both maxima $M$, for $D\ge4$ only $D n^3<4M^2$ can cut a square. Only integer comparisons discard squares. A floating-point cube root selects the trials.

For a counterexample meeting this threshold, a nested branch containing it survives indefinitely. Conversely if an infinite branch survives this test with increasing depth and unbounded trial range, its limiting point must satisfy every lower bound by continuity, since for fixed $n$ both upper estimates converge to the actual distances. This converse does not apply to a finite prefix.

### Reproduction

Run in the folder containing [boxes.cpp](boxes.cpp) and [check.py](check.py).

```sh
c++ -std=c++17 -O3 boxes.cpp -o boxes
python3 check.py ./boxes
./boxes 18 39 50000000
./boxes 20 43 60000000
./boxes 27 18 25000000
```

The program takes the denominator of the threshold, the depth cap and the node budget. Each output row gives the depth, number of squares visited and number retained. The largest witness is the largest integer used to discard a square. We make no claim that it is optimal.

| Threshold | Squares visited | Largest witness | Evidence |
| --- | ---: | ---: | --- |
| 1/12 | 827 | 107 | [Covered](D12.txt) |
| 1/18 | 399,396 | 426,090 | [Covered](D18.txt) |
| 1/20 | 4,384,846 | 12,903,600 | [Covered](D20.txt) |
| 1/27 | 25,000,000 | — | Node budget reached at depth cap 18. Inconclusive. |

The [two implementations agreed](verified.txt) at every level and on the greatest witness for each $D=5,\ldots,14$. The Python check uses the two endpoint distances and any intervening half-integer peak. The larger tests used only C++. A separate run of `./boxes 27 36 5000000` continued locally through the first credit interruption. Its final output was unavailable at recovery. We draw no conclusion from it.

For comparison, [Matala-aho, Törmä and Vapa](https://doi.org/10.1080/10586458.2026.2615945) study numerical upper bounds by continued fractions. The computations here test the method and do not establish priority.

## The full diagonal limit

A putative exceptional pair gives a lattice
$L=\{(n,nx-p,ny-q):n,p,q\in\mathbb Z\}$.
For $a(s,t)=\operatorname{diag}(e^{-s-t},e^s,e^t)$, $s,t\ge0$, every vector with $n\ne0$ has product of absolute coordinates at least $c$, so its sup norm is at least $c^{1/3}$. Other nonzero vectors have sup norm at least one. Mahler compactness gives a compact orbit closure for this sector. If $s,t\to+\infty$, every bounded sequence of nonzero vectors in these lattices eventually has $n\ne0$. Thus every nonzero vector in an interior limit lattice has absolute product at least $c$. The collection of such limits is invariant under the entire positive diagonal group, since any fixed shift of $s,t$ still leaves both tending to infinity.

This reduction alone loses information. Full diagonal orbits of lattices from totally real cubic fields can be compact. The original lattice has two coordinate axes with nonzero lattice vectors, so it cannot itself have that property. The missing step is to force enough structure on a limit to constrain the original orbit. In particular [An and Weiss, Theorem 2](https://arxiv.org/abs/1212.0216) relate the general bounded-orbit conjecture to minimality for the kernels of roots in the diagonal group. Minimality for the whole group does not supply that stronger property by definition.

## Can one exception be changed to produce many others?

Here is a finite test for changing one coordinate while keeping control of the other. It explains a mismatch in the error scales that prevented an entropy argument.

Assume $f_n(x,y)\ge\rho>0$ for every $n\ge1$. Choose integers $a,b,c,d,k,l$ with $ad-bc=1$, put $h=cx+d\ne0$, and set

$$
X=(ax+b)/h,\qquad Y=(y+kx+l)/h,\qquad
\lambda=cY-k.
$$

Suppose for some $T>0$ and positive integer $N$ we have

$$
|X-x|\le T,\quad |ch|T\le1/2,\quad
N^2|Y-y|\le\rho/4,\quad N^3 T^2 |\lambda h|\le\rho/4.
$$

Then $f_j(X,Y)\ge\rho/4$ for every $1\le j\le N$. To check this take integers $p',q'$ nearest to $jX,jY$ and write $E=jX-p',F=jY-q'$. If $|E|\ge jT$ then $|jx-p'|\le2|E|$. We have

$$
\rho\le 2 j |E| (|F|+j|Y-y|)
\le 2 f_j(X,Y) + N^2 |Y-y|
$$

using $|E|\le1/2$. Otherwise let $n=aj-cp'$, $p=dp'-bj$, $q=q'-kp-ln$. Direct substitution gives

$$
n=j/h+cE,\qquad nx-p=hE,\qquad ny-q=F+\lambda h E.
$$

Now $j/2\le |nh|\le3j/2$, in particular $n\ne0$. Thus $\rho\le(3/2)(f_j(X,Y)+N^3T^2|\lambda h|)$, proving the test in the second case as well.

The last two constraints are coupled. In fact $\lambda h=cy+cl-kd$ and $h(Y-y)=kx+l-(h-1)y$. Rounding either expression separately can make the other too large. A collection of short orbit returns does not by itself give many distinct choices meeting both error bounds. Nor would a bound through one finite $N$ put the new pair in the infinite exceptional set. This leaves two gaps in an argument based on generating more exceptions from one.

### Finite control would suffice for a packing contradiction

There is a way around the second gap alone. For any **fixed** $0<\rho<1$, consider all pairs modulo one satisfying $f_n\ge\rho$ through $n=N$. At separation $N^{-2}$ the maximum number of these pairs is $N^{o(1)}$ in the sense of an upper bound. The following is the argument we used, based on the entropy method of [Einsiedler, Katok and Lindenstrauss, Sections 9 and 10](https://arxiv.org/pdf/math/0612721).

1. Every translate $a(s,t)L$ with $s,t\ge0$ and $s+t\le\log N$ lies in the same compact set $K$ of unimodular lattices with shortest sup norm at least $\rho^{1/3}$. For $|n|>N$ the first coordinate alone has modulus bigger than one. The cases $n=0$ and $1\le |n|\le N$ follow as above.
2. Let $K_r$ consist of lattices in $K$ whose translates by the same triangle through $s+t\le r$ stay in $K$. They are nested compact sets. Their intersection $K_\infty$ is forward invariant under both half-flows. If empty, some $K_r$ is already empty. Otherwise each time-one boundary map $H=a(1,0)$ and $G=a(0,1)$ has zero topological entropy there. Indeed, positive entropy for either would give a measure of positive entropy by the variational principle. As in the proof of EKL Theorem 10.1, averaging it over larger and larger squares in the cone preserves at least that entropy by affinity and upper semicontinuity (Corollary 9.3). The limit is fully diagonal-invariant and supported on the compact set, contradicting Corollary 1.4 after ergodic decomposition.
3. Fix a small metric tolerance and any $\epsilon>0$. For $H$ one can cover $K_\infty$ by at most $\exp(\epsilon m)$ open sets small in the metric of the first $m$ iterates, for some sufficiently large fixed $m$. Use slightly enlarged neighborhoods in the ambient space for this cover. Its union contains $K_r$ for some fixed $r$ by nested compactness. Starting at any surviving lattice one can therefore cover consecutive blocks of $m$ iterates through time $\lfloor\log N\rfloor-r$, since each block starts in $K_r$. The remaining bounded number of steps costs a fixed factor by compactness of $K$. Here $m,r$ and the tolerances are independent of $N$. The bound for $G$ is the same. Intersect the two covers for a bound $O_\epsilon(N^{2\epsilon})$.
4. To justify separation, partition the starting pairs into finitely many small coordinate boxes first. Within a box the near-identity change between their lattices is $I+\Delta x E_{21}+\Delta y E_{31}$, where $E_{ij}$ is a matrix unit. Compactness gives a uniform neighborhood of identity in which the change between close lattices is unique. Take the tolerance small enough that conjugating a small change by one step still lies in this uniqueness neighborhood. Thus the changes along a common itinerary are exactly its conjugates by induction. After $j$ steps of $H$, the first coefficient is $e^{2j}\Delta x$. For $G$ the second is $e^{2j}\Delta y$. At $j=\lfloor\log N\rfloor$ both differences must therefore be $O(N^{-2})$. Only boundedly many separated points fit in each common set. Since $\epsilon$ is arbitrary this gives the assertion.

Consequently, a polynomial number of separated changes meeting the finite test at some fixed margin would suffice. The missing lower bound is the first gap above. We have no way to guarantee such a supply of integer transformations.

## The last approach

We tried to exploit a smooth periodic function whose mixed difference in the two rotation directions equals one away from a narrow region. The idea was to sum differences over integer rectangles with $|ab|$ at most a small multiple of $N$. After cancellation the sum should recover the signed area. Very close matches between corner phases would instead make the sum small.

The [cut argument](matching.md) explains why fixed-size matches cannot produce the desired contradiction. A second version used a graph with endpoints at the phases $a\alpha-b\beta$ and $a\alpha+b\beta$ modulo one. A long directed path or a cycle with controlled matching errors might force a contradiction. Having many edges alone does not ensure that such a path exists. We did not establish the needed length and error estimates together.
