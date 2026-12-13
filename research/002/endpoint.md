[Technical notebook](notes.md) · [Seven families](quarter.md) · [Moment bound](moments.md)

# A matching tail estimate for the two divisor searches

Let $p$ be a prime. Consider a divisor $f\mid ap+c$, with $a,c$ positive integers. Consider the following two tests and the indicated costs.

| Test | Further condition | Cost |
| --- | --- | --- |
| I | $f\equiv-p\bmod 4ac$, $(4ac,f)=1$ | $4acf$ |
| II | $f\equiv-1\bmod 4ac$ | $f$ |

The costs are the progression moduli in rows I.2 and II.2 of [Elsholtz–Tao, Proposition 1.9](https://arxiv.org/abs/1107.1010). In row II.2 write $f=4acd-1$ and interchange the letters $a,c$ from the table in [the seven-family proof](quarter.md), so the row becomes $p\equiv-4c^2d\bmod f$, or $f\mid ap+c$. These are the two divisor searches of [Dahan](https://arxiv.org/abs/2608.24035). Dahan's Type I equivalence is stated for $p\equiv1\bmod24$ and coprime $a,c$. In our range, dividing $a,c$ by their common divisor preserves the divisibility test because $(4ac,f)=1$, and can only reduce the cost. We measure the full progression modulus for Test I, which can greatly exceed the divisor. Let $E(X,B)$ count primes $X/2<p\le X$, $p\equiv1\bmod840$, for which **neither** test succeeds at cost at most $B$.

**Partial theorem.** There are absolute constants $b,c_1,c_2,B_0>0$ such that, for all sufficiently large $X$ and integers $B$ with

$$
 B\ge B_0,\qquad L:=\log(2B)\le b(\log X)^{1/4},
$$

we have

$$
 \frac X{\log X}\exp(-c_2 L^3)
 \ \le E(X,B)\le\
 \frac X{\log X}\exp(-c_1 L^3).
 \tag{1}
$$

The same estimates with absolute constants hold if we count failures of just one of these tests. This gives a range where the exponent of the rarity is bounded above and below by constant multiples of $L^3$. At the upper endpoint it yields primes with no Type II divisor witness up to $\exp(b'(\log X)^{1/4})$ for some $b'>0$. This is a lower bound for the cost of a **successful search** on certain inputs. A prime counted here may well have a solution by another method or at a larger cost.

The [seven-family result](quarter.md) covers a larger collection of certificates up to any fixed exponent below $1/4$. That note gives the sources and proof of the local lemma, Boolean approximation and analytic estimates used here, building on [Murakami](https://hexagonmath.org/pdf/2612.00878v1). To reach the endpoint for these two tests we count the small prime factors more precisely, use prime-dependent weights and give an elementary proof at the cost stated in [Murakami, §7](https://hexagonmath.org/pdf/2612.00878v1#page=9).

## 1. Upper bound

Use (8) and the proof of (9) in [the moment argument](moments.md) with $t=L/2$ and $Z=\exp t$. Each witness there costs at most $4Z^{1+1/100+1/8}<B$ in either test. Thus if a particular test fails at all these costs, its restricted count $S(p)$ is zero, so $|D(p)|\ge b_0 t^3$ for $p>Z^2$ by (6) there. This is the deviation used in deriving (9). Since $X/2>Z^2$ for large $X$, we can apply the [prime-weighted transfer](prime-weight.md) with $d=3$. The conditional moment hypothesis follows from the proof of (7) of the moment argument, and its coefficient sum was checked just before (8). Choosing $B_0$ sufficiently large and $b$ sufficiently small gives the stated upper bound for failures of either test separately.

## 2. Local weights

Use the notation of [the seven-family argument](quarter.md) for the unit classes $\mathcal W_m$ and the factorization $P=MN$ of $P=\mathrm{lcm}(1,\ldots,B)$. Keep only the two rows in this note. With $\rho(m)=|\mathcal W_m|$ we have

$$
 \rho(m)\le\tau_3(m)+\tau_3(m+1).
$$

The first term counts triples $a,c,f$ with $4acf=m$, the second triples $a,c,d$ with $4acd=m+1$. Each triple contributes at most one class. We may overcount throughout by counting triples with multiplicity. For unit classes the nonsquare obstruction still applies.

Fix a sufficiently large absolute constant $C_*$, to be chosen after bounding the sums. Put

$$
 y=C_* L^3,\quad Y=L^{20},\quad T=\exp((\log L)^3).
$$

The prime powers of $P$ at primes up to $y$ form $M$, and the others form $N$. Choose $z$ uniformly among square units modulo $M$ that are $1\bmod840$. For $m\le B$ write $s$ for its full part at primes $\le y$, $v$ for its full part at primes in $(y,Y]$, and $w=sv$. Put $r=m/s$. Define

$$
 x_m(z)=\frac{2^{1+\omega(v)}}{\varphi(r)}
 \#\{u\in\mathcal W_m:u\equiv z\bmod s\},\qquad
 A_q(z)=\sum_{m\le B,\ q\mid r}x_m(z).
$$

Here $\omega$ counts distinct prime factors and $q$ is a prime above $y$ or the dummy index $1$. As before, $x_m=0$ if $r=1$. The key estimates are that with probability $1-o(1)$,

$$
 \begin{aligned}
 A_1&\le C L^3,\\
 A_q&\le C L^3/q &&(y<q\le Y),\\
 A_q&\le L^{-2} &&(q>Y).
 \end{aligned}
 \tag{2}
$$

The constant $C$ can be taken independent of $C_*\ge1$ for sufficiently large $L$ depending on $C_*$. In proving this, all prime products over $y<\ell\le Y$ of factors $1+O(1/\ell)$ are bounded by absolute constants because $\log Y/\log y\le20/3$. Also $r/\varphi(r)\le2$ for large $L$, by $\omega(r)\le L/\log 2$ and the lower bound on its prime factors.

### Very large smooth parts

The contribution from $w>T$ to $A_1$ has expectation smaller than $L^{-D}$ for every fixed $D$. Indeed (5) of the seven-family note bounds it by a constant times

$$
 \sum_{m\le B,\ w>T}\frac{\tau(m)^4\rho(m)}m .
$$

Apply Cauchy–Schwarz and (2) of that note. For the restricted harmonic mass, insert $(w/T)^{1/\log Y}$ and use an Euler product. This costs at most

$$
 O\left(L(\log Y)^{O(1)}\exp(-\log T/\log Y)\right).
$$

At primes up to $Y$ the nonconstant local terms are $O(1/\ell)$ and the unrestricted product above $Y$ is $O(L)$. The exponential saving dominates every fixed power of $L$. By Markov's inequality we can assume the contribution to every $A_q$ is at most $L^{-30}$.

### Large boxes for the two tests

Call a triple regular if all three parameters exceed $T^{10}$. For $w\le T$ and $q=1$ or $y<q\le Y$ we prove deterministically that the contribution from regular triples is $O(L^3/q)$, without any condition on $z$ except that it is a unit.

We use the following elementary sieve estimate. For an interval of length $H\ge T^5$, avoiding one prescribed class modulo each prime $\ell\le Y$ not dividing $D$ leaves at most

$$
 O\left(\frac H{\log Y}\frac D{\varphi(D)}\right)
 \tag{3}
$$

integers. To see it, truncate inclusion-exclusion at the even degree $k=2\lceil100\log\log Y\rceil$. The product of local means is at most a constant times $D/(\varphi(D)\log Y)$ by Mertens' estimate. The next Bonferroni error is at most $(\sum_{\ell\le Y}1/\ell)^{k+1}/(k+1)!\ll(\log Y)^{-2}$, summing over primes. The integer rounding errors cost at most $(k+1)Y^k=T^{o(1)}$. This proves (3). We also use that on a dyadic interval of scale $A\ge T^{10}$, in any reduced class modulo $s\le T$, the sum of $a/\varphi(a)$ is $O(A/s)$. In fact $a/\varphi(a)=\sum_{j\mid a}\mu^2(j)/\varphi(j)$, and only $(j,s)=1$ can contribute. Count $O(A/(sj)+1)$ occurrences of each $j$. The bounds $\sum 1/(j\varphi(j))\ll1$ and $\sum_{j\le 2A}1/\varphi(j)\ll\log(2A)$ follow from the same identity and an Euler product.

Use dyadic intervals starting at $T^{10}$ for each of the three variables. There are $O(L^3)$ boxes. We can enlarge the last intervals and ignore the upper cutoff on the product when deriving a bound in a box. A triple has weight at most $4\cdot 2^{\omega(v)}s/m$.

**Test II.** Fix $w=sv$. In a box of scales $A,C',D'$ for $a,c,d$, the congruence $m=4acd-1\equiv0\bmod w$ makes $4ac$ a unit modulo $w$. For given $c$, compatibility fixes $a\equiv-cz^{-1}\bmod s$. For given $a,c$, one class modulo $w$ is available for $d$. Along this class, excluding the primes $\ell\le Y$ with $\ell\nmid 4acw$ from $4acd-1$ forbids one class of the progression parameter at each such prime. By (3) the number of $d$ is at most

$$
 O\left(\frac{D'}{w\log Y}\frac{4acw}{\varphi(4acw)}\right).
$$

Averaging the totient ratios over $a,c$ as just described, using $m\asymp AC'D'$, gives a total weight in this box at most

$$
 \frac{O(1)}{\log Y}
 \sum_{\substack{w=sv\le T\\ q\mid v}}\frac{2^{\omega(v)}}{\varphi(w)}
 \ll 1/q .
$$

Indeed the $s$-sum is $O(\log y)$ and the $v$-sum is bounded by an absolute Euler product, with a factor $O(1/q)$ if $q>1$ is required.

**Test I.** Here $m=4acf$. Write each parameter as its part $w_i=s_iv_i$ supported at primes up to $Y$ times a remaining factor, for $i=a,c,f$. Thus $w=4w_aw_cw_f$. The small parts $4s_as_c$ and $s_f$ are coprime. The compatibility congruences are

$$
 f\equiv-z\bmod 4s_as_c,\qquad c\equiv-az\bmod s_f.
$$

For given $a$, the rough part of $c$ is therefore in a single reduced class modulo $s_f$, and the rough part of $f$ in one modulo $4s_as_c$. This uses $(4ac,f)=1$. All remaining factors must avoid every prime up to $Y$. Apply (3) three times, for the remaining factor of $a$ and in each of these two progressions. For a progression of modulus $d_0$ and length in its parameter $\gg T^8$, use (3) with $D=d_0$. The required lengths follow since all $w_i$ and both moduli are at most $T$. Multiplying by the weight gives at most

$$
 \frac{O(1)}{(\log Y)^3}
 \sum_{\substack{w_a,w_c,w_f\\q\mid v_a v_c v_f}}
 \prod_{i=a,c,f}\frac{2^{\omega(v_i)}}{\varphi(w_i)}
 \ll 1/q
$$

per box, by the same products. In writing the upper bound we dropped the cutoff $w\le T$ only after estimating the box, and the factor at two is absorbed in the constant. This proves the regular estimates.


### The remaining boxes and the larger primes

Keep $w\le T$. For $q=1$ or $y<q\le Y$ let $A'_q$ count just the irregular triples in $A_q$. For $q>Y$ let it count all triples in $A_q$. For $h\ge1$ put $v(h)=\prod_{y<\ell\le Y}\ell^{\operatorname{ord}_\ell h}$, over primes. Let $\rho'(m)$ count the relevant triples, including the condition $w\le T$, and put

$$
 J(n)=\sum_{t\le B/n}\frac{2^{\omega(v(t))}\rho'(nt)}t .
$$

Since $\rho'(m)\le\tau_3(m)+\tau_3(m+1)$, the bounds (2) and (7) of the seven-family note hold for these counts, even without deduplication. Repeating the expansion (8) there, for any fixed positive integer $j$,

$$
 \mathbb E (A'_q)^j\le
 L^{o(1)}q^{-j}
 \sum_{\substack{s\mid M,\ s\le T\\sq\le B}}
 \frac{\tau(s)^{j+1}}s J(sq)^j.
 \tag{4}
$$

Indeed $r=qt$ costs at most an extra factor two in $2^{\omega(v)}$. For $q>T$, (7) of that note applied with $j=2$ in (4), using $q^{-2}\le T^{-1}/q$ and uniqueness of $sq$, gives $\sum_{q>T}\mathbb E(A'_q)^2\ll T^{-1}L^{O(1)}$.

For $q\le T$ we show that

$$
 \sum_q q^{j-1}\mathbb E(A'_q)^j
 \le L^{dj+o(1)},\qquad
 d=\begin{cases}2& q=1\ \text{or}\ y<q\le Y,\\
                 3& Y<q\le T.
 \end{cases}
 \tag{5}
$$

The sums in (5) are taken separately for the two indicated groups. In (4) put $n=sq\le T^2$. The terms with $t\le T^{60}$ are bounded by $K_{T^{62}}(n)$ from the seven-family note, using the analogous triple counts there. Their contribution to (5) is $L^{o(1)}$ by (7) of that note, since $sq$ determines $s,q$ uniquely and $\log T=(\log L)^3$.

For larger $t$, expand $2^{\omega(v(t))}$ over squarefree divisors $l\mid v(t)$. The condition $w\le T$ ensures $l\le T$. Write $t=lu$, $n'=nl\le T^3$. It suffices to show

$$
 \sum_{\substack{u>T^{59}\\u\le B/n'}}\frac{\rho'(n'u)}u
 \ll \tau(n')^{O(1)} L^{d+o(1)}.
 \tag{6}
$$

Indeed $\sum_l \tau(l)^C/l=O_C(1)$ on these squarefree products of primes in $(y,Y]$. Also $\tau(sq)\le2\tau(s)$, the fixed divisor moments over $s\mid M$ with weight $1/s$ cost powers of $\log y$, and $\sum_{q\le T}1/q\le1+\log T=L^{o(1)}$. This gives (5) by (4).

For Test I distribute $n'$ among $4a,c,f$ with product $n'u$. This is possible prime by prime, in at most $\tau_3(n')$ ways. The remaining factors with product $u$ have harmonic mass $O(L^3)$. For an irregular triple at least one of the three remaining factors is at most $4T^{10}$, replacing a factor $O(L)$ with $O(\log T)$.

For Test II write $4acd=n'u+1$ and take $U<u\le2U$ with $U\ge T^{59}$. The product of the two smallest factors among $4a,c,d$ is at most $(2n'U+1)^{2/3}\le U^{3/4}$ for large $L$. Specifying these factors $i,j$ fixes one class for $u$ modulo $ij$ or gives no possibilities. There are $O(U/(ij))$ choices and the third factor is determined. Allow all orderings. The resulting bound is $O(UL^2)$, or $O(UL\log T)$ for irregular triples since the smaller factor is at most $4T^{10}$. Harmonic summation proves (6).

In (5) take $j=24$ for the first range. The probability that any such $A'_q>L^3/q$ is at most

$$
 Y L^{-3j}\sum_q q^{j-1}\mathbb E(A'_q)^j\le L^{20-j+o(1)}=o(1).
$$

For the second range take $j=2$. Then $\sum_{Y<q\le T}\mathbb E(A'_q)^2\le L^{6+o(1)}/Y$. Together with the $q>T$ estimate, this makes the probability of any $A'_q>L^{-2}/2$ for $q>Y$ negligible. These estimates, the large boxes and the smooth tail prove (2).

## 3. Local avoidance

Choose $C_*$ so large that $C/C_*<1/32$. Fix a $z$ satisfying (2). For each $m$ the event on the free primes has probability at most $2^{-1-\omega(v)}x_m$. Its total neighbor weight is bounded by

$$
 \omega(v)/32+\omega(r)L^{-2}\le\omega(v)/32+O(1/L).
$$

Every $x_m$ is at most $1/32$, since $x_m=0$ if $r=1$, and otherwise some $A_q$ contains it. Thus the product of $1-x_{m'}$ over neighbors is at least $2^{-1-\omega(v)}$ for large $L$. Apply the local lemma as in §3 of [the seven-family proof](quarter.md). Avoidance on the free group has probability at least $\exp(-2CL^3)$, and each correlation with a nontrivial free character has absolute value at most $(e^{1/16}-1)$ times this probability, using the actual avoidance probability in this ratio. The good $z$ have mass at least $\exp(-O(y))$ among all units modulo $M$.

## 4. A weighted approximation without the logarithmic factor

For completeness we show how to improve the bound in our §4 of the seven-family proof to $O(W\log((m_0+2)/\xi))$, where $m_0$ is the number of forbidden events and the sum of coordinate costs in one event is at most $W$. In the Boolean switching argument there, leave coordinate $i$ free with probability $\sigma_i=w_i/(64W)$, where $w_i$ is its cost. The same encoding works. To check the weighted sum of records, fix a modified restriction. At each decoding step the next term is known from all earlier groups. The sum over its possible literal positions of the ratios of original to fixed probabilities is

$$
 \sum_{i\text{ in term}}\frac{2\sigma_i}{1-\sigma_i}
 \le\frac{2}{63}.
$$

The extra path bit and end-of-group bit give a factor four per position. Within a group the term remains fixed. Summing this tree of records to depth $t$ therefore costs at most $(8/63)^t$. This proves the same exponential tail for decision-tree depth $s$.

For a Boolean Fourier support of cost at least $128Ws$, the expected surviving degree is at least $2s$. The probability of surviving degree at least $s$ is at least $1/2$ for $s\ge4$, by the lower-tail Chernoff inequality for independent indicators. Thus the squared mass above that cost is $O(4^{-s})$. In the finite-alphabet reduction, each supported coordinate is kept independently with probability $1/2$ in the calculation of the expected squared mass. For a support of cost $D_0\ge512Ws$ the surviving cost has mean $D_0/2$ and variance at most $WD_0/4$. By Chebyshev it is at least $D_0/4$ with probability at least $1/2$. This gives the exponential bound at cost $512Ws$ on the finite alphabets directly, without partitioning costs. The projection and pointwise correction in §4 there now give the asserted cost by taking $s$ a sufficiently large multiple of $\log((m_0+2)/\xi)$.

Apply this version with $W=4L$, $m_0\le B^2$ and $\xi=\exp(-10(C+1)L^3)$. The sum of costs is $O(L^4)$, and $\log M\le yL=O(L^4)$. Therefore the character expansion of the pointwise lower bound has conductors at most

$$
 D=\exp(C_3 L^4)
$$

for an absolute $C_3$. Its mean is $\ge\exp(-O(L^3))$. The Fourier coefficient bounds of §4 in the seven-family proof are unchanged. A real character supported only at the small primes has conductor at most $8\prod_{\ell\le y}\ell\le\exp(O(y))$ by Chebyshev's bound.

## 5. Transfer at the endpoint

Use §5 of the seven-family proof with height $D^{10}$, now denoted $T_0$. Choose $b$ so small that $\log T_0\le\kappa\log X$ for a sufficiently small absolute $\kappa>0$. The estimates there remain valid with the following adjustment. The integral divided by the exceptional factor $\eta$ is bounded by

$$
 O\left((1-C_4\kappa)^{-1}
       \exp\big(-c_0(1/\kappa-C_4)\big)\right)
$$

with the absolute zero-density exponent $C_4$ and zero-free constant $c_0$. This bound can be made arbitrarily small. The other errors, normalized by $a_0 X\eta$, are bounded by

$$
 O\!\left(D^{12}X^{-1/2}\log^2 X+D^{-18}
          +X^{-(1-C_4\kappa)/2}\right).
$$

Indeed $1/\eta\ll D^{10}$, the sum over characters costs $O(D^2)$ and the high zeros give the factor $T_0^{-3}$. The first and last terms tend to zero uniformly since $D^{12}\le X^{1.2\kappa}$. Choosing $B_0$ sufficiently large makes the other term as small as needed even at a fixed cutoff. When an exceptional character is supported on the small primes, the main term after possible cancellation is at least an absolute positive constant times $a_0 X\min(1,\Delta\log X)\ge c\,a_0 X\eta$, in the notation of that proof. Otherwise it is $\gg a_0 X$. Thus a small fixed bound in place of $o(1)$ in the integral is sufficient. By the conductor estimate for small primes the exceptional loss is at worst $\exp(-O(y))$. Dividing the resulting weighted count by $O(\log X)$ proves the lower half of (1).
