[Technical notebook](notes.md) · [Theorem and lower bound](seven.md) · [Table of rows](quarter.md)

# Upper bounds for failure in each of the seven rows

Here we prove the upper bound in [the seven-family theorem](seven.md). We find many witnesses in each individual row for all but a small set of primes. The rows use different costs. Failure of any one search is permitted for a prime with a decomposition.

## 1. Common setup

Use the row names and parameters of [the table](quarter.md). Write

$$
 t=\tfrac12\log(2B),\quad Z=e^t,\quad
 U=Z^{0.050},\quad V=Z^{0.056},\quad Q=Z^{0.001}.
$$

Work with primes $X/2<p\le X$ with $p\equiv1\bmod840$, so $p>Z^2$ in our range for sufficiently large $X$. All parameters denoted $q$ are odd positive integers at most $Q$. Use primes $\ell\in(Z^{0.9},Z]$.

We follow the [centered moment argument](moments.md). For each row we use triples of small parameters $j$, including $q$. Each has a modulus $m$ and weight $w=\varphi(m)/m$. These moduli are at most $Z^{0.16}$ for large $Z$. Discard triples for which $m$ is a multiple of any member of the bounded list from [Alford–Granville–Pomerance, Theorem 2.1](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=10), as in §2 of the moment argument. Each discarded divisor exceeds $t$. The permitted upper limit on $m$ is at least $Z^{11/60}$. In each remaining reduced class $r\bmod m$,

$$
 \sum_{\ell\equiv r\bmod m}1/\ell\asymp 1/\varphi(m)
 \tag{1}
$$

in the given prime interval.

At each triple and $\ell$ use two conditions, called $B_{\ell,j}(n)$ and $H_{\ell,j}(n)$, identified with their indicators. The former uses just moduli composed of small primes below $Z^{0.9}$, and the latter tests $n$ modulo $\ell$. Write $R_{\ell,j}$ for the number of roots of the latter, always at most two. Put

$$
 S(n)=\sum_{\ell,j}w B_{\ell,j}(n)H_{\ell,j}(n),\qquad
 M(n)=\sum_{\ell,j}w B_{\ell,j}(n)R_{\ell,j}/\ell .
$$

We check the following properties in each case.

1. A hit at $p$ gives the specified row at cost $\le B$.
2. At each $\ell$, at most one triple can hit any $n$. Given all small coordinates of a uniform residue, the $\ell$ terms of $S$ are independent variables in $[0,1]$ with conditional expectations the corresponding terms of $M$.
3. $M(n)\ll t^3$ for all $n$, while $M(p)\gg t^3$ for primes as above, with an exceptional set handled separately for row I.3.

Throughout, the sum of absolute coefficients in the residue class expansion of $S-M$ is at most $Z^2$ for large $Z$. In the constructions below there are at most $Z^{0.22}$ triples, at most $Z$ primes and a small period per triple of at most $Z^{0.25}$, so even listing every allowed small residue separately suffices. For each fixed $\ell,j$, $H$ adds at most two classes by the Chinese remainder theorem.

By the argument of [§4 of the moment bound](moments.md), the conditional $2k$-th moment of $S-M$ is at most $(Ckt^3)^k$ for $1\le k\le t^3$. Thus [the prime-weighted transfer](prime-weight.md) with $d=3$ bounds the primes with $S(p)=0$ and $M(p)\gg t^3$ by $(X/\log X)\exp(-c t^3)$, on choosing $B_0$ large and the upper range constant small. All implicit constants are absolute. Dyadic boxes below may be restricted to full doubling intervals inside the ranges for lower bounds. Partial end intervals for upper bounds can be covered by full intervals of comparable size.

Rows I.2 and II.2 already follow from [§1 of the two-search estimate](endpoint.md), with the original exponents used there. We give the other five rows.

## 2. Row I.1

Take $U<a\le V$, $Z^{0.14}<f\le Z^{0.16}$ and squarefree $q$, with $(4aq,f)=1$. Set $m=f$, $d=\ell q$. Use

$$
 B_{\ell,j}:\ 4aq\mid n+f,\quad 4a^2\ell q\equiv-1\bmod f,
 \qquad H_{\ell,j}:\ \ell\mid n+f .
$$

The row follows at modulus $4a\ell q<B$. For fixed $\ell,n$, a hit determines $f<\ell$. The second congruence determines $a^2q\bmod f$, and $a^2q<f$. The squarefree part of this integer is $q$, recovering the triple uniquely.

By (1), $M(n)$ is comparable to the sum of $1/f$ over retained triples with $4aq\mid n+f$. On a dyadic interval of scale $F$ for $f$ that class occurs $O(F/(aq))$ times. For $n=p$ this is a reduced class with $\gg F/(aq)$ entries. Each excluded divisor $D>t$ removes none if $(D,4aq)>1$, and otherwise at most $O(F/(aqD)+1)$ entries. This loss is negligible. Summing over the $\asymp t$ intervals for $f$ and using harmonic sums of order $t$ over $a$ and over odd squarefree $q$ proves both bounds. For the latter sum one may remove multiples of odd prime squares from the odd harmonic sum at a fractional cost at most $\sum_{n\ge3}n^{-2}\le1/2$.

## 3. Rows I.4 and II.1

Take $U<a,h\le V$ with $a$ even, $h$ odd, $(a,h)=1$ and $(q,ah)=1$. Put $m=4ah$, $b=\ell q$ and $e=(a+b)/h$. Use the following conditions.

| Row | $B_{\ell,j}$ | $H_{\ell,j}$ |
| --- | --- | --- |
| I.4 | $(a+\ell q)n+h\equiv0\bmod4ah$, $q\mid an+h$ | $\ell\mid an+h$ |
| II.1 | $hn+a+\ell q\equiv0\bmod4ah$, $q\mid hn+a$ | $\ell\mid hn+a$ |

In the first row $n=p$ is a unit modulo $h$, so in both cases $h\mid a+b$. Since $(4ah,b)=1$, combining the three congruences and dividing by $h$ gives the required row of modulus $4ab<B$. The coprimality $(e,4ab)=1$ follows from the congruence and $p>4ab$. At fixed $\ell$ the large-prime condition determines a reduced ratio $h/a$ or $a/h$ since all cross products are smaller than $\ell$. The other congruence then fixes $q\bmod4ah$ once we require $n$ to be a unit there in row I.4.

For the conditional argument $n$ can be arbitrary. In I.4 explicitly include $(n,4ah)=1$ in $B_{\ell,j}$, which does not affect the primes of interest. In both rows $Q<4ah$, so uniqueness holds. Each congruence modulo $4ah$ fixes one reduced class of $\ell$ or admits none, and always fixes a reduced class for $n=p$. Indeed the numerator of the class in I.4 after inversion of $p$ is $-a-hp^{-1}$ and in II.1 it is $-hp-a$. Both are odd and units at each prime dividing $ah$.

By (1), $M(n)$ is bounded above by a constant times the sum of $1/(ah)$ over the retained pairs satisfying the condition at $q$. For $n=p$ the two are comparable. This is $\ll t^3$ by fixing $a,q$ in I.4 or $h,q$ in II.1. For the lower bound use the box count in [§3 of the moment argument](moments.md). To spell out the parity change, in a box of scales $A,H$ and for prime input, the number before exceptional divisors are removed is

$$
 \frac{AH\varphi(q)}{4q^2}\prod_{\ell\nmid2q}(1-\ell^{-2})
 + O((A+H)\tau(q)\log(2V)).
$$

Only odd common divisors coprime to $q$ enter the Möbius inversion, and each required parity halves its corresponding interval count up to a rounding error. As there, restrict to $\varphi(q)/q\ge1/4$, retaining harmonic mass $\gg t$. The discarded-divisor estimate is unchanged since ignoring parity only increases that loss. This gives $\gg AH/q$ choices in each box and the required lower bound.

## 4. Rows II.3 and I.3

We parameterize the squarefree factor $d$ to expose a second, smaller interval of independent primes. Write

$$
 Z^{0.018}<r\le Z^{0.019}\quad (r\text{ prime}),\qquad
 Z^{0.033}<v\le Z^{0.036},\qquad d=rv,
$$

where $v$ is squarefree and has no prime divisor in the interval for $r$. Thus $d$ is squarefree and determines $r,v$. In this section the triple is $(a,d,q)$ with $U<a\le V$, $(q,4ad)=1$, and $m=4ad$. The letter $a$ stands for the table's $c$ in I.3. Put $e=\ell q$ in II.3 and $f=\ell q$ in I.3. Let $P(n)=n$ for II.3 and $P(n)=n^2$ for I.3. Use

$$
 B_{\ell,j}:\ \ell q\equiv-n\bmod4ad,\quad q\mid P(n)+4a^2d,
 \qquad H_{\ell,j}:\ \ell\mid P(n)+4a^2d .
$$

These give the desired congruences at modulus $4ad\ell q<B$. For II.3 the two congruences combine to $p\equiv-4a^2d-e\bmod4ade$ by $(4ad,e)=1$. For fixed $\ell$ a hit determines $4a^2d<\ell$ and hence $a,d$ by squarefreeness. It determines $q\bmod4ad$ as well, so the uniqueness property holds.

Write $J(n)$ for the sum of $1/(ad)$ over retained triples satisfying the condition at $q$. We claim

$$
 J(n)\ll t^3,\qquad J(p)\gg t^3.
 \tag{2}
$$

For fixed $r,a,q$ the condition fixes $v$ in one class modulo $q$, a unit class for $n=p$. In an interval of scale $H$ for $v$ the upper count is $O(H/q)$, proving the upper bound since the reciprocal sum of the $r$'s is bounded above and below by positive constants by Mertens' theorem.

For the lower bound, again restrict to $q$ with $\varphi(q)/q\ge1/4$. For each $q$ the integers $a$ coprime to $q$ have harmonic mass $\gg t$ by counting in intervals much longer than $q$. In the reduced progression for $v$, the squarefree condition loses at most

$$
 \frac Hq\sum_{j\ge2}j^{-2}+O(\sqrt H),
$$

and avoiding the prime interval loses at most

$$
 \frac Hq\big(\log(19/18)+o(1)\big)+O(Z^{0.019}).
$$

Both errors are $o(H/q)$ and the two fractions lost sum to less than $0.71$. This gives the lower bound before the excluded divisors from (1).

For each such divisor $D>t$, split $D'=D/(D,4)=i j$ with $i\mid a$, $j\mid d$, as is possible if $D\mid4ad$. For an upper bound on the loss allow all integers $d$ between $Z^{0.051}$ and $Z^{0.055}$. For fixed $a,q$ the condition at $q$ determines $d$ in a reduced class. Thus in dyadic boxes of scales $A,D_1$ for $a,d$ the loss per split is at most

$$
 O\left(\frac{AD_1}{D'q} + A\right),
$$

since $(j,q)=1$ is necessary. Counting splits and using $\tau(D')\ll (D')^{1/10}$ shows this is $o(AD_1/q)$ in total per box. Indeed $D'\le Z^{0.111}$ for a relevant divisor and $q\le Z^{0.001}$. After summing the boxes and $q$ the loss is $o(t^3)$. This proves (2).

In II.3 each $H_{\ell,j}$ has one root and (1) proves the bounds on $M$. In I.3 the number of roots is $1+(-d/\ell)$ in Legendre notation. For $n=p$, the condition at $q$ gives $(-d/q)=1$ in Jacobi notation. The character $(-d/\cdot)$ on odd units has period dividing $4d$, is odd, and $p\equiv1\bmod4$. Thus

$$
 (-d/\ell)=-(-d/p)=-(d/p)
$$

on the entire class $\ell q\equiv-p\bmod4ad$. Here and below a symbol with denominator one is one. Hence $M(p)\gg J(p)-W(p)$ where

$$
 W(p)=\sum_{(a,d,q)\ {\rm retained}}
  \frac{\mathbf 1_{q\mid p^2+4a^2d}}{ad}\,(d/p).
$$

The upper bound for $M(n)$ for arbitrary input uses at most two roots and the upper bound for $J(n)$.

### Controlling the sign in I.3

Extend $W$ to all integers by replacing $(d/p)$ with $(n/r)\chi_v(n)$, where $\chi_v(n)=\prod_{\ell\mid v} (n/\ell)$ on odd units, using the supplementary character modulo eight for $\ell=2$ and extending the product to be zero on even $n$. This agrees at the required primes by reciprocity. In this expression and the preceding sum the indicator uses $n$ in place of $p$.

Condition on all coordinates outside the interval for $r$. The sum now has the form $\sum_r b_r(n)(n/r)$ with fixed coefficients in this conditioning, since neither $v$ nor $q$ has a prime in that interval. The upper-bound argument in (2) gives $|b_r|\ll t^3/r$ uniformly. The characters $(n/r)$ are independent centered variables in $[-1,1]$ for a uniform residue. In particular

$$
 \mathbb E\big(W^{2k}\mid \text{outside coordinates}\big)
 \le (C k t^6 Z^{-0.018})^k .
$$

Indeed each exponential moment is bounded by $\cosh(\lambda b_r)\le\exp(\lambda^2 b_r^2/2)$ and $\sum b_r^2\ll t^6 Z^{-0.018}$. Optimize the moment bound as in [the proof of (7)](moments.md).

Use the [prime-weighted transfer](prime-weight.md) omitting the primes $r$ from the sieve instead of the primes $\ell$. Their reciprocal sum is bounded, so the same proof applies. The absolute coefficient sum for $W$ is at most $Z^2$ by expanding each triple over its period dividing $8dq$. Thus for any fixed $c>0$ the count of primes in the interval with $|W(p)|\ge c t^3$ is at most

$$
 O_c\left(\frac X{\log X}(C_c k Z^{-0.018})^k
     + X^{1/8} Z^{4k}\right)
$$

for sufficiently large $t$. Take $k=\lfloor t^2\rfloor$. The first factor in parentheses after $X/\log X$ gives $\exp(-\Omega(t^3))$ since $\log Z=t$. The other term is at most $X^{1/2}$ throughout our range for sufficiently large $X$. This proves the required exceptional-set estimate. Taking $c$ less than half the lower constant in (2) gives the lower bound on $M(p)$ outside that set.

This completes the proof for all seven rows.
