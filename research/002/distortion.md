[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Distortion estimates for the seven congruence families

This argument applies the covering-systems distortion method of [Hough](https://annals.math.princeton.edu/2015/181-1/p06) and [Balister, Bollobás, Morris, Sahasrabudhe and Tiba](https://arxiv.org/abs/2211.01417) to the seven unit-class families of [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010). It yields uniform estimates when the permitted residues at each new prime depend on all earlier choices.

## Input and notation

Let $\mathcal W_m$ consist of the forbidden unit classes modulo $m$ and put $\rho(m)=|\mathcal W_m|$. We need only the following two properties of the seven families, established in Section 1 of *Large moduli are necessary in all seven Erdős–Straus congruence families*.

1. No class in $\mathcal W_m$ is a square unit.
2. For all fixed nonnegative integers $a,j$,
$$
 \sum_{m\le U}\frac{\tau(m)^a\rho(m)^j}{m}
 \ll_{a,j}(\log(2U))^{C_{a,j}}.
 \tag{1}
$$
Here $\tau$ is the divisor function. The case $j=0$ uses ordinary divisor moments.

Write $P^+(m)$ for the largest prime divisor, with $P^+(1)=1$. We will use the smooth version of (1). For $R\ge3$,
$$
 \sum_{P^+(m)\le R}\frac{\tau(m)^a\rho(m)^j}{m}
 \ll_{a,j}(\log(2R))^{C'_{a,j}}.
 \tag{2}
$$
For $m\le\exp((\log(2R))^2)$ this follows from (1). For larger $m$ split into intervals $e^v<m\le e^{2v}$ starting at $v=(\log(2R))^2$ and doubling $v$. By inserting $(m/e^v)^{1/\log(2R)}$ the harmonic sum over smooth integers in such an interval is at most
$$
 e^{-v/\log(2R)}\prod_{\ell\le R\ {\rm prime}}
 (1-\ell^{-1+1/\log(2R)})^{-1}
 \ll e^{-v/\log(2R)}(\log(2R))^C.
$$
The last estimate follows from Mertens' estimate since $\ell^{1/\log(2R)}\le e$. Cauchy–Schwarz and (1) with doubled exponents give a summable bound for the tail.

Fix $0\le\theta<1$ and a constant $C_0\ge 1$. For any fixed $C\ge2$ write $w(\ell)=C(\log(2\ell))^\theta$ at primes and $W(m)=\prod_{\ell\mid m}w(\ell)$. We have
$$
 \sum_{P^+(m)\le R}\frac{W(m)\tau(m)^a\rho(m)^j}{m}
 \le R^{o(1)}.
 \tag{3}
$$
For $\theta=0$ this is bounded by a fixed power of $\log(2R)$ since $W(m)\le\tau(m)^{O_C(1)}$. Otherwise apply Hölder with a fixed $b>1$ such that $b\theta<1$. The sum of $W(m)^b/m$ over the smooth integers is bounded by
$$
 \prod_{\ell\le R\ {\rm prime}}\left(1+\frac{w(\ell)^b}{\ell-1}\right)
 \le \exp\!\big(O((\log(2R))^{b\theta}\log\log(3R))\big)=R^{o(1)}.
$$
The conjugate factor follows from (2) with the powers rounded up.

## The construction

Fix a positive integer $m_0$, for instance $840$. Work modulo any finite common multiple $P$ of $m_0$ and all the moduli being tested. We may include additional prime powers in $P$. The unrestricted reference measure is uniform on the units modulo $P$. We expose the prime-power coordinates in increasing order of the prime.

At primes $\ell\le y$ choose uniformly among square units, subject also to residue $1$ modulo the part of $m_0$ there. Take $y$ sufficiently large in terms of $m_0,C_0,\theta$ and (1). This stage has total mass one, and excludes every forbidden class supported on these primes alone.

At a prime $q>y$ let $z$ denote all the preceding coordinates. Choose any set of allowed units at $q^{v_q(P)}$ of relative size at least $1/(C_0(\log(2q))^\theta)$, possibly depending on $z$, with uniform law $\pi_{q,z}$ on the set. Define $\alpha_q(z)$ as the $\pi_{q,z}$-probability of hitting at least one forbidden class with $P^+(m)=q$. Let $\mu_{<q}$ be the subprobability measure before this step.

* If $\alpha_q(z)>q^{-1/4}$, discard the whole fiber above $z$.
* Otherwise retain its mass and use the law $\pi_{q,z}$ conditioned on avoiding all the new forbidden classes.

All estimates below are uniform in the finite problem and in the allowed sets. In particular, for any residue modulo $d$ with $d\mid P$ supported on earlier coordinates,
$$
 \mu_{<q}(z\equiv a\bmod d)\ll_{m_0}\frac{W(d)}d,
 \tag{4}
$$
where $C$ in $W$ is sufficiently large in terms of $C_0$. Indeed reduction of the uniform law on units is uniform, and the index of the square subgroup is at most four at each prime power. Conditioning at the fixed $m_0$ costs a bounded factor. At a large prime $\ell\mid d$ the pointwise cost over uniform unit probability is at most $C_0(\log(2\ell))^\theta/(1-\ell^{-1/4})$. Also $1/\varphi(\ell^a)\le2/\ell^a$. At primes absent from $d$, total conditional mass is at most one. Iteration proves (4) even for adaptive choices.

## Dyadic moments of the newly excluded mass

For every fixed integer $j\ge1$ we have
$$
 \sum_{Q\le q<2Q,\ q>y}\int\alpha_q^j\,d\mu_{<q}
 \le Q^{1-j+o(1)}.
 \tag{5}
$$
For $\theta=0$ the right side is $O_j(Q^{1-j}(\log(2Q))^{C_j})$. Primes absent from $P$ give zero.

To prove this, bound each $\alpha_q$ by the sum of its individual class probabilities. A compatible class modulo $sq^e$ with $P^+(s)<q$ has conditional probability at most $w(q)/q^e$. In the expansion of the $j$th power, simultaneous compatibility of the earlier residues specifies at most one class modulo the least common multiple of the $s$'s. Apply (4) to that modulus and allow all its multiples supported on primes below $q$. This gives
$$
 \int\alpha_q^j\,d\mu_{<q}
 \ll_{m_0} w(q)^j
 \sum_{P^+(d)<q}\frac{W(d)}d
 \left(\sum_{s\mid d}\sum_{e\ge1}\frac{\rho(sq^e)}{q^e}\right)^j.
$$
By Hölder the power in parentheses is at most
$$
 \left(\frac{\tau(d)}{q-1}\right)^{j-1}
 \sum_{s\mid d}\sum_{e\ge1}\frac{\rho(sq^e)^j}{q^e}.
$$
Write $d=su$ and use submultiplicativity of $W$ and $\tau$. The sum over $u$ contributes $Q^{o(1)}$ by (3). For $Q\le q<2Q$ the result is at most
$$
 Q^{1-j+o(1)}
 \sum_{P^+(n)=q}\frac{W(n)\tau(n)^{j-1}\rho(n)^j}{n},
$$
using $n=sq^e$. Distinct largest primes give disjoint sums. Another application of (3) proves (5), with only logarithmic powers when $\theta=0$.

By (5) with $j=2$ the mass discarded over $Q\le q<2Q$ is at most $Q^{-1/2+o(1)}$ by Markov's inequality. Summing dyadically from $y$ shows that the final measure has mass at least $1-y^{-1/2+o(1)}$. Using $j=3$ instead gives the stronger total loss $y^{-5/4+o(1)}$.

## A sharper pointwise comparison for one adaptive sign

Suppose $\theta=0$ and all large prime laws are uniform on the entire unit group, except possibly one specified prime at which we allow a set of relative size at least $1/2$ depending on the prefix. Then the argument for (4) gives
$$
 \mu_{<q}(z\equiv a\bmod d)\ll_{m_0,y}
 \frac1{\varphi(d)}
 \prod_{\ell\mid d,\ \ell>y}(1-\ell^{-1/4})^{-1}.
 \tag{6}
$$
Only a fixed number of small coordinates are restricted, and the possible extra factor of two occurs once. The identical bound holds for a new class before conditioning at $q$, with its full modulus $d$ on the right, by using its $\pi_{q,z}$-probability at $q$. Hence
$$
 \sum_{q>y}\int\alpha_q\,d\mu_{<q}
 \ll_{m_0,y} \sum_{m\mid P}\frac{\rho(m)}m
 \prod_{\ell\mid m}(1+C_1\ell^{-1/4})
 \tag{7}
$$
where one may restrict the last sum to tested moduli and $C_1$ is absolute. Here $y$ is a sufficiently large **fixed** constant.

## Prescribing local data

For every fixed $m_0$ and $0\le\theta<1$ the following assertions hold.

* At each of any finite collection of prime powers $q^a$ with all underlying primes $q$ sufficiently large and distinct, choose arbitrary unit subsets of relative size at least $(\log(2q))^{-\theta}$. Any finite list of the seven families' classes misses infinitely many primes $p\equiv1\pmod{m_0}$ meeting all these prescriptions. In particular, taking $\theta>0$ permits arbitrary quadratic residue or nonresidue signs simultaneously at all sufficiently large primes in the finite collection.
* For every sufficiently large prime $q$, all but $O_{\varepsilon,m_0,\theta}(q^\varepsilon)$ classes in $(\mathbb Z/q\mathbb Z)^\times$ can even be prescribed **exactly** at $q$, together with any such prescriptions at larger primes, while imposing square units at all smaller primes to any finite powers. The exceptional set can be chosen independently of the finite list and of the later prescriptions.

For the first assertion the final measure has positive mass. The Chinese remainder theorem yields a primitive progression entirely avoiding the list and meeting the prescriptions, and Dirichlet's theorem supplies infinitely many primes.

For the second, take $y=q-1$, include $q$ in $P$ and start the step at $q$ with the unrestricted unit law. By (5) on the dyadic range beginning at $q$, for each fixed $j$,
$$
 \int\alpha_q\,d\mu_{<q}\le
 \left(\int\alpha_q^j\,d\mu_{<q}\right)^{1/j}\le q^{-1+1/j+o(1)}.
$$
At this step the initial marginal at $q$ is uniform. Passing to the conditioned measure can decrease the mass of any set of residue classes at $q$ by at most the displayed expected excluded fraction plus the total mass of discarded fibers. This follows by first removing the forbidden pairs and then increasing the remaining weights in each retained fiber. Later steps only discard or preserve earlier marginal mass. Thus all classes modulo $q$ absent from the final measure together have initial mass at most
$$
 q^{-1+1/j+o(1)}+q^{-5/4+o(1)}.
$$
Taking $j>2/\varepsilon$ proves the count for a fixed finite problem.

For uniformity, if a class modulo $q$ ever fails, choose one finite witness to its failure. Combine the finitely many witnesses by taking the union of their forbidden lists, enlarging the coordinate powers and lifting the specified sets. At a later prime choose the allowed set from the witness for the already exposed class modulo $q$, taking the full unit group when unspecified. These adaptive sets have the same size bound. Every failing class is absent from this single combined problem, so the count just proved bounds them all.

By the polynomial classification in Elsholtz and Tao, Proposition 1.9, the two statements also apply to any finite list of polynomial formulas in $p$, as in *Finite lists of formulas on nonsquare progressions*. They bound what finite congruence arguments can force. They provide no integer avoiding the infinite family.
