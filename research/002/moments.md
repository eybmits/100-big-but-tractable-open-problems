[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Many solutions of both types for almost all primes

We count triples up to permutation. For a prime $p$, let $F_1(p)$ and $F_2(p)$ count solutions of $4/p=1/x+1/y+1/z$ with exactly one and exactly two denominators divisible by $p$, respectively. Set $F(p)=\min(F_1(p),F_2(p))$. All logarithms are natural.

**Partial theorem.** There are absolute constants $b,c>0$ such that for all sufficiently large $X$,

$$
 \#\{p\le X:F(p)<b(\log X)^{3/4}\}
 \ \le X\exp(-c(\log X)^{3/4}).
 \tag{1}
$$

For every fixed $A>0$ there is $b_A>0$ such that

$$
 \#\{p\le X:F(p)<b_A(\log X)^3\}
 \ \ll_A X(\log X)^{-A}.
 \tag{2}
$$

In both displays $p$ runs over primes. Thus almost every prime admits at least a constant times $(\log p)^3$ different decompositions of **each** type. This does not imply the conjecture. Even the smaller exceptional-set bound in (1) goes to infinity.

## Relation to previous work

* [Elsholtz and Tao](https://arxiv.org/abs/1107.1010), Theorems 1.1 and 1.8 and Proposition 1.9, give mean bounds, density-one lower bounds and polynomial families. Their counts use ordering conventions that affect only constant factors here. For Type II the cubic logarithm in (2) matches the order of the average over primes.
* The two witness conditions below are standard. See [Dahan, Theorems 3.9 and 3.14](https://arxiv.org/abs/2608.24035). We build on the large-prime and small-cofactor conditioning in [Dahan, §7](https://arxiv.org/abs/2611.08717). [Trybushnyi](https://arxiv.org/abs/2611.14167) already obtains the exponent $3/4$ for the exceptional set of the equation, with a much more general range of numerators.
* The argument here keeps the two counts separate. We remove a bounded list of bad divisibility conditions, weight by a totient ratio, and subtract the **conditional** mean before transferring moments. This gives bounds for small positive counts too. We do not claim priority.

## 1. Witnesses and multiplicity

Let $Z$ be large, $t=\log Z$ and

$$
 U=Z^{1/20},\qquad V=Z^{1/16},\qquad Q=Z^{1/100}.
$$

Use positive integers $U<a,c\le V$ with $(a,c)=1$, and $1\le q\le Q$ with $(q,4ac)=1$. Here $(u,v)$ denotes the greatest common divisor. Put $m=4ac$. Let $\ell$ be a prime in $(Z^{9/10},Z]$ and $f=\ell q$. For $p>Z^2$ prime require

$$
 f\mid ap+c,\qquad
 \begin{cases}
 f\equiv-p\pmod m &\text{for Type I},\\
 f\equiv-1\pmod m &\text{for Type II}.
 \end{cases}
 \tag{3}
$$

Write $v=(ap+c)/f$. We have $v>\max(a,c)$ for sufficiently large $Z$, since $p/f>Z^{0.99}$, and $v<p$ since $a+c/p<f$.

**Type I.** Put $d=(p+f)/m$. Since $vf=ap+c$, we get $4acd v=p(a+v)+c$. The denominators

$$
 acd,\qquad vcd,\qquad avdp
$$

work by this identity, and $a,c,v,d$ all lie between $1$ and $p-1$. The smaller of the two denominators coprime to $p$ is $(p+f)/4$.

**Type II.** Put $d=(f+1)/m$. Now $4acd v=ap+c+v$ and the denominators are

$$
 cdv,\qquad acdp,\qquad avdp.
$$

Again $a,c,v,d<p$. The smaller multiple of $p$ is $p(f+1)/4$.

In each type the unordered triple therefore determines $f$. Since $q<\ell$, the largest prime divisor of $f$ is $\ell$. Distinct successful large primes in the same type give distinct solutions.

## 2. Selecting usable moduli

Use [Alford, Granville and Pomerance, Theorem 2.1](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf), with their $x=Z$, $A=3$, $\delta=1/20$ and relative error $1/10$. The paragraph preceding the theorem permits $A=3$. For large $Z$ this gives a set $\mathcal D$ of bounded cardinality, all of whose elements exceed $\log Z$. Discard each pair $a,c$ for which $m$ is a multiple of any $D\in\mathcal D$. For all remaining pairs and all units $r\bmod m$,

$$
 \frac{9y}{10\varphi(m)}
 \le \sum_{\substack{\ell\le y\\ \ell\equiv r\bmod m}}\log\ell
 \le \frac{11y}{10\varphi(m)}
 \qquad (Z^{9/10}\le y\le Z).
$$

Indeed $m\le4Z^{1/8}$ and the smaller upper limit on the modulus in that theorem is at least $Z^{9/10-1+1/3-1/20}=Z^{11/60}$. Subtract at consecutive endpoints of dyadic intervals $(y/2,y]$ in this range. Each full interval contributes $\asymp1/(t\varphi(m))$ to the sum of reciprocals. There are $\asymp t$ full intervals and the possible leftover interval is bounded using just its upper endpoint. Thus uniformly in $m,r$,

$$
 \sum_{\substack{Z^{9/10}<\ell\le Z\\\ell\equiv r\bmod m}}\frac1\ell
 \asymp \frac1{\varphi(m)}.
 \tag{4}
$$

The set $\mathcal D$ is used only for the proof. A search may try all pairs.

## 3. Supply of small parameters

Let $\mathcal T$ denote the triples $(a,c,q)$ satisfying the conditions in §1 and surviving §2. For an integer $n$ put

$$
 H(n)=\sum_{\substack{(a,c,q)\in\mathcal T\\ q\mid an+c}}\frac1{ac}.
$$

We claim $H(n)\ll t^3$ for all $n$, and $H(n)\gg t^3$ whenever $n$ is coprime to all primes up to $Q$.

For the upper bound, given $a,q$ the sum of $1/c$ in one progression modulo $q$ is at most $\log(V/U)/q+O(1/U)$. Sum with weight $1/a$ and use $Q=o(U)$.

For the lower bound fix an odd $q\le Q$ and take any complete dyadic boxes $A<a\le2A$, $C<c\le2C$ inside $(U,V]$. If $(n,q)=1$, the congruence $c\equiv-an\bmod q$ and $(a,q)=1$ imply $(c,q)=1$. Before discarding bad moduli, count pairs with $(a,c)=1$ by Möbius inversion. For $s\mid(a,c)$ only $(s,q)=1$ contribute. After division by $s$, the count of choices for $a/s$ coprime to $q$ is $A\varphi(q)/(sq)+O(\tau(q))$, where $\tau$ counts divisors. For each such choice there are $C/(sq)+O(1)$ choices for $c/s$. Summing with weight $\mu(s)$ for $s\le 2\min(A,C)$ gives

$$
 \frac{AC\varphi(q)}{q^2}\prod_{\ell\nmid q}(1-\ell^{-2})
 + O\big((A+C)\tau(q)\log(2V)\big).
 \tag{5}
$$

The product is over primes. The tail of the absolutely convergent main series is included in the error. This error is $o(AC\varphi(q)/q^2)$ uniformly, for example by $\tau(q)\le q$, $\varphi(q)\ge1$ and $Q^3\log(2V)=o(U)$.

For a discarded $D\mid4ac$ put $D'=D/(D,4)$. Then $D'\mid ac$, so split $D'=ij$ with $i\mid a$ and $j\mid c$. In this count $(D',q)=1$, or there are no pairs. For each split with $i\le2A$ and $j\le2C$ there are $\ll A/i$ choices for $a$ and $\ll C/(jq)+1$ choices for $c$. The loss is at most

$$
 O\left(\tau(D')\left(\frac{AC}{D'q}+A\right)\right)
$$

per $D$. To compare this with (5), **restrict** to $q$ with $\varphi(q)/q\ge1/4$. We have $D'>t/4$, and only $D'\le V^2$ matter. Using $\tau(D')\ll_\epsilon(D')^\epsilon$ with $\epsilon=1/10$ shows the loss is $o(AC/q)$, since $Q V^{1/5}=o(U)$. There are only boundedly many $D$.

Finally these odd $q$ have reciprocal sum $\gg\log Q$. Indeed the sum of $(1-\varphi(q)/q)/q$ over odd $q\le Q$ is at most

$$
 \sum_{\ell\ge3\ {\rm prime}}\ell^{-2}\sum_{\substack{j\le Q\\ j\ {\rm odd}}}1/j
 \le \frac12\sum_{\substack{j\le Q\\ j\ {\rm odd}}}1/j,
$$

using $1-\varphi(q)/q\le\sum_{\ell\mid q,\ \ell\ {\rm prime}}1/\ell$ and $\sum_{n\ge3}n^{-2}\le1/2$. So at least a third of the harmonic mass remains. Each box contributes $\gg 1/q$ for every retained $q$. There are $\asymp t^2$ boxes. This proves the claim.

## 4. Center on the small residues

Fix one type and write $R(n)=n$ for Type I, $R(n)=1$ for Type II. For each large prime $\ell$ and triple $j=(a,c,q)\in\mathcal T$ put

$$
 B_{\ell,j}(n)=
 \mathbf 1_{q\mid an+c}\mathbf 1_{m\mid \ell q+R(n)},\qquad w_j=\frac{\varphi(m)}m.
$$

Define the weighted number of successes $S(n)$ and its centering term $M(n)$ by

$$
 \begin{aligned}
 S(n)&=\sum_{\ell,j}w_jB_{\ell,j}(n)\mathbf1_{\ell\mid an+c},\\
 M(n)&=\sum_{\ell,j}\frac{w_j}{\ell}B_{\ell,j}(n).
 \end{aligned}
$$

For each $j$ the congruence for $\ell$ picks a single reduced residue class modulo $m$ or else has no large primes. For primes $p>Z^2$ it always picks a reduced class. By (4) and §3, with absolute $b_0,C_0>0$,

$$
 M(n)\le C_0t^3\quad\text{for all integers }n,
 \qquad M(p)\ge b_0t^3\quad\text{for primes }p>Z^2.
 \tag{6}
$$

Consider a uniform random residue $n$ modulo the least common multiple of all $mq\ell$ used. Condition on $n$ modulo the least common multiple of all $mq$. Since $mq\le 4V^2Q<Z^{9/10}$, every large prime coordinate remains uniform, and the large prime coordinates are mutually independent by the Chinese remainder theorem. The indicators $B_{\ell,j}$ are fixed by the conditioning.

For a fixed $\ell$, at most one triple $j$ can contribute to $S(n)$:

1. Two hits give $ac'\equiv a'c\bmod\ell$. Both products are smaller than $\ell$ and the fractions are reduced, forcing $a=a'$ and $c=c'$.
2. Now $\ell(q-q')\equiv0\bmod m$. Since $(\ell,m)=1$ and $Q<m$, we have $q=q'$.

Consequently $S(p)\le F_i(p)$ for the chosen type $i$, by §1 and $0<w_j\le1$. In the random residue model the contribution from each $\ell$ lies in $[0,1]$ and has conditional expectation $\sum_j w_jB_{\ell,j}/\ell$. The sum $D=S-M$ is conditionally centered with independent summands of total conditional variance at most $M$.

For integers $1\le k\le t^3$ it follows that

$$
 \mathbb E_{\rm CRT}D^{2k}\le(C_1 k t^3)^k.
 \tag{7}
$$

For detail, if a summand before centering is $Y\in[0,1]$ with conditional mean $\nu$, convexity and $1+u\le e^u$ bound its centered exponential moment at $|\lambda|\le1$ by $\exp(\nu(e^\lambda-1-\lambda))\le\exp(\nu\lambda^2)$. Multiply and use (6), then average over the conditioning. Bound the $2k$-th moment by $(2k)!\lambda^{-2k}\mathbb E\cosh(\lambda D)$ at $\lambda=\sqrt{k/t^3}$. This proves (7).

## 5. Transfer to integers

Expand $D$ as a signed sum of indicators of single residue classes. Each $B_{\ell,j}$ is such an indicator or zero, by $(q,m)=1$, $(a,q)=1$ and the definition of $R$. Multiplication by $\mathbf1_{\ell\mid an+c}$ preserves this description. The sum of absolute coefficients is at most $2ZV^2Q\le Z^2$. A product of any number of these indicators is zero or an indicator of a single residue class modulo a divisor of the common modulus. Its count in $1\le n\le X$ differs from $X$ times its uniform mean by at most one, regardless of the period. Thus

$$
 \sum_{n\le X}D(n)^{2k}\le X(C_1 k t^3)^k+Z^{4k}.
 \tag{8}
$$

This transfer uses the expansion of $M(n)$ itself. No estimate for the prime count in a progression of the full period is required.

If $p>Z^2$ and $F_i(p)< b_0 t^3/2$, then $|D(p)|\ge b_0t^3/2$. Apply (8) to both types and use $b_0t^3/2>1$ for large $Z$. With $C_2$ absolute,

$$
 \#\{p\le X:F(p)<b_0t^3/2\}
 \le Z^2+2X(C_2 k/t^3)^k+2Z^{4k}.
 \tag{9}
$$

For (1), take $t=(\log X)^{1/4}/2$ and $k=\lfloor\gamma t^3\rfloor$ with $0<\gamma<\min(1,1/(2C_2))$. Then $Z^{4k}\le X^{1/4}$, and the second term is at most $2X\,2^{-k}$. For (2), take an integer $k>A/3+1$ fixed and $t=(\log X)/(8k)$. Now $Z^{4k}=X^{1/2}$ and the second term is $O_k(X(\log X)^{-3k})$. These estimates prove both assertions.

## Limit of the argument

For any given prime, (6) guarantees a large centering term. It averages over other residue classes. A prime with $S(p)=0$ would have a large negative deviation, and (8) allows some such deviations at every usable scale. Ruling out even one simultaneous failure of the two searches needs more than these moment estimates.
