[Session report](README.md) · [Problem 002](../../problems/002.md) · [PDF](report.pdf)

# The Erdős–Straus equation

For every integer $n\ge2$ we want positive integers $x,y,z$ with

$$
\frac4n=\frac1x+\frac1y+\frac1z.
$$

Repeated denominators are allowed. Multiplying the three denominators by $n/p$ extends any solution for a prime $p\mid n$ to $n$. An odd prime $p$ must divide at least one denominator by the cleared equation. It cannot divide all three, since three unit fractions sum to at most three after cancelling $p$. We use **Type I** for exactly one multiple of $p$ and **Type II** for exactly two.

**Outcome · Open.** We found no proof or counterexample for the full conjecture. The unproved step is to force even one representation at an arbitrary prime left over from the elementary congruences. The estimates, finite checks and counterexamples to other statements below document why the attempted approaches stopped short. They are project results. We make no claim of external acceptance, mathematical priority or Lean verification for this session.

| Question | What the session established |
| --- | --- |
| Can we force a solution at one arbitrary prime? | The [two searches](moments.md) reach both types at almost all primes, with a quantitative exceptional set. [All seven polynomial families](seven.md) can miss the same prime when the search modulus is limited. |
| Can the number of solutions be bounded efficiently? | The [three-term upper bound](pointwise.md) saves a power for fixed numerators and gives an exact listing algorithm. [Lattice lines](lines.md) give a second algorithm. |
| How close to $p/4$ can we start? | The [record search](scan.md) measures the **first success**. A separate [probability theorem](shift-window.md) locates the **first failure**, even when earlier shifts succeed. |
| Do proposed comparisons always hold? | A [filtered comparison at numerator four](filtered.md) and a [total-count comparison for general numerators](general.md) both fail. The unfiltered numerator-four comparison remains separate. |

## Baseline and sources

The [four elementary formulas](../../proofs/002.md) reduce the search to primes $p\equiv1\bmod12$. The additional class $p\equiv5\bmod8$ has denominators $(p+3)/4$, $p(p+3)/8$, $p(p+3)/4$, so it suffices to treat $p\equiv1\bmod24$. [Mihnea and Bogdan](https://arxiv.org/abs/2509.00128) report a finite verification up to $10^{18}$. We did not repeat it.

[Bradford, arXiv:2602.11774v1](https://arxiv.org/pdf/2602.11774v1) gives explicit families. The text ends on p. 4 after identifying coverage as a remaining requirement and listing four small primes. We found no proof there of coverage for every prime. [Dahan](https://arxiv.org/abs/2608.24035) gives broader divisor criteria. The November preprints by [Dahan](https://arxiv.org/abs/2611.08717) and [Trybushnyi](https://arxiv.org/abs/2611.14167) study bounds on the **number** of exceptions. The latter gives an upper bound of order $N\exp(-c(\log N)^{3/4})$ for fixed numerator four. That quantity tends to infinity.

## The two searches

A useful common test is $f\mid ap+c$. Type I uses $f\equiv-p\bmod 4ac$ and Type II uses $f\equiv-1\bmod 4ac$. These tests are in prior work. We tried to get a uniform lower bound by writing $f=\ell q$ with $\ell$ a large prime. The [moment argument](moments.md) gives simultaneous lower bounds outside a small exceptional set. It does not force even one hit at an arbitrary prime.

For a direct finite test at $p\equiv1\bmod24$, put $x=(p+c)/4$ for $0<c<p$ and $c\equiv3\bmod4$. Completing this denominator is equivalent to finding $d\mid x^2$ with $4d\equiv-1\bmod c$ or $d\equiv-x\bmod c$. The [factorization](scan.md) gives both directions. The choice of $x$ here is a search restriction. For the unrestricted problem one can test $p/4<x\le3p/4$ as a smallest denominator and use $(cy-px)(cz-px)=(px)^2$ directly.

## What happens at a difficult prime?

The [least-shift scan](scan.md) tests every smaller choice of first denominator when it reports a record. It found a solution with shift at most $155$ for every prime through $2\cdot10^{16}$. At $p=172\,538\,390\,619\,841$ the first successful shift is $155$. This rules out a fixed cutoff through $151$ as a universal search strategy. The enumeration uses exact integer arithmetic. It provides no bound uniform in $p$.

## Direct searches for a full proof

* **Test a claimed existence argument.** A proposed [proof in issue 3952](https://github.com/google-deepmind/formal-conjectures/issues/3952) links a [source file](https://github.com/Suro-One/auro-zera_Erdos-Straus_proof/blob/main/auro-zera-proof.lean) whose introduction identifies the outstanding divisor-existence assumption. We examined its mathematical premise. In [Dyachenko, Theorem 9.21, pp. 27–29](https://arxiv.org/pdf/2511.07465v1#page=27), the simultaneous conditions include $(4b-1)(4c-1)=4P\delta+1$, $\delta\ge1$ and $b,c\le(\log P)^{A_0}$ for fixed $A_0$. These cannot hold for large $P$ because $16(\log P)^{2A_0}<4P$. Moreover the [earlier audit by chasebryan, §2](https://github.com/chasebryan/centl/blob/main/research/erdos-straus/PRIOR-ART-AUDIT-2026-08-15.md) supplies a counterexample to Proposition 9.25. For $g=2$ and $b'=c'=1$, the diagonal step is one. The only integer point in $[0,1)\times[1,2)$ is $(0,1)$, outside $u+v\equiv0\bmod2$. Enlarging the box can fix this linear condition. It leaves the product equation and $\delta\mid bc$ to be proved.
* **Reduce a quadratic form.** A relation $AC-p=4x^2$ with $4x\mid A+1$ gives $A=4hx-1$ and $A\mid p+4x^2$, hence a Type II witness. A representation by a positive binary quadratic form alone gives no such divisibility. For $p=97$ the subfamily $p=4ab-e$, $a\le b$, $e\mid a+b$ already fails. The inequality $4a^2-2a\le97$ leaves $a=1,2,3,4,5$. For a given $a$ some $4ah-1$ with $h=(a+b)/e$ would have to divide $97+4a^2$. The five values are $101,113,133,161,197$. Direct divisor inspection rules out every case.
* **Use more of a continued fraction.** For the negative continuant of the quotient $p/q$, cut at a coefficient $4k$. Write $L,R$ for the determinants of the tridiagonal blocks on the left and right with those coefficients on the diagonal and ones next to it. Removing the entry adjacent to $4k$ gives the respective shorter determinants $L',R'$. For nonempty sides, expansion gives $p=4kLR-L'R-LR'$, hence $4/p=1/(kLR)+L'/(kpL)+R'/(kpR)$. The last two fractions would be unit fractions if $L',R'$ both divided $k$. The three-coefficient case has $L'=R'=1$. The argument using the least nonresidue supplies neither the coefficient nor these divisibilities in a longer expansion.
* **Try to shorten at the first nonresidue.** At $p=66\,529$ the least nonresidue is $13$, with ceiling continued fraction $p/13=[5118,3,3,2]$. The three proper nonempty prefix continuants are $5118,15353,40941$. They are nonresidues. Using them as denominators gives lengths $4,5,4$. Their negatives modulo $p$ give lengths $1035,2562,5119$. Multiplication by three works here because $39$ is short. The [exact search](descent.py) also tries both signs of $qi/j\bmod p$ for least nonresidue $q$ and positive coprime $i,j$ with $(ij/p)=1$. At $p=8\,803\,369$ the first success needs $\max(i,j)=110$, exceeding $q=41$. This blocks a restriction to multipliers below $q$. We have no proof that an unrestricted search will succeed at every prime.
* **Try a determinant-one descent.** For $1\le a,b<p$ of opposite quadratic characters, write $g$ for the least nonnegative residue of $1/a+1/b\bmod p$. Put $h=(gab-a-b)/p$. In the Farey approach one wants $h=1$, which gives $p=gab-a-b$ and the short character test with endpoints $a,b$. For $g\ge2$ order the endpoints to apply the [short character test](short.md). The degenerate case $gb-1=1$ is impossible with opposite signs since $a(gb-1)=p+b$. If $g=1$, then $(a-1)(b-1)=p+1$ and $b\equiv a/(a-1)\bmod p$, so $a-1$ is a nonresidue divisor of $p+1$. It is itself short with remainder one. For $p=2\,368\,330\,969$ the least nonresidue is $17$. The [calculation](descent.py) gives a minimum $h=3$ throughout $1\le a<17$, $17\le b\le136$ with the required signs. It occurs at $(a,b,g)=(2,89,39\,915\,691)$. In contrast $(10,1151)$ gives $h=1$. An intermediate fraction in a Farey descent need not remain the neighbor of a fraction with denominator $p$. No step forcing $h$ down to one while retaining the signs was found.
* **Pass through a square.** A divisor identity at $p^2$ can give $c\mid pu+v$ and $uv\mid(p^2+c)/4$. To use the same pair in the Type II test at $p$ requires $4uv\mid c+1$, equivalently $4uv\mid p^2-1$ for these data. We could not force this extra condition. Varying the exponent to make $p^{2j}\equiv1\bmod4uv$ changes the denominator and the available pair.
* **Move among four-term sums.** Start at $(p,p,p,p)$, replace any pair by another pair with the same reciprocal sum and try to merge a pair to get three terms. For $p=1321$ all $20$ reachable sorted quadruples fail to merge. This is a finite obstruction to the proposed path. For example $4/1321$ itself has a solution as confirmed by the [independent scan](scan.md). The [graph search](pairs.py) uses the factorization $(fu-t)(fv-t)=t^2$ for the sum $f/t$ and visits all unordered splits, recording the depth. Its output distinguishes exhaustion from hitting a search limit.

## Other pointwise routes

We tried several ways to bypass averaging.

* **Reuse a neighboring decomposition.** At $p=2\,368\,330\,969$ no choice of triples for $4/(p-1)$ and $4/p$ has two denominators in common. The [neighboring-fraction argument](neighbor.md) treats the large-divisor cases algebraically and includes a density calculation. A separate [scaling test](scaling.md) fails at $214\,729$ even when the smaller input is chosen freely. Neither argument excludes changing more of the denominators.
* **Find a quadratic nonresidue first.** For the least product $ab$ with some nonresidue prime dividing $ap+b$, the [small-product criterion](nonresidue.md) gives a solution when the product is at most four. The minimizing pairs fail to supply the desired residue already at product five. A sieve shows that nonresidues in small linear forms occur very often. This still leaves the problem of obtaining the exact divisibility.
* **Use many shifts at once.** There are [arbitrarily long runs of failed shifts](consecutive-failures.md) at suitably chosen fixed offsets, with quantitative lower bounds on the number of primes. The offsets are part of the construction. This does not give failures starting at the first possible denominator.
* **Sum the pointwise upper bound over primes.** This loses too much relative to the logarithmic mean bounds. In the Type I parametrization $4acd=p+f$ with $f\mid 4a^2d+1$, fixing $a,d,f$ leaves a progression in $c$. When $ad$ is close to the size of $p$ that progression is too short to get a uniform logarithmic saving by Brun–Titchmarsh. A complementary-factor comparison controls individual counts but did not remove this difficulty.

## How many witnesses can we force?

* [Prime counts](moments.md) control the two types separately and give many solutions of both types simultaneously at almost all primes. [Composite counts](composite.md) use the pattern of valuations at each divisor prime to distinguish triples. The first-moment lower bound is of order $X(\log X)^9$.
* [Small shifts](shifts.md) count completions for every compatible denominator in a growing range, outside an exceptional set. [Large counts on progressions](prime-max.md) use a prescribed factorization of one shifted denominator and Harman's theorem.
* [Seven polynomial families](quarter.md) give an obstruction to covering primes by small moduli. For the two divisor searches, the [endpoint argument](endpoint.md) estimates the number of primes missed by all witnesses up to a common cost. These results concern the moduli of the certificates. They are distinct from the question of the smallest possible denominator in a solution.

## The number of representations of one fraction

The [pointwise argument](pointwise.md) starts with the relative greatest common divisors of three denominators. Two complementary factors have a product determined by a remaining common divisor. When two solutions share a parameter, their factor differences obey a divisibility condition. Counting those differences gives
$$
 f_3(m,n)\ll_\varepsilon n^\varepsilon\sqrt{n/m}.
$$
Here $f_k$ counts decompositions of $m/n$ into $k$ terms in nondecreasing denominator order. For fixed $m$ this improves the exponent $3/5$ in [Elsholtz–Planitzer](https://arxiv.org/abs/1805.02945) in both the bound and the expected time for exact enumeration. Their relative-gcd method is an essential input. The [line argument](lines.md) covers the remaining lattice by parallel lines and recovers the common divisor from a determinant. It gives the same global bound with a sharper estimate in some boxes.

[Short-interval determinants](determinant.md) give another gain when $m$ grows. We first tried successive differences of a reciprocal phase and a derivative bound. A stronger, elementary argument fits eight columns to points near the reciprocal graph. A nonzero integer determinant would be too small, so a polynomial relation holds, and its constant coefficients bound the possible divisors. [Lattice reduction](lattice-recovery.md) finds a relation before enumerating its solutions. [More than five terms](lift.md) gives the consequences for long sums. The [two-relation argument](two-relations.md) improves the reduced three-term bound for larger numerators to $O_\varepsilon(n^\varepsilon(1+n^{31/48}/m))$. There is a separate [review of the elimination and algorithm](count-review.md).

At numerator four the [Type II count](typeII.md) has upper bound $O_\varepsilon(p^{1/3+\varepsilon})$. A [tangent-line argument](tangent-lines.md) restricts the parameter ranges that might attain the square-root exponent for Type I. These bounds restrict the size of the set we are searching for. They permit that set to be empty.

## Successive denominators

The record computation measures the first **successful** shift $4x-p$. To understand why a general search is hard, we also studied the first **unsuccessful** shift among the admissible $c\ge3$. When $c<p$, completing $x=(p+c)/4$ reduces to finding divisors of $x^2$ in either of two residue classes modulo $c$.

* The [initial Fourier argument](shifts.md) gives an explicit range for equidistribution. The [threshold proof](shift-threshold.md) shows that the transition occurs at the power $\alpha=0.33399765\ldots$ of $\log X$. The [refined window](shift-window.md) locates the first failure for a random prime in $(X/2,X]$ to within constant factors in probability, including the power of $\log\log X$. It gives no bound valid at every prime.
* [Exact failure tests](shift-failures.md) treat small quotients of the group of units. At $p=18\,121$ and $c=51$ every single character misses a genuine failure. [Higher rank](rank-obstructions.md) shows that arbitrarily many simultaneous character coordinates can be necessary.
* At [prime squares](square.md) a reciprocity obstruction allows arbitrarily large least shifts. In particular a prime with the specified shift-three failure gives least shift $163$ at its square, contradicting a proposed bound of $159$. The statement that the least shift is unbounded here is for squares. A [construction at primes](conditional.md) prescribing a finite pattern uses Dickson's conjecture.

## Costs of congruence searches

There are three different cutoffs in the following results. Bounds on one cutoff cannot be transferred directly to another.

| Search restriction | Scope and supporting arguments |
| --- | --- |
| Modulus at most $B$ in a nonempty selection of the seven families | The [lower estimate](seven.md) and [upper estimate](seven-upper.md) bound the fraction of missed primes in the specified progression between two exponentials of $-(\log(2B))^3$ with different constants, for $\log(2B)\le b(\log X)^{1/4}$. The proof builds on [counting the rows](quarter.md), [successive exposure](distortion.md), [two divisor searches](endpoint.md) and [prime weights](prime-weight.md). |
| Bradford parameter $A\le K$ | The [two progressions](bradford.md) give a squared logarithm in the exponent through $\log(2K)\le b(\log X)^{1/3}$. The [finite test](obstruction.md) rules out Bradford's Type II branch alone at $8\,813\,281$ even with no cutoff. |
| Denominator of a short negative continued fraction | The [character equivalence](short.md) identifies precisely three elementary solution families. A search among nonsquares through $10^8$ misses $105$, which itself has a decomposition. [Bounds with least nonresidue eleven](short-depth.md) distinguish the size of the least nonresidue from that of the least short nonresidue. |

A [separate obstruction for finite lists](polynomial-obstruction.md) applies even to almost all nonsquare classes modulo a large prime. We imposed the residue one away from that prime, then reduced each polynomial family to a representation of a prime power. This leaves an infinite choice of parameters available, so the obstruction cannot prove that the original equation fails.

## A sharp counterexample about counting solutions

A [filtered comparison](filtered.md) proposed in §9.6 of a subsequently withdrawn preprint is false. At the prime $12\,652\,397\,835\,823\,190\,028\,869$ and cutoff $31$ there are **eight** Type I and **nine** Type II solutions under the two filters. We prove that every smaller cutoff works for every eligible prime. [Primality certificates](primality.json), a [witness verifier](filtered.py) and a [finite reduction](threshold.py) make this result reproducible with Python alone. It leaves the comparison of the unfiltered counts open.

The initial search tested small primes. We then selected congruences that suppress one count while making the other large at the last layer, and sieved for nine linear forms that were prime simultaneously. The proof uses the actual primes found. An [unconditional extension](discrepancy.md) makes the filtered ratio arbitrarily large in each eligible class modulo eight. A separate construction assuming Dickson's conjecture controls individual layers more precisely.

## Beyond the filtered comparison

The question for total counts in [§8.11 of the same version](https://arxiv.org/pdf/2609.09204v1#page=21) allows the numerator to vary. We searched for a prime $p=mM-1$ with $M$ prime to keep the counts from $x=M$ small. The [exact reversal](general.md) occurs at $m=66$, $p=784\,541$. The ordered-pair counts are 11 and 13. For $p=51\,941$ and the same numerator they tie at nine. Independently enumerating every possible smallest denominator confirms the counts.

We then held the shape $M=180m+7$ fixed. The excess solutions reduce to three small-parameter cases. Two give divisor tests and the third gives a Pell equation. This yields a quantitative bound on exceptional numerators. Infinitude of the corresponding prime pairs remains conditional on Bateman–Horn.

## Reproducibility and review

The [scan instructions](scan.md) distinguish the full C++ computation from the Python replay. For the other calculations, use Python 3.10 or later with assertions enabled in this directory. The programs use the standard library. The following command runs the small checks and the replay without repeating the two large sieves.

~~~sh
for check in checks/*.py factor-checks/*.py ./*.py
do
    case "$check" in
        ./replay.py) continue ;;
    esac
    python3 -B "$check" || exit 1
done
python3 -B replay.py records/*.txt
~~~

| Check | What was verified |
| --- | --- |
| [Prime moments](checks/moments.py) and [composite construction](checks/composite.py) | The conditional moments on 58,344 residues per type, 59,782 patterns and 5,885,880 tests of the congruence construction. |
| [Polynomial families](checks/rows.py) and [neighbor density](checks/density.py) | The case distinctions for small moduli and the finite bounds in the density calculation. |
| [Character tests](checks/characters.py) and [square tests](checks/square.py) | The group obstructions, finite sets of possible shifts and the nonresidue example. |
| [Triples](factor-checks/check.py), [rectangles](factor-checks/lattice.py) and [lines](factor-checks/lines.py) | Two algorithms were compared with an independent list of 67,679 triples from 8,418 reduced inputs. The searches agree on all 2,828 triples in the boxes requiring the lattice methods. |
| [Quotients](factor-checks/quotients.py), [determinants](factor-checks/verify.py) and [lattice reduction](factor-checks/lll.py) | The reductions with common factors, exact determinant identities and two examples of recovery with 14 columns. |
| [Filtered counts](filtered.py), [first cutoff](threshold.py) and [general numerator](general.py) | Exact primality and divisor checks, a finite comparison over classes and exceptional primes, and enumeration by smallest denominator. |
| [Four terms](pairs.py) and [descent](descent.py) | Exhaustion of the component at $1321$ and explicit failures of the proposed shortening rules. |

Reviewers checked the argument for the moment estimates, the progression and shift constructions, the two sides of the seven-family bound, the counting algorithms and the auxiliary comparisons. Revisions included the range in the Möbius inversion, the distinction between reduced and unreduced fractions and the condition $m\le kn$ in the listing times. Numerical tests check specified instances and algebraic steps. The arguments in the linked notes carry the general claims. No proof of the main conjecture was available to certify.

## The remaining gap

What is missing is one witness for **each** prime left by the elementary formulas. The exceptional-set bounds still allow infinitely many exceptions. Conversely the examples of failed searches all have solutions by other means. A natural next test is to start with a nonresidue prime factor of $ap+b$ and vary the coprime pair until the same form has a divisor $-1$ or $-p$ modulo $4ab$. Any argument of this kind must allow a change of pair at the example in the [small-product test](nonresidue.md). We have no descent argument guaranteeing termination.
