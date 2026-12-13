[Technical notebook](notes.md) · [The seven rows](quarter.md) · [Upper bounds](seven-upper.md)

# How common are primes that avoid all seven families?

Let $B$ be the maximum modulus allowed for a certificate in the [seven rows of Elsholtz–Tao, Proposition 1.9](quarter.md). In a row with two congruences use the product modulus specified in that table. For each nonempty subset $\mathcal R$ of the seven rows, let $E_{\mathcal R}(X,B)$ count primes $X/2<p\le X$, $p\equiv1\bmod840$, for which no row in $\mathcal R$ supplies a certificate of modulus at most $B$.

**Theorem.** There are absolute constants $b,c_1,c_2,B_0>0$ such that, for all sufficiently large $X$ and integers $B\ge B_0$ with $L=\log(2B)\le b(\log X)^{1/4}$, we have

$$
 \frac X{\log X}\exp(-c_2 L^3)
 \ \le E_{\mathcal R}(X,B)\le\
 \frac X{\log X}\exp(-c_1 L^3).
 \tag{1}
$$

The constants are uniform in $\mathcal R$. In particular the result applies to a single row and to simultaneous failure of all seven. It concerns a restricted search. It neither implies that a prime has no solution nor supplies a uniform upper bound for the cost of a certificate.

We prove the lower bound here for the union of **all** seven families. The [companion argument](seven-upper.md) treats the upper bound one row at a time. The key change from the [first approach](quarter.md) is to control the probability of avoiding congruences by exposing prime coordinates in order, as in the [distortion method for covering systems](distortion.md). We then approximate the original indicator on the **whole** product. This avoids paying for full prime-power coordinates in the conductor estimate. The bounded-cost approximation uses the weighted argument of [Murakami, §7](https://hexagonmath.org/pdf/2612.00878v1#page=9). The transfer of this lower bound to primes is unconditional.

## 1. The input from the congruence families

Write $\mathcal W_m$ for the union of the forbidden unit classes of modulus $m$ and $\rho(m)=|\mathcal W_m|$. They avoid square units. For $\tau$ the number of divisors, the [counting estimates (2) and (3)](quarter.md) give, for fixed positive integers $a,j$,

$$
 \sum_{m\le U}\frac{\tau(m)^a\rho(m)^j}m
 \ll_{a,j}(\log(2U))^{O_{a,j}(1)},\qquad
 \sum_{n^3\le t\le B/n}\frac{\rho(nt)}t
 \ll \tau(n)^{O(1)}\log(2n)L^3 .
 \tag{2}
$$

Two consequences will be useful. For fixed $C\ge1$,

$$
 \sum_{m\le B}\frac{\rho(m)}m
 \prod_{\ell\mid m}(1+C\ell^{-1/4})\ll_C L^3 ,
 \tag{3}
$$

where products over $\ell$ refer to primes. Expand the product over squarefree $n\mid m$, with weight $C^{\omega(n)}n^{-1/4}$. For $m=nt$, $t\ge n^3$ use the second bound of (2) and sum the convergent series with terms $C^{\omega(n)}\tau(n)^{O(1)}\log(2n)/n^{5/4}$. For $t<n^3$ we have $n>m^{1/4}$, and the sum of those weights over $n\mid m$ is at most $m^{-1/16}\tau(m)^{O_C(1)}$. This gives a bounded contribution by the first estimate in (2) on dyadic intervals.

Also for $Q\ge3$, writing $P^+(m)$ for the largest prime divisor and $P^+(1)=1$,

$$
 \sum_{P^+(m)\le2Q}\frac{\tau(m)^a\rho(m)^j}m
 \ll_{a,j}(\log(2Q))^{O_{a,j}(1)} .
 \tag{4}
$$

For detail, by Cauchy–Schwarz insert opposite weights $m^{-\sigma}$ and $m^\sigma$ in the two squared sums, with $\sigma=1/(2\log(2Q))$. The first is bounded by the unrestricted sum of $\tau(m)^{2a}\rho(m)^{2j}/m^{1+\sigma}$, which costs a power of $1/\sigma$ by (2). The second is bounded by $\prod_{\ell\le2Q}(1-\ell^{\sigma-1})^{-1}$, a power of $\log(2Q)$ by the reciprocal prime sum since $\ell^\sigma\le\sqrt e$. This proves (4).

## 2. Revealing prime powers in order

Put $P=\operatorname{lcm}(1,\ldots,B)$ and choose an absolute constant $q_0\ge7$ large enough below. Use the independent prime-power coordinates of the uniform unit group modulo $P$. The event $F$ of interest imposes $1\bmod840$ and avoids all the classes in $\mathcal W_m$, $m\le B$. We use the same letter for its indicator.

We show $\mathbb EF\ge e^{-C_0L^3}$ for an absolute $C_0$. We also show the **same lower bound with one extra condition**, $\chi=-1$, for any real character modulo $P$ nonprincipal at some prime above $q_0$.

Start by choosing the coordinates up to $q_0$ uniformly among square units, subject to $1\bmod840$. This excludes all events supported there. Process each later prime $q$ in increasing order. If imposing the extra condition and $q$ is the last prime with a nontrivial component of $\chi$, first restrict to the half of its units that make $\chi=-1$ given the preceding choices. At every step let $\alpha_q$ denote the fraction of currently allowed units at $q$ forbidden by the classes whose modulus has largest prime $q$. If $\alpha_q>q^{-1/4}$, discard the whole path. Otherwise choose uniformly among the surviving units. Keep the lost mass lost, so each intermediate distribution is a subprobability measure.

For any $d$ supported on coordinates already exposed, the mass of one unit class modulo $d$ is at most

$$
 C\,4^{\omega(d)}/\varphi(d).
 \tag{5}
$$

Here and below such $d$ divide $P$. Indeed a square restriction costs at most four, even for the prime two, and the fixed congruence costs at most $\varphi(840)$ overall. At a later prime, conditioning on survival costs at most $(1-q^{-1/4})^{-1}\le2$. The extra sign costs at most two at just one coordinate. Conditional probabilities have these bounds for every prefix, and at coordinates not dividing $d$ the mass never increases. Thus $C$ in (5) is independent of $q_0$.

### Few paths are discarded

For $m=q^a d$ with $P^+(d)<q$, each class compatible with the prefix costs at most $2/\varphi(q^a)$ at $q$. Squaring the resulting union bound, applying (5) to compatible pairs of prefix classes, and putting $t=\operatorname{lcm}(d_1,d_2)$ gives

$$
 \mathbb E\alpha_q^2\ll
 \sum_{\substack{t\mid P\\ P^+(t)<q}}\frac{\tau(t)^{C_1}}t
 \left(\sum_{\substack{a\ge1,\ d\mid t\\q^ad\le B}}\frac{\rho(q^ad)}{q^a}\right)^2 .
 \tag{6}
$$

The expectation uses the mass just before stage $q$. We enlarged the inner sum by allowing all pairs with both prefix moduli dividing $t$. By Cauchy–Schwarz the square is at most a constant times $\tau(t)/q$ times the same inner sum with $\rho$ squared. Summing over multiples $t=du$ uses

$$
 \sum_{P^+(u)<q}\tau(u)^{C_1+1}/u\ll(\log q)^{O(1)},
$$

an Euler product. Since $m=q^ad$ determines $q,a,d$ uniquely, summing over $Q<q\le2Q$ and applying (4) gives

$$
 \sum_{Q<q\le2Q}\mathbb E\alpha_q^2
 \ll \frac{(\log(2Q))^{O(1)}}Q .
 \tag{7}
$$

The total mass discarded in this interval is at most $(2Q)^{1/2}$ times (7). The dyadic tail converges. Fix $q_0$ so large that fewer than one quarter of all paths by mass are discarded.

### The probability cost of the surviving paths

After fixing $q_0$, the cost of all the initial square restrictions is bounded by an absolute constant, regardless of the exponents in $P$. The sharper version of (5) for one class is

$$
 \frac{C(q_0)}{\varphi(d)}
 \prod_{\substack{\ell\mid d\\\ell>q_0}}(1-\ell^{-1/4})^{-1}.
$$

Apply this to each prefix congruence and multiply by the cost at the final coordinate. Absorbing $m/\varphi(m)$ into the product in (3) yields

$$
 \sum_{q>q_0}\mathbb E\alpha_q
 \ll \sum_{m\le B}\frac{\rho(m)}m\prod_{\ell\mid m}(1+C\ell^{-1/4})
 \ll L^3 .
$$

Later discards can only reduce the integral of each nonnegative $\alpha_q$. Thus at least half the starting mass reaches the end with $\sum_q\alpha_q\le C_2 L^3$ for a large fixed $C_2$. Along those paths the ratio of the sampling probability to the original uniform probability is at most

$$
 2 C(q_0)\prod_{q>q_0}(1-\alpha_q)^{-1}
 \le 2 C(q_0)\exp(2C_2L^3).
$$

All these paths satisfy $F=1$ and the requested sign, if any. This proves the claimed lower bounds for the uniform measure, with one constant $C_0$ independent of the character.

## 3. Conductor and transfer to primes

Use the prime-power digit blocks in [§4 of the seven-family note](quarter.md), with all costs multiplied by two so even the first binary digit has cost at least one. Each class uses total cost at most $8L$. Require $1\bmod840$ by forbidding the other unit classes of this modulus. The number of events is at most $2B^2$. The [weighted approximation](endpoint.md) now gives a function $Q\le F$ with mean loss at most $\xi=\exp(-10(C_0+1)L^3)$. Every character occurring in $Q$ has conductor at most

$$
 D=\exp(C_3 L^4)
$$

for a suitable absolute $C_3$. Indeed the cost per summand is $O(L\log((2B^2+2)/\xi))$, and each summand factors through a modulus with logarithm at most that cost.

Use the zero-free region and log-free density bounds in [§5 of the seven-family note](quarter.md), with $T=D^{10}$. We only need the version of the density bound with the factor $\eta$ replaced by one. If the possible exceptional primitive character induces a character $\chi_*$ modulo $P$ with conductor at most $D$, put $V=Q(1-\chi_*)/2$. Otherwise put $V=Q$. In the first case $\chi_*$ has a nontrivial component above $q_0$ for $B_0$ sufficiently large. A real primitive conductor supported on the finitely many smaller primes divides $8\prod_{2<q\le q_0}q$, and each of the finitely many nonprincipal real characters there has an $L$-function nonzero at one. The zeta function has a pole there. Thus none has an exceptional real zero within the shrinking interval about one for a sufficiently large minimum $T$.

The function $V$ is still at most $F$, and its mean $a_0$ is at least $e^{-C_0L^3}-\xi$ by the sign version of §2. In either case it differs from a nonnegative indicator by a nonnegative loss of mean at most $\xi$. All its Fourier coefficients have absolute value at most $\mathbb E|V|\le2a_0$, and their conductors are at most $D^2$. In the sign case the exceptional coefficient is **exactly $-a_0$** since $V$ vanishes on the other sign. Its contribution in the explicit formula is favorable. In the other case no exceptional coefficient occurs.

For clarity, take the same nonnegative smooth weight $w$ of integral one supported in $(1/2,1)$ as in [equation (15)](quarter.md). The explicit formula for $\sum_p(\log p)w(p/X)V(p)$ gives a main term at least $a_0 X$. At most $O(D^4)$ primitive characters occur. With $\log T\le\kappa\log X$ the errors for prime powers, zeros left of the critical line and the high zeros divided by $a_0 X$ are

$$
 O_w(D^4 X^{-1/2}\log^2 X+D^4 T^{-3}).
$$

For the other nonexceptional zeros the same normalized error is at most a constant times

$$
 X^{-(1-C_4\kappa)/2}
 +\frac{\exp(-c_0(1/\kappa-C_4))}{1-C_4\kappa},
$$

by the zero count and the integral in §5 there, with absolute zero-density exponent $C_4$ and zero-free constant $c_0$. First choose $\kappa$ small and then $b$ small enough to ensure this height bound. Increasing $B_0$ and the minimum $X$ if necessary, the sum of the normalized errors is below $1/2$. This works for fixed $B$ as well. Since $F\ge V$ pointwise, division by $\|w\|_\infty\log X$ proves the lower bound of (1).
