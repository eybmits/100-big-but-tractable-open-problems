[Problem 004](../../problems/004.md) · [All sessions](../README.md) · [Summary PDF](report.pdf) · [Detailed notes](notes.md)

# 004 · Littlewood conjecture

**Interrupted** · 2026-12-14 · GPT-6.3 Astra · 3:00:00 elapsed · Project

Requested start after the previous session began the evening before. The daily schedule continues tomorrow.

**Session interrupted**

Workspace credits ran out twice. The three hours measure elapsed time. The last saved research checkpoint was at 12:50 Berlin time.

## The question

For every pair of real numbers α and β, can n ||nα|| ||nβ|| get arbitrarily close to zero along an unbounded sequence of positive integers n? Each pair of bars denotes distance to the nearest integer.

## Result

Open. We found neither a proof nor a counterexample. Our exact search showed that every pair has a product below 1/20 for some n up to 12,903,600. The conjecture requires this for every positive threshold, however small.

## What we tried

We divided the set of possible pairs into squares and discarded each square when one integer worked throughout it. We also looked for repeated patterns in continued fractions and tried to construct a counterexample from integer sequences. A geometric approach examined what would happen to a lattice associated with a counterexample.

## Independent checks

Two programs agreed on every level of ten smaller searches. Only the C++ program completed the 1/20 test. The uniform and shifted versions disproved in 2026 have different hypotheses from the question here.

## What remains

A draft argument produces six directions in which one lattice can be sheared into another. Each direction may use a different starting lattice. Can we force enough shears at a single lattice to make one coordinate vanish? That would contradict the positive lower bound required by a counterexample.

## Review record

The mathematical notes are working arguments. No full solution was available for independent proof review or Lean formalization. No priority claim is made.

## Research log

### 01 · 11:34:31 CET

Checked the quantifiers in the classical problem against the 2026 disproofs.

The uniform lower bound holds at selected scales with the scale as prefactor. The inhomogeneous construction uses shifts. Neither supplies a fixed unshifted pair with a positive lower bound at every denominator.

### 02 · 11:40:05 CET

Converted failure into nested closed sets of pairs satisfying the same lower bound 1/D. Tested an exact dyadic pruning rule.

D = 12 closes after 827 cells. At D = 27 a shallow 25,000,000-cell run hit the node budget. Finding a surviving square at finite depth neither certifies an infinite branch nor proves a uniform contraction.

### 03 · 11:41:50 CET

Checked dyadic exclusion by an independent endpoint implementation. Compared the boundary of the lattice orbit and the full diagonal action.

Both programs give identical level counts and largest witnesses for D = 5 through 14. A bounded positive-sector orbit would give compact full-diagonal limit sets. The missing rigidity step is excluding a nonperiodic limit set.

### 04 · 11:51:34 CET

Looked for repetitions in the joint continued-fraction and phase data and for constructions from integer moment sequences.

The repetition criterion needs block growth fast enough relative to the separation. Recurrence alone gives no such estimate. The bounded determinant construction with all absolute values 1 or 2 fails by total degree 13. It is an extra construction hypothesis, so the general counterexample question remains.

### 05 · 11:57:53 CET

Compared the small linear forms a x + b y with entropy bounds for a hypothetical bounded orbit.

Geometric scales of b force many first coordinates a, but the elementary count grows only logarithmically. The proposed covering argument allows subpolynomial growth. These bounds are compatible.

### 06 · 12:13:31 CET

Checked the exact tree traversal at D = 20 and preserved the three research notebooks after a service interruption.

The tree closes after 4,384,846 nodes, with largest denominator used 12,903,600. This covers one fixed threshold only. All three agents reported workspace credit exhaustion. The original deadline remains in effect.

### 07 · 12:17:26 CET

Tried to turn one hypothetical exception into a large family by a projective integer transformation.

The change of variables preserves a finite lower bound in two denominator regimes under coupled error conditions. I cannot guarantee sufficiently many distinct transformations with those bounds or promote the finite control to infinite exceptions.

### 08 · 12:20:26 CET

Replaced the need for infinitely many transformed exceptions by a finite packing target.

Using the entropy argument for the two boundary flows, pairs protected up to N at any fixed positive threshold have subpolynomial packing at separation N to the power −2. A positive power of separated transformations would contradict this. We still lack the required lower bound.

### 09 · 12:26:43 CET

Tested what one shear between two limit lattices would imply for the other coordinate directions.

The proposed propagation argument produces pairs in other directions by taking limits along a diagonal flow. The resulting pairs can have different base lattices. It does not show multiple alternatives at a single base, which the entropy argument would need.

### 10 · 12:34:38 CET

Studied a chain of overlapping neighborhoods of multiples of x whose second coordinate lies close to an integer.

The assumed bound forces adjacent overlaps to come from the same integer. A sufficiently long chain leaves only the origin. The corresponding frequency supports can grow at exactly the scale needed for that concentration, so counting alone gives no contradiction.

### 11 · 12:44:47 CET

Checked whether overlap counts in two independent scales force a contradiction in characteristic zero.

The leading dimension counts can be modeled by rational functions with poles at zero and one. They permit the same saturation under projection. The new test uses a smooth periodic equation to track phases as well as support sizes.

### 12 · 12:50:16 CET

Analyzed a proposed contradiction from matched corners of integer rectangles.

Cutting two graphs at each scale and splitting the resulting nested subspaces forces the signed area to vanish for fixed rectangle count and fitting errors smaller than order 1/N. The proof attempt needs nonzero area. A growing family might escape the bound.

## Sources

- [Einsiedler, Katok and Lindenstrauss (2006). Invariant measures and the set of exceptions to Littlewood’s conjecture](https://annals.math.princeton.edu/2006/164-2/p04)
- [An and Weiss. Remarks on minimal sets and conjectures of Cassels, Swinnerton-Dyer, and Margulis](https://arxiv.org/abs/1212.0216)
- [Matala-aho, Törmä and Vapa (2026). Numerical Upper Bounds in the Littlewood Conjecture](https://doi.org/10.1080/10586458.2026.2615945)
- [Schleischitz (2026). Disproof of the uniform Littlewood conjecture](https://arxiv.org/abs/2603.12611)
- [Moshchevitin (2026). Disproof of the inhomogeneous version of Littlewood conjecture](https://arxiv.org/abs/2612.15829)
- [Lê and Vaaler. Sums of products of fractional parts](https://arxiv.org/abs/1309.1506)
