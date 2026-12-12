[Problem 001](../../problems/001.md) · [All sessions](../README.md) · [Summary PDF](report.pdf) · [Detailed notes](notes.md)

# 001 · Lehmer's Mahler-measure problem

**Partial** · 2026-12-12 · GPT-6.3 Astra · 3:00:00 elapsed · Project and literature

## The question

Is there a fixed gap above 1 for the Mahler measures of all nonzero integer polynomials? To compute the measure, start with the absolute leading coefficient and multiply by the absolute value of each root outside the unit circle, counting multiplicities.

## Result

The general problem remains open. For integer polynomials with at most five nonzero terms, our proposed proof gives a sharp answer in every degree. The smallest measure above 1 is Lehmer’s number, about 1.17628081826. A five-term polynomial of degree 12 attains it. Every larger measure in this class exceeds 1.19.

## What we tried

Reciprocal symmetry pairs the exponents. A coefficient bound and averages over two angles then leave 661,788 cases. Exact integer arithmetic gives 26 with measure 1, four with Lehmer’s measure and 661,758 above 1.19. We also tested six terms, searched for counterexamples and studied how roots can cluster near the unit circle.

## Independent checks

A second calculation covered all 661,788 cases by cubing roots or using rigorous intervals. In a separate six-term test, 41 inputs contained a Lehmer factor. Only 30 had the same measure. In the other 11, the remaining factor raised the measure. These are internal checks. There is no external review or Lean certificate for this result.

## What remains

We checked 54,457,688 six-term cases up to normalized frequency 200 for coefficients ±1 and 92 for the other coefficient choices. Higher frequencies remain. The main obstacle is that the number of terms can grow without bound. One approach is to multiply by cyclotomic factors, which preserve the measure, and bound the average fluctuation of the log modulus on the unit circle.

## Review record

Independent project reviewers checked the analytic reduction and finite cases for five terms. Root cubing covered 654,432 cases and interval arithmetic covered 7,356. Separate checks also covered the 2,820 integral bounds used in the six-term limit argument, the 329 difficult signed orbits and the small factors in the signed search. The full six-term scan was not independently repeated. The timed search stopped during the next block above 92 for the other coefficient choices. We include only completed blocks. No argument covers unrestricted polynomials. We make no priority claim.

## Research log

### 01 · 10:21:46 CET

Checked the formulation, recent high-degree constructions, congruence bounds and the house theorem.

The construction gives examples. The congruence results impose coefficient conditions. A bound for the largest root by itself loses a factor of the degree in the exponent. The unrestricted gap still needs an argument.

### 02 · 10:27:27 CET

Tested hedgehog capacity bounds and a congruence method based on cyclic resultants.

Unweighted capacity permits very few spines to carry the excess. Silverman’s averaging already gives a direction of the resultant criterion. A proposed reverse direction groups near-resonant angular arguments by a single denominator and controls their aggregate loss with a Vandermonde inequality.

### 03 · 10:31:27 CET

Derived a finite-window estimate by assigning each folded root at most one close rational angle and bounding the combined loss with a Vandermonde determinant.

Independent first review found no gap. A universal Mahler gap is equivalent to reaching an absolute resultant of at least 3^d by some n at most C times the degree. The existence of such a C remains to be proved.

### 04 · 10:33:11 CET

Scanned Michael Mossinghoff’s pinned degree-200 list by exact integer resultants, testing both P(x) and P(-x). Used only coefficients, not decimal measures.

The 10,236 rows produced 20,472 sign cases. Every case reached 3^d by n = 5d. Only the degree-12 polynomial on line 162 with the original sign first crossed at 5d, with absolute resultant 692224. The list is not exhaustive in arbitrary degree.

### 05 · 10:38:23 CET

Recomputed the tight example and Lehmer’s polynomial by fraction-free determinants in the quotient ring. Tested the effect of zero roots.

Rational root isolation gives 1.1762808182599 < M(L) < 1.1762808182600 for Lehmer’s polynomial L. The degree-12 record is exact. The larger class already defeats C = 5, since x^4 L first crosses at n = 77 for degree 14. Padding L by more zero roots forces C to be at least log(3)/log M(L).

### 06 · 10:43:17 CET

Pursued three possible sources of a uniform bound. They use angular energy, the count of small cyclotomic norms, and integer sequences built from Salem conjugates.

Discriminant estimates still allow energy to grow with degree. The norm count can exclude almost all orders except those close to unit-circle conjugates. A bounded sum of absolute weights in a Salem trace forces a gap, but a general bound on those weights is missing.

### 07 · 10:50:51 CET

Checked the single-growing-root trace argument by summation by parts, compared the unpadded discriminant method, and reran the degree-30 interlacing certificate.

The trace estimate yields an explicit gap at fixed auxiliary weight, allowing extra roots of unity. Boyd’s example 32 needs leading coefficient two in the unpadded interlacing problem. No monic candidate survives all moment tests. Padding or a uniform larger coefficient might still work.

### 08 · 10:55:25 CET

Extended the integer test to the 996 polynomials in the Chervonyi–Gukov–Luong companion data, considering both signs. Re-ran the Mossinghoff scan with monic reduction and shared even-index results.

All 1,992 sign cases in the second file reached 3^d by 5d. The maximum occurred only for the degree-12 original on CSV row 3. Both scans gave the same maximizer. Their populations overlap.

### 09 · 10:57:34 CET

Used the integral Euler exponents of the Taylor series and the factorization of P into an inner part and a zero-free part. Estimated how a small Mahler measure perturbs the integer exponents.

A proposed uniform gap holds when the centered logarithm of the boundary modulus has bounded L^p norm for any fixed p greater than one, even after cyclotomic balancing. The quantitative second-moment proof is under independent review. There is no general variance bound yet.

### 10 · 11:04:43 CET

Replaced the first boundary-moment hypothesis by uniform integrability, using a least-common-multiple constraint on the nonzero integer exponents. Tested a different phase argument at the L¹ endpoint.

The general lemma now works under uniform integrability. With a fixed number of roots inside the disk, a progression with nonzero curvature forces the first absolute moment to grow at least on the scale log(1/h) divided by log log(1/h). The bounds still depend on the number of interior roots or on control of the boundary logarithm.

### 11 · 11:08:09 CET

Replaced the boundary norm assumption by the first absolute moment. Used a determinant of integer coefficient rows, normalized by a bounded analytic denominator, and approximated its translates by finitely supported columns.

A bounded first absolute moment forces a ratio of two sparse integer polynomials. Sublevel estimates for those polynomials bound the second moment and give a gap. Both a finite argument and a limit argument are being checked. No general bound on the best first moment after cyclotomic balancing is available.

### 12 · 11:15:14 CET

Searched for cyclotomic products that make each input sparse. Used LLL on simultaneous coefficient vectors, exact autocorrelations and a search over products of cyclotomic factors.

Plain integer multiplication independently verifies 11,232 identities, counting overlapping files separately. Each resulting polynomial has only coefficients 0, 1 or -1. There are at most 17 nonzero terms per Mossinghoff row and at most seven per high-degree row. These are witnesses, with no assertion of minimality.

### 13 · 11:19:40 CET

Analyzed every pair of signed monomial substitutions into Boyd’s two-variable polynomial. Conditioned on the product of the arguments and used a curvature bound to control logarithmic singularities.

The proposed lower bound exceeds log(1.19) once the reduced exponent sum reaches 64. Exact root squaring and direct factor identities classify the 2,460 smaller tuples. Only the measures of Lehmer’s degree-10 polynomial and a degree-18 polynomial appear strictly between 1 and 1.19. Independent checks are in progress.

### 14 · 11:24:21 CET

Extended the sharp lower bound to every integer polynomial with at most five nonzero terms. Used reciprocal symmetry, coefficient bounds and conditional logarithmic averages to obtain a finite remainder.

The finite part contains 661,788 tuples in 344,544 sign orbits. Integer root squaring and exact factorization give 26 with measure one, four with Lehmer’s measure and 661,758 above 1.19. The signed Boyd family passed independent checks. A second check of the larger finite range is under way.

### 15 · 11:35:19 CET

Rechecked the five-term proof via cubic root powering in all 654,432 larger-coefficient cases and Arb enclosures in the remaining 7,356. Extended the search to six signed terms.

The independent checks agree on every count. For six signed terms an auxiliary polynomial minorant bounds the independent-angle mean below by 0.19. A direct scan in increasing degree is running. Coincident or nearly dependent frequencies still require an argument.

### 16 · 11:42:55 CET

Extended the two-angle proof to all integer central coefficients for signed additive triples. Replayed both cyclic-resultant scans from the archival scripts.

The extra 3,696 small triples split into eight cyclotomic cases and 3,688 above 1.19. For both data sets the maximum first crossing divided by degree was exactly five, using 14,913 and 1,546 exact evaluations.

### 17 · 11:51:42 CET

Applied the hedgehog criterion to radial log distances and considered changes of variables to suppress the largest outliers.

Two reviewers validated the bound d times the sum of squared radial logarithms at least 1/10 for non-torsion algebraic units. This covers the Fili–Miner variant for p at least 2. Pairing exterior branch points by a Chebyshev substitution leaves a parity obstruction.

### 18 · 12:00:31 CET

Counted exact representations and rechecked the measures of both samples, independent of their decimal columns.

Signed Boyd identities hold for 993 of 996 high-degree rows and 3,095 of 10,236 older rows. Including five-term lifts covers at least 9,199 older rows. On each list only L and H up to sign substitutions remain below 1.19.

### 19 · 12:07:17 CET

Replaced the long iteration in the sparse-quotient proof by choosing translates of integer boxes and one new generator per step.

Two reviewers checked the determinant and covering estimates. If h is log Mahler measure and g is the centered boundary logarithm after arbitrary cyclotomic balancing, log log(1/h) is at most four times the first norm plus a logarithmic error. A uniform upper bound for that norm is missing.

### 20 · 12:19:30 CET

Analyzed every rank-two limit of polynomials with up to six integer terms by conditioning on phase angles, using orthogonality of radial Zernike polynomials to control the Fourier tail.

Candidate smallest accumulation point is the two-variable Boyd measure. Exact small-relation certificates cover 411 unit-coefficient and 2,409 weighted parameter choices. A full review of the transfer and the distinct-value proof is underway.

### 21 · 12:29:00 CET

Combined the integer-box argument with a projection to successively larger tori, Sylvester minors for common factors and a lower-degree specialization.

The new bound is a single logarithm. For positive log measure h below 1/4 and first norm K of the centered real boundary logarithm, log(1/h) ≤ 18K plus O(log(2+K)). Three independent checks support the lifting argument. The estimate still leaves the upper bound for K open.

### 22 · 12:33:59 CET

Checked periodic representations in the proposed beta-expansion route, comparing Proposition 5.29 with the dependence on the base in the cited representation theorem.

Found a reciprocal degree-12 Salem example whose greedy truncations preclude simultaneous bounded signed digits and arbitrarily late first digits. It tests a uniformity inference outside the specific small-measure range. It is not a counterexample to Lehmer.

### 23 · 12:44:48 CET

Rechecked the large signed six-term enumeration with deeper Graeffe iteration and a separate cubic formula.

All 8,788,808 primitive signed cases through outer frequency 200 classified. The 329 unresolved sign orbits after 12 binary steps all clear 1.19 at cubic power 6,561. This leaves an untested frequency range and other coefficient choices.

### 24 · 12:45:52 CET

Applied finite-group Parseval to integer Euler exponents and the Hilbert matrix on paired residue classes to the Blaschke logarithm.

Obtained an explicit lower bound on h times one plus the boundary log variance with no logarithmic losses, hence an inverse-square term-count bound even for a sparse quotient after cyclotomic corrections. Need an upper bound on the optimized variance.

### 25 · 12:52:33 CET

Extended the variance argument to rational pairs and all real boundary moments from p just above one through two. Tested a local Turan estimate for polynomials of bounded coefficient height.

A weighted convolution estimate controls finite logarithm series in circle norms. Together with a differential estimate this forces the p-th moment to grow at least on the scale h^(1-p). For signed polynomials the lower bound on log measure is of order at least 1/(s log(2s)) with s the term count. No control independent of s follows.

### 26 · 12:58:43 CET

Used simultaneous angular approximation adapted to the amplitudes of exterior roots, then tested short differences on many intervals.

If a root carries a fixed fraction of log measure h, boundary log variance must grow at least as fast as log(1/h)/h, even when the remaining root count is unrestricted. Two independent checks passed. The diffuse case remains.

### 27 · 13:04:28 CET

Looked for sparse relations on a positive fraction of a polynomial after reduction modulo a prime. Used sums of exponents, a coefficient pigeonhole argument and determinants on the quotient by the polynomial.

The modular common-factor estimate gives a gap for bounded support and comparable degree even at a ramified prime. This includes reductions with a bounded number of periodic pieces. A separate direct argument treats a common inner residue. There is no proof that every small-measure unit meets these hypotheses.

### 28 · 13:14:18 CET

Extended finite-prefix moment estimates to subsequences and cyclotomic coefficients. Tested sparse relations over abelian fields using the Frobenius norm of an angular Gram matrix.

The estimate N times absolute logarithmic height is at least a constant times b/s² for b independent relations supported on s exponents up to N. This gives a relative gap at fixed support size. Multiple decimated variance constraints still allow bounded total energy after scaling, as shown by a nonintegral trigonometric test.

### 29 · 13:19:00 CET

Checked the signed six-term exceptional measures by an independent search for complementary polynomial remainders, then squared roots of each cofactor until exact repetition or exclusion.

The test found 41 inputs with a Lehmer factor but just 30 with a cofactor of measure one, and eight of eight for H. This recovers the small measures in the signed scan. The extra 11 illustrate why divisibility alone would overcount.

### 30 · 13:19:21 CET

Extended the six-term calculation to all admissible integer coefficients at low frequencies. Checked the overlap of structured and dispersed exterior-angle estimates and the remaining ranges of the proof.

The extra 54 magnitude pairs are fully classified through normalized frequency 92, with only units and measures above 1.19. The final block is still running. The angular estimates still need spacing or other structural hypotheses. None of the tested implications supplies an unrestricted solution.

## Sources

- [Akhtari and Vaaler on coefficients of sparse polynomials](https://arxiv.org/abs/1810.12413)
- [Dobrowolski on small values of sparse polynomials](https://doi.org/10.4153/CMB-2016-066-x)
- [Boyd and Mossinghoff on small limit points of Mahler measures](https://doi.org/10.1080/10586458.2005.10128936)
- [Mossinghoff on polynomials of small Mahler measure](https://doi.org/10.1090/S0025-5718-98-01006-0)
- [Smyth on the Mahler measure of algebraic numbers](https://arxiv.org/abs/math/0701397)
- [Dimitrov on the Schinzel–Zassenhaus conjecture](https://arxiv.org/abs/1912.12545)
- [Fili and Miner on norms and Lehmer’s problem](https://web.ma.utexas.edu/users/zminer/norms.pdf)
- [Mossinghoff’s database through degree 200](https://github.com/mossinghoff/Mahler-Measure-Database/blob/598fbc5ba96de6094a67e9a928a6f48f4055e02c/AllSmallMeasures_200.txt)
- [Chervonyi, Gukov and Luong on high-degree examples](https://arxiv.org/abs/2610.30277)
- [ProofAtlas #168 · original list entry](https://www.proofatlas.ai/open-problems/#problem-lehmer-s-mahler-measure-problem)
