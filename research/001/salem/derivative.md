# What a sparse derivative can detect

[Technical notebook](../notes.md)

The [modular criterion](../modular.md) needs a large common divisor with a sparse polynomial. If $P$ is reciprocal of degree $d$ and $p\nmid d$, a sparse derivative modulo $p$ suffices because
$$
  dP(X)=XP'(X)+X^{d-1}P'(1/X).
$$
If $p\mid d$ the identity degenerates. Here is a limitation of arguments that seek a sparse common divisor at that same prime.

**Claim.** Fix $k\ge1$, $C>0$, $0<\eta\le1$. There are monic irreducible noncyclotomic reciprocal integer polynomials $P$ of arbitrarily large degree $d$ such that modulo two

* $P'$ has exactly three terms and $\gcd(P,P')=1$,
* every nonzero $U$ of degree at most $Cd$ with at most $k$ terms satisfies $\deg\gcd(P,U)<\eta d$.

The example puts no upper bound on the Mahler measure. It rules out a purely modular implication from the sparse derivative hypothesis to this criterion at the given prime.

## 1. Reciprocal polynomials modulo two

Take $s$ positive and even, $r=2^s+1$, $d=2r$. Over $\mathbb F_2$ take any monic reciprocal $A$ of degree $r$, and set
$$
  F=A^2+X+X^r+X^{2r-1}.
$$
It is reciprocal of degree $d$, and $F'=1+X^{r-1}+X^{2r-2}=(1+X+X^2)^{2^s}$. At a primitive cube root of unity $\omega$ in $\mathbb F_4$, the three added monomials sum to zero since $r\equiv2\bmod3$. Require $A(\omega)\ne0$, so $\gcd(F,F')=1$. This leaves at least half the $2^{(r-1)/2}$ available choices of $A$. Indeed evaluation is affine over $\mathbb F_2$ and the value is nonzero for $A=1+X^r$. Either there are no zeros of this affine map or its zero fiber has at most half the size of the domain.

The number of possible nonzero $U$ is $O_{C,k}(d^k)$. Each has at most $2^{o(d)}$ monic divisors, uniformly. In fact for $b=\lfloor\frac12\log_2 d\rfloor$ there are fewer than $2^{b+1}$ monic irreducibles of degree at most $b$. Each allows at most $Cd+1$ choices of exponent in a divisor. The larger irreducibles occur at most $Cd/(b+1)$ times in total with multiplicity, giving at most $2^{Cd/(b+1)}$ further choices.

Fix a monic divisor $D$ of one such $U$, of degree at least $\eta d$. We may suppose $D(0)=1$ since $F(0)=1$. If two choices $A_1,A_2$ give $D\mid F$, then $D\mid(A_1-A_2)^2$. Thus each difference is divisible by the polynomial $E$ obtained from $D$ by replacing its irreducible multiplicities $m$ by $\lceil m/2\rceil$. In particular $\deg E\ge\eta d/2$.

Since the differences are reciprocal in the fixed span $0,\ldots,r$, they are also divisible by $E^*=X^{\deg E}E(1/X)$. The monic polynomial $H=\operatorname{lcm}(E,E^*)$ is reciprocal and has degree at least $\eta d/2$. If $\deg H>r$ there is at most one possible $A$. Otherwise the quotients of differences by $H$ are reciprocal in span $0,\ldots,r-\deg H$, a space of dimension at most $(r-\deg H)/2+1$. Consequently in all cases there are at most $2^{r/2-\eta d/4+1}$ choices of $A$ for this $D$.

Taking the union over $2^{o(d)}$ divisors leaves an admissible $A$ for every sufficiently large even $s$. The corresponding $F$ has both claimed modular properties.

## 2. Irreducible integer lifts

Write $F=X^r T_0(X+X^{-1})$ with $T_0$ monic of degree $r$ over $\mathbb F_2$. This follows by successively subtracting the highest and lowest paired monomials using powers of $X+X^{-1}$. Choose a monic integer lift $T\equiv T_0\bmod2$ satisfying
$$
   T(Y)\equiv Y^r+3\bmod9,\qquad
   T(2)\equiv1\bmod5,\quad T(-2)\equiv2\bmod5 .
$$
This is possible by interpolation at the two distinct points modulo five, followed by the Chinese remainder theorem on the coefficients. Subtract a sufficiently large multiple of $90$ from the constant term so $T(2)<0$.

Eisenstein at three gives irreducibility of $T$. For any root $t$, the norm of $t^2-4$ is $T(2)T(-2)\equiv2\bmod5$, which is not a rational square. Thus $X^2-tX+1$ is irreducible over $\mathbb Q(t)$, so $P=X^r T(X+X^{-1})$ is irreducible of degree $2r$ by the tower law. It is monic reciprocal and reduces to $F$. It has a real root greater than one since $T$ has a real root above two. This completes the construction.


## 3. Excluding any prescribed finite list of primes

In fact at each sufficiently large allowed degree, one can also preassign any finite set of odd primes, even depending on $d$, at which the second modular property must hold. The sparse derivative requirement remains only at two.

To see this, work separately at each odd prime $p$. There are $p^{d/2}$ monic reciprocal degree-$d$ polynomials with constant one, and at most $O_{C,k}(d^k p^k)$ candidate sparse polynomials $U$. Each $U$ has at most $p^{o(d)}$ monic divisors, uniformly in $p$. Indeed take $b=\lfloor\frac12\log_p d\rfloor$, allowing $b=0$. There are at most $2\sqrt d$ monic irreducibles of positive degree through $b$. As before their multiplicities give at most $(Cd+1)^{2\sqrt d}$ choices. The remaining factors contribute at most $2^{Cd/(b+1)}$ choices, whose logarithm to base $p$ is $O_C(d/\log d)$ since $(b+1)\log p\ge\frac12\log d$.

For each fixed monic divisor $D$ with $D(0)\ne0$ and $\deg D\ge\eta d$, the reciprocal polynomials divisible by $D$ are divisible by the monic least common multiple of $D$ and its normalized reversal. That least common multiple equals its reversal up to a sign. Indeed normalized reversal preserves divisibility and exchanges the two inputs, and applying ordinary reversal twice gives the sign condition. Thus any quotient of a reciprocal polynomial by this common multiple is reciprocal or anti-reciprocal in the remaining span. There are at most $p^{(d-\eta d)/2+1}$ such quotients when the common multiple has degree at most $d$, and none otherwise. Taking a union bound, some monic reciprocal polynomial at this prime has the required property. All estimates are uniform in $p$, so the lower cutoff on $d$ is independent of the chosen finite set.

Apply the trace-polynomial lift simultaneously by the Chinese remainder theorem. In place of three use an auxiliary odd prime outside the list and impose the Eisenstein congruence modulo its square. In place of five use a further odd prime outside the list, specifying values at $2,-2$ with nonsquare product. Change the constant term by a multiple of all the moduli as before. This produces the claimed simultaneous lift. Its coefficients can be very large, and this construction does not address the low-measure case.
