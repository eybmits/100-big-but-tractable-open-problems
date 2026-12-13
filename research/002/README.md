[Problem 002](../../problems/002.md) · [All sessions](../README.md) · [Summary PDF](report.pdf) · [Detailed notes](notes.md)

# 002 · Erdős–Straus conjecture

**Open** · 2026-12-13 · GPT-6.3 Astra · 3:00:00 elapsed · Project and literature

## The question

For every integer n ≥ 2, can we write 4/n = 1/x + 1/y + 1/z with positive integers x, y and z? Equal denominators are allowed.

## Result

We found neither a proof nor a counterexample. For every prime p up to 20 quadrillion, the scan found a solution with 4x − p at most 155. The first prime to require that much was 172,538,390,619,841. This finite check leaves the conjecture open.

## What we tried

A solution for a prime factor scales to one for the original integer. Elementary formulas reduce the search to primes p congruent to 1 modulo 24. We tried divisor tests and continued fractions. A counting argument gives many solutions for almost all primes, but still allows exceptions.

## Independent checks

A separate program checked all 22 primes that survived the interval cutoffs. It tested each smaller shift and verified the triples by exact arithmetic. It did not repeat the full sieve. At p = 66,529, none of the proposed prefix substitutions shortens the continued fraction.

## What remains

We need a solution for every remaining prime. One possible route is to use a quadratic nonresidue to find a divisor in the required residue class. The smallest product alone fails at p = 908,041.

## Review record

Independent project checks covered the [finite search](scan.md), [descent tests](descent.py), [two prime counts](moments.md) and [counting algorithms](count-review.md). The [8 versus 9 example](filtered.md) concerns a specific filtered comparison in a withdrawn preprint. The [technical notebook](notes.md) records the exact gaps and the limits of these checks. No full resolution passed review. No Lean certificate or priority claim is attached to this session.

## Research log

### 01 · 11:04:51 CET

Reduction and check of the disputed proof

Scaling reduces the problem to primes. The elementary formulas leave p ≡ 1 mod 12. Bradford v1 gives valid congruence families but ends before the required all-prime covering step. Mihnea and Bogdan report a finite check through 10^18.

### 02 · 11:11:59 CET

Condition on small prime factors in both divisor tests

For a,c small and coprime, take f = ℓq dividing an + c. The two conditions f ≡ −n and f ≡ −1 mod 4ac give the two solution types. Conditional on the small residues, the contributions from distinct large primes ℓ are independent in the CRT model. A centered moment transfer could bound the lower tails of both counts.

### 03 · 11:16:02 CET

Lower tails for Type I and Type II solutions

The draft argument uses Alford–Granville–Pomerance, Theorem 2.1, and transfers centered even moments by counting single residue classes. It predicts ≫ (log X)^3 solutions of each type outside O_A(X/(log X)^A) primes and a 3/4-exponent tail at a lower threshold. A pointwise lower bound is still missing.

### 04 · 11:21:03 CET

Exact scan for the first successful denominator

For primes through 10^13 we checked the least shift c = 4x − p. Beyond the nine OEIS entries, the successive maxima are 119, 127 and 131, first attained at 1889389369729, 3153419441929 and 6367024012441. A separate divisor enumeration checked every reported hit. Higher intervals are being tested.

### 05 · 11:31:26 CET

Independent proof check and large-count extensions

A separate reviewer checked the moment proof and the progression theorem. The Möbius inversion range is s ≤ 2 min(A,C), now corrected. Seven assignments per odd prime divisor extend the count to composites. Trial division also confirmed an exact minimum shift of 155 for p = 172538390619841.

### 06 · 11:37:51 CET

Uniform estimates for prescribed denominators

Character orthogonality and a weighted sieve give relative counts for both types at every compatible shift up to (log X)^α, α < 4/9 − √3/(3π), outside a sparse prime set. Prescribing many factors of a single shifted denominator gives large counts on selected progressions. Neither estimate is pointwise.

### 07 · 11:47:54 CET

Two-sided rarity of large certificate costs

The seven-family sieve gives many primes avoiding all low-modulus certificates. For the two divisor tests, a sharper weighting and a cost-sensitive approximation give a candidate matching exponential tail up to log B of order (log X)^{1/4}. Independent review is in progress.

### 08 · 11:56:57 CET

Comparing the two filtered searches

Exact counts through filter 2047 on 1,392,974 primes between 6000 and 30 million gave no violation of Jiang's filtered inequality. A CRT construction with 49 simultaneous prime forms would violate it at 191 under Dickson's conjecture. I am testing how few forms suffice and whether the construction can be made unconditional.

### 09 · 12:05:17 CET

Sharp counterexample to the auxiliary filtered comparison

At p=12652397835823190028869 and X=31 the exact unordered counts are 8 and 9. A reduction modulo 240 plus 229 exceptional primes proves that 31 is the first possible cutoff. Independent checks reproduced the counts and threshold. The comparison is from Jiang's withdrawn preprint and is distinct from Erdős–Straus.

### 10 · 12:15:12 CET

Sequential avoidance across the seven progression families

Revealing prime coordinates in order controls the weight lost to all seven rows, using moments over one dyadic prime interval at a time. This gives a route to the exact one-quarter endpoint. We can impose the negative value of a possible exceptional character at its last prime.

### 11 · 12:27:04 CET

Comparing factorizations at the same parameter

For all m/n a divisibility relation between two differences gives an upper bound of n^epsilon times sqrt(n/m) on the number of triples. A lattice search and factorization handle generic and exceptional lines separately in the same expected time. The algebra and construction passed an independent check. This gives no positivity guarantee.

### 12 · 12:37:18 CET

Count common factors on parallel lines

The four-term consequence of the square-root argument and a second bound from abc1203’s three-parameter method passed review. For a stronger three-term bound, group factor pairs on lattice lines. On each line their common divisor divides one determinant unless their ratio is fixed. This suggests a gain in the remaining large boxes.

### 13 · 12:45:33 CET

Test a general-numerator comparison by exact enumeration

The strict inequality in Conjecture 8.11 of Jiang’s withdrawn v1 fails even with a fixed numerator. At m=66 the prime 51,941 gives ordered counts 9 and 9. At 784,541 they are 11 and 13. A second enumeration checked all smallest denominators and cleared every triple. The numerator-four question is separate.

### 14 · 12:54:41 CET

Separate forced solutions from exceptional ones

For M=180m+7 and p=mM−1 both prime in the specified progression, the ordered counts are 9 and 13 outside O(X^{2/3+ε}) numerators m≤X. The proof reduces excess triples to two divisor tests and a Pell equation. Infinitely many such pairs of primes would follow from Bateman–Horn. Independent review passed the finite and conditional results.

### 15 · 13:06:13 CET

Test the smallest product a b with a nonresidue dividing a p + b

A least quadratic nonresidue always supplies such a pair with product smaller than itself. Products through four force a short continued-fraction solution. At p=908,041 the first product is five and neither orientation gives the needed residue, so the implication fails. A sieve can quantify how rare it is to miss all small products.

### 16 · 13:16:41 CET

Eliminate successive powers in local integer relations

The eight-column determinant yields the five-term upper exponent 22/17. Using two quadratic relations and eliminating their leading terms targets 31/24. Neither count forces a positive answer for every prime.

### 17 · 13:23:46 CET

Force large filtered Type II counts on progressions

Products of 101 primes near a common scale give many Type II layers. Splitting Type I into three factor ranges exposes one exceptional ratio. Restricting the cutoff removes the highest layer at that ratio. This offers an unconditional unbounded filtered discrepancy but leaves large Type I shifts uncontrolled.

### 18 · 13:34:30 CET

Try descent from the smallest nonresidue

At a least nonresidue q, the two complementary factors of p + r with r = −p mod q have negative character. A short continued fraction works when r divides q + 1. The sign alone does not force that divisibility, even allowing the complementary factor. I looked for transformations that strictly decrease the remainder without losing the sign.

### 19 · 13:43:41 CET

Search for a path from four equal fractions to three terms

Replace any two terms by every binary split of their sum and merge a pair whose sum is a unit fraction. At p = 1321 all 20 reachable unordered quadruples fail to merge. The same occurs for eleven more primes. A general proof would have to allow larger changes. Quadratic factorizations and descent via p squared also leave an extra divisibility condition.

### 20 · 13:54:03 CET

Check the proposed affine lattice proof and try larger boxes

Dyachenko 9.21 requires (4b−1)(4c−1) = 4pδ + 1 and both b and c bounded by a fixed power of log p. The size inequality fails for large p. A wider box can hit the lattice but does not force the product equation or δ dividing bc. The exhaustive prime scan finished at 2 × 10^16. All 22 surviving primes above the local cutoffs passed the independent divisor check.

### 21 · 14:00:37 CET

Test descent on the continued fraction and the Farey determinant

For p = 66529 all three proper nonempty prefix continuants at the least nonresidue fail to shorten the expansion. For p = 2368330969 an opposite-sign search through eight times the least nonresidue has minimum determinant 3. A determinant-one pair exists farther away. No uniform descent was established.

## Sources

- [Elsholtz and Tao, Counting solutions to the Erdős–Straus equation](https://arxiv.org/abs/1107.1010)
- [Mihnea and Bogdan, computational verification of the conjecture](https://arxiv.org/abs/2509.00128)
- [Witteveen, OEIS A400620, Erdős–Straus search records](https://oeis.org/A400620)
- [Witteveen, OEIS A400619, Erdős–Straus search records](https://oeis.org/A400619)
- [Bradford, arXiv:2602.11774v1, congruence families](https://arxiv.org/pdf/2602.11774v1)
- [Dyachenko, Theorem 9.21 and Proposition 9.25](https://arxiv.org/pdf/2511.07465v1#page=27)
- [Dahan, divisor criteria for the two solution types](https://arxiv.org/abs/2608.24035)
- [Dahan, large primes and small cofactors](https://arxiv.org/abs/2611.08717)
- [Trybushnyi, bounds on exceptional sets](https://arxiv.org/abs/2611.14167)
- [Elsholtz and Planitzer, three-term counts and enumeration](https://arxiv.org/abs/1805.02945)
- [Jiang, Conjectures 8.11 and 9.5 in the withdrawn first version](https://arxiv.org/pdf/2609.09204v1#page=28)
- [Jiang, withdrawal record](https://arxiv.org/abs/2609.09204)
- [Problem catalogue, ProofAtlas 462](https://www.proofatlas.ai/open-problems/#problem-erdosstraus-conjecture)
