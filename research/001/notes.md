[Session report](README.md) · [Problem 001](../../problems/001.md) · [PDF](report.pdf) · [Five-term literature review](priority.md)

# Where a uniform gap would have to come from

Let $P(X)=a\prod_i(X-\alpha_i)$ be a nonzero integer polynomial of degree $d$. Write

$$
M(P)=|a|\prod_i\max(1,|\alpha_i|),\qquad h(P)=\log M(P).
$$

The target is a fixed $\delta>0$ with $h(P)\ge\delta$ whenever $h(P)>0$. The constant must work as the degree goes to infinity. A uniform separation of the largest root from one on the scale $1/d$ would give only $h(P)\gg 1/d$ by itself.

## Which cases matter?

Multiplicativity reduces the problem to irreducible factors. A leading or nonzero constant coefficient of modulus at least two already gives $M\ge2$. Remove powers of $X$ and cyclotomic factors. [Smyth's theorem](https://arxiv.org/abs/math/0701397) gives a positive absolute gap for nonreciprocal irreducibles, so the difficult case consists of monic reciprocal units. A Salem polynomial, with a single real root $\lambda>1$, its inverse and all other roots on the circle, has $M=\lambda$. Even this special case needs a uniform bound.

[Dimitrov's house theorem](https://arxiv.org/abs/1912.12545) and the [hedgehog analysis of van Ittersum, Ringeling and Zudilin](https://arxiv.org/abs/2105.14837) motivated looking at how the excess over the unit circle is distributed. The analytic capacity condition alone allows a small number of spines to carry the excess. [Recent congruence bounds](https://arxiv.org/abs/2610.33631) impose hypotheses on coefficients. The [high-degree search](https://arxiv.org/abs/2610.30277) supplies test data. None of these steps furnishes the required bound for unrestricted reciprocal units.

## Results from this session

**The unrestricted problem remains open.** We found no proof of a universal gap and no family of nontrivial integer examples tending to measure one. The proofs below are research notes with internal checks. They have no external review or Lean certificate, and we have not established priority. Each claim should be read with the hypotheses in its linked argument.

| Question | What the argument gives | What it leaves open |
| --- | --- | --- |
| How small can the measure of a polynomial with at most five nonzero terms be? | [The exact minimum above one is Lehmer's number](five.md). In fact any other measure above one in this class exceeds 1.19. | No bound on the term count of a general small-measure polynomial. |
| Where can distinct values from at most six terms first accumulate? | [The first limit is the two-variable Boyd measure](limits.md), about 1.25543. | [The finite search](six.md) does not cover all six-term inputs below the analytic cutoff. An isolated smaller value would escape an accumulation-point argument. |
| What if the measure tends to one? | [The boundary log variance must grow at least as fast as $1/h$](variance.md). [One large root forces a further logarithmic factor](large-root.md). | The needed upper bound on this variance is absent, including after correction by cyclotomic factors. |
| Can radial dispersion prove a gap? | [For an algebraic unit of degree $d$ that is not a root of unity](geometry/slits.md), the sum of squared log radii is at least $1/(10d)$. This addresses a related height question for powers at least two. | A few exceptional conjugates can carry that sum. Lehmer needs control of the sum of absolute log radii. |
| Can one certify a gap from a reduction modulo a prime? | [A sparse modular relation sharing enough of the reduction](modular.md) suffices at comparable degree. | The reduction need not have an evident sparse relation. |
| Can a finite integer test replace estimating the roots? | [An equivalent resultant test](cyclic.md) uses at most a constant times the degree many indices. | Proving the existence of the constant is still necessary. |

### 1. The sparse cases

A five-term polynomial already realizes the famous degree-ten example. Multiplying $L$ by $X^2-X+1$ gives $X^{12}-X^7-X^6-X^5+1$. The [five-term proof](five.md) uses a coefficient bound, symmetry and a two-angle integral to reduce *all degrees* to finitely many exact inequalities. Its most delicate oscillatory estimate comes from the [signed Boyd family](boyd.md). There we also encounter the degree-18 polynomial $H$ of measure approximately 1.18837. The same calculation works for [arbitrary integer central coefficients in additive triples](centers.md).

For six terms, [two-dimensional tori](phase.md) account for the possible limits when the normalized outer frequency goes to infinity. A [finite integral certificate](integrals.md) bounds the remaining small relations. The final step of [the proof](limits.md) rules out a sequence merely repeating the same algebraic measure. It uses a missing arc for exterior roots and the discriminant of a Galois orbit. The finite reduction in that proof rules out normalized outer frequency at least 1,250,000 for a six-term measure in $(1,1.19]$. Our [exact searches](six.md) classified 8,788,808 signed tuples through frequency 200 and 45,668,880 further tuples through frequency 92 for the remaining admissible coefficient magnitudes. Most of the finite range remains untested.

The [multiplier table and verification](lifts.md) connect the two published datasets below to genuinely sparse examples. Multiplying by cyclotomic factors preserves the measure. For each of the 996 rows through degree 2,000 we found an exact representation with at most seven terms. This success on selected data does not turn the reduction into a theorem for every polynomial.

### 2. Boundary logarithms and angular distribution

The log modulus on the unit circle records information that the product of exterior roots alone discards. Write $g=\log|P|-h$ and allow the multiplication or division of $P$ by finite cyclotomic products. Integrals use probability measure. The files are arranged here in an order suitable for checking the proofs.

1. [Formal logarithms](moments.md) separate an analytic part from a Blaschke product and express integer Taylor data in Euler factors. This first proof gives a variance estimate with logarithmic losses.
2. [The stronger variance estimate](variance.md) uses an integer-valued function on a finite cyclic group and a Hilbert matrix on each pair of residue classes. It removes those losses. It gives $h\gg s^{-2}$ for $s$ terms and $h\gg1/(s\log(2s))$ at coefficient height one.
3. [Boundary moments](lp.md), the [finite Fourier lemma](bounds/hardy.md) and the [truncated second moment](bounds/truncated.md) treat reduced rational pairs and give a uniform estimate for powers between one and two. [Stability and angular counting](salem/angular-variance.md) transfer it to the discrepancy of projected arguments. [Angular sign changes](salem/angular-gap.md) and [signs on the degree grid](salem/grid-short.md) give more restrictive tests.
4. Starting from [one exterior root](one-root.md), we tried [fixed root counts](endpoint.md) and [growing counts](salem/growing-count.md). The [large-root argument](large-root.md) gains a factor of $\log(1/h)$ in the variance if one log radius carries a fixed fraction of $h$. Further variants treat [separated angles with controlled fourth moments](geometry/dispersion.md) and [angles near a progression](geometry/progression.md). A [combined estimate](mixed-angles.md) allows both complexity parameters to vary. None of these hypotheses is automatic.
5. [Arithmetic subsequences of Fourier coefficients](decimation.md) must carry energy simultaneously. A [quadratic phase test](salem/decimation-test.md) shows why the resulting inequalities alone cannot rule out small $h$. That example does not have the full arithmetic constraints of a polynomial logarithm.

### 3. The first absolute moment and common factors

We obtained a necessary bound $\log(1/h)\le12\int |g|+O(1)$ for $0<h<1/4$. The degree and number of exterior roots are unrestricted. A uniform upper bound on the integral after *some* choice of cyclotomic corrections would suffice. We could not construct it.

* We tried [analytic prefixes](salem/analytic-prefix.md) and [periodic initial data](salem/periodic-prefix.md). The [sparse quotient lemma](bounds/sparse-ratio.md) and an [alternative compactness proof](geometry/ultraproduct.md) give a more general approach to integer Taylor series.
* The [box construction](cover.md) controls the number of generators of a quotient. [Sylvester minors](bounds/sylvester.md) bound extra cancellation when changing tori. [Compression to a single variable](compression.md) then gives the estimate with 18 in place of 12. A [restriction bound from a shifted resultant](geometry/transfer.md) and [shorter integer coefficients](geometry/short.md) give the constant 12. See also the [bound on relations forced by new common factors](geometry/gcd.md).
* In particular, if $P$ is monic irreducible of log measure $0<h<1/4$, with $|P(0)|=1$, every integer polynomial $Q$ not divisible by $P$ satisfies $\int\log^+|Q/P|\ge\log(1/h)/24-O(1)$. This permits any degree of $Q$. Finding a single such $Q$ per input with an absolute upper bound would suffice.

### 4. Congruences, coefficients and blocks

The [short modular multiple test](salem/congruence.md) gives explicit bounds, including one for all equal inner residues of a reciprocal irreducible polynomial. The [modular common-factor argument](modular.md) uses powers of a sparse relation and rank estimates modulo a prime. [Small additive growth](salem/additive.md) improves the dependence on term count. A [sparse derivative example](salem/derivative.md) illustrates the information lost at primes dividing the degree.

The [rational factor estimate](bounds/factor.md) uses angular equidistribution to test a large coefficient. We extended it to [relations over abelian fields](relative.md) by averaging Gram matrices. Additional arguments treat [the full measure over an abelian field](abelian.md) and [the maximum over cyclotomic embeddings](bounds/cyclotomic-fields.md).

We tried clustering the exponents into groups to which separate circle variables can be assigned. See [the two-variable gap](salem/separated-blocks.md), [two widely separated blocks](bounds/salem-boyd.md), [bounded degree in the second variable](bounds/specialization.md), [arbitrary block positions](bounds/arbitrary-blocks.md) and [two-end compatibility](bounds/two-ends.md). Widely separated groups are a restrictive assumption. Overlapping or closely spaced blocks can still have many terms.

### 5. Radial growth, Salem numbers and unsuccessful routes

* [The radial square bound](geometry/slits.md) uses the integrality of a square root and the capacity contribution of individual slits. We also tested [two marked points](geometry/twopoint.md), [changing the cuts in the Salem case](salem/cut-obstruction.md) and [fractional-power substitutions](salem/lifted-cuts.md). The latter two describe obstructions to particular capacity arguments.
* [Smoothed angular energy](geometry/energy.md) and [a count of small cyclotomic norms](bounds/energy.md) use arithmetic products and discriminants. A [real-coefficient model](geometry/relaxation.md) satisfies many of the same resultant inequalities with exactly two roots off the circle. It illustrates the cost of dropping integrality.
* [Bounded traces](salem/salem-traces.md), [weighted power sums and interlacing](salem/effective-gap.md), [integer Taylor series with poles](salem/pole-gap.md) and the [quantitative weighted estimate](salem/weighted-quantitative.md) all require control of auxiliary coefficients. In one degree-30 example the minimum positive leading coefficient of an integral interlacer is two. A monic interlacer cannot always be assumed.
* [A test of a proposed expansion argument](expansion.md) exhibits a varying-base obstruction to controlling both digit size and starting index. Its limiting Salem number is larger than Lehmer's number. It tests a step that would need additional hypotheses and gives no disproof of the conjecture.
* [An exact search over 277,440 sums and differences of products](salem/balanced-results.md) found two cases strictly between 1 and 1.2. Both reduce to $L$ up to sign substitution and cyclotomic factors.

### How to check the computations

Run the following inside this session folder with Python 3.10 or later. Each proof specifies the reduction to its finite cases. The standard-library programs use integers and fractions. The larger checks use FLINT. An independent check here means another derivation or implementation within the project. Some checks use the same underlying arithmetic library.

| Scope | Primary calculation | Cross-check |
| --- | --- | --- |
| Boyd family and center | [boyd.py](boyd.py) and [centers.py](centers.py) | [Arb enclosures for the Boyd family](geometry/check_boyd.py) |
| Five terms | [five.py](five.py) on 661,788 tuples | [Cubic powering](geometry/check_bigger.py) on 654,432 and [Arb enclosures](geometry/arb_penta.py) on 7,356 |
| Two-dimensional integrals | [limits.py](limits.py) and [weighted.py](weighted.py) on 2,820 bounds | [Independent enclosures](geometry/check_limits.py) and [Laurent expansions](bounds/zernike_check.py) |
| Six-term auxiliary inequality | [Rational interval check](moment_check.py) | [Sturm counts and direct coefficients](geometry/check_moment.py) |
| Six-term search | [Signed](six.py) and [other coefficients](mixed.py) | [Cubic test](deep.py) on the 329 difficult signed orbits and [a separate factor search](meet.py) |
| Salem tests | [Greedy expansion](expansion.py), [interlacing](salem/interlacer.py) and [degree 30](salem/no_monic.py) | [Chebyshev coordinates](bounds/chebcheck.py) for the degree-30 example |

```sh
python3 verify.py
python3 expansion.py
python3 boyd.py
python3 centers.py
python3 moment_check.py
python3 limits.py
python3 weighted.py
python3 bounds/zernike_check.py
python3 -m pip install python-flint==0.9.0 sympy==1.14.0
python3 five.py
python3 geometry/check_bigger.py
python3 geometry/arb_penta.py
python3 geometry/check_boyd.py
python3 geometry/check_limits.py
python3 geometry/check_moment.py
python3 deep.py
python3 meet.py
python3 salem/interlacer.py --max-r 12
python3 salem/no_monic.py
python3 bounds/chebcheck.py
```

The longer six-term runs and their precise cutoffs are documented [separately](six.md). The source data for the searches below are downloaded separately and verified by digest. No input database is copied into this repository.

## A finite integer test

Write $A_n(P)=|\operatorname{Res}(P,X^n-1)|$. On removing cyclotomic factors, each $A_n$ is a positive integer. The [finite-window argument](cyclic.md) shows that the original problem is equivalent to finding an absolute $C$ such that

$$
\max_{1\le n\le Cd} A_n(P)\ge 3^d
$$

for every positive-degree $P$ with $M(P)>1$ and no root of unity. The forward implication controls unusually small factors near roots of unity. The reverse implication follows immediately from $A_n\le 2^d M(P)^n$. A proof of the existence of $C$ would solve the problem. An arbitrarily extensive finite table cannot prove it without a reduction.

### Exact certificates for the first examples

Let

$$
L=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1.
$$

Put $T(t)=t^5+t^4-5t^3-5t^2+4t+3$. The identity $L(X)=X^5 T(X+1/X)$ reduces root isolation to a quintic. At $-2,-17/10,-1,0,1,2,3$ the signs of $T$ are $-,+,-,+,-,-,+$. The five sign changes account for the entire degree, giving four roots in $(-2,2)$ and one above two. Hence $L$ has exactly one root outside the unit circle. Substituting the two displayed rational endpoints directly in $L$ gives opposite signs, certifying

$$
1.1762808182599<M(L)<1.1762808182600.
$$

Define $D=X^{12}+X^{11}+X^{10}-X^8-X^7-X^6-X^5-X^4+X^2+X+1$. The first crossings are as follows.

| Input | Degree | Maximum before $n$ | Target $3^d$ | First $n$ | $A_n$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $L(X)$ | 10 | 29,929 | 59,049 | 48 | 178,929 |
| $L(-X)$ | 10 | 32,761 | 59,049 | 47 | 316,969 |
| $D(X)$ | 12 | 502,681 | 531,441 | 60 | 692,224 |
| $X^4 L(X)$ | 14 | 3,674,889 | 4,782,969 | 77 | 5,340,721 |

[The standard-library certificate](verify.py) uses the determinant of multiplication by $X^n-1$ on $\mathbb Z[X]/(P)$ and fraction-free elimination. It checks all possible root-of-unity orders through $2d^2$, since $\varphi(q)\ge\sqrt{q/2}$ by multiplying the prime-power inequalities. None of the four polynomials has a cyclotomic factor.

**Why the apparent cutoff of five fails.** Multiplication by $X^t$ keeps every $A_n$ and the measure fixed while increasing the target. For $X^tL$ we have $A_n\le 2^{10}M(L)^n$. Taking $t\to\infty$ in the test forces $C\ge\log(3)/\log M(L)$. The table already disproves $C=5$ for this broader formulation. It says nothing against the existence of a larger absolute constant.

### Reproducing the scans

The [Mossinghoff input](https://github.com/mossinghoff/Mahler-Measure-Database/blob/598fbc5ba96de6094a67e9a928a6f48f4055e02c/AllSmallMeasures_200.txt) contains 10,236 rows of small-measure polynomials through degree 200. Testing each row at $X$ and $-X$ gives 20,472 sign cases. Among these rows the unique maximum of the first crossing divided by degree is 5, attained by $D$ in the original sign on line 162. We obtained the same maximum using direct exact resultants and using reduction modulo the monic input first.

[The second input](https://arxiv.org/src/2610.30277v1/anc/mahler_dataset_d10_2000.csv) accompanies [Chervonyi, Gukov and Luong](https://arxiv.org/abs/2610.30277). It supplies one polynomial for every even degree from 10 through 2,000. For both signs on these rows the same unique maximum is attained by $D$ on line 3. The searches used 14,913 and 1,546 exact resultant evaluations respectively. The two lists overlap. Neither constitutes an exhaustive search in arbitrary degree.

Run from this directory. The small certificates require only Python. The larger scans use `python-flint==0.9.0`. Both input readers verify a SHA-256 digest, parse only degrees and coefficients and ignore the reported decimal measures.

```sh
python3 verify.py
python3 -m pip install python-flint==0.9.0
curl -fsSL https://raw.githubusercontent.com/mossinghoff/Mahler-Measure-Database/598fbc5ba96de6094a67e9a928a6f48f4055e02c/AllSmallMeasures_200.txt -o /tmp/measures-200.txt
curl -fsSL https://arxiv.org/src/2610.30277v1/anc/mahler_dataset_d10_2000.csv -o /tmp/measures-2000.csv
python3 resultants.py /tmp/measures-200.txt
python3 resultants.py /tmp/measures-2000.csv
```

[The search](resultants.py) maintains a record $r$. Any witness with $n<rd$ excludes a tie, so such a case needs no further work. Otherwise the program exhausts all smaller indices before finding the first crossing. The even indices have identical absolute resultants for both signs. The [second parser](samples.py) reads explicit polynomials without evaluating expressions as code. The scripts raise an error if no witness is found through $32d$.
