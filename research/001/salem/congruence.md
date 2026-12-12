# A short modular multiple gives a gap

[Technical notebook](../notes.md)

The fixed-residue hypotheses in [Jha and Thangadurai, Theorem 1.1](https://arxiv.org/pdf/2610.33631#page=2) motivate the last application. Here is an elementary estimate for an arbitrary modular multiple. It gives a single constant independent of both modulus and residue in that application. No priority claim is intended.

## 1. The inequality

Let $P$ be a monic irreducible integer polynomial of degree $d$ with nonzero constant coefficient, and suppose it is noncyclotomic. Put $h=\log M(P)$. Suppose that for an integer $m\ge2$ one has
$$
  U(X)=\sum_{j=1}^s u_j X^{n_j}\in\mathbb Z[X],\qquad
  0\le n_1<\cdots<n_s=N,\quad u_j\ne0,
$$
such that $P\mid U$ modulo $m$ but $P\nmid U$ over the integers. Put $L=\sum_j|u_j|$. Then
$$
 e^{2Nh/d}\ \ge\
 \frac{m^2+\sum_{j<k}|u_j u_k|}{L^2}
 =\frac12+\frac{m^2-\frac12\sum_j|u_j|^2}{L^2}.
 \tag{1}
$$
In particular, if all coefficients satisfy $|u_j|\le m/2$ and $L\le m$, the right side is at least $5/4$. More generally if $L\le x m$ and the coefficients obey the same bound, the right side is at least $1/2+1/x^2-1/(4x)>1$ for $0<x<(\sqrt{33}-1)/4$.

**Proof.** Write $a_j=|u_j|$, $v_j(z)={\rm sign}(u_j)z^{n_j}$, $R_z=\max(1,|z|)$. The elementary identity
$$
 |U(z)|^2+\sum_{j<k}a_j a_k|v_j(z)-v_k(z)|^2
  =L\sum_j a_j|v_j(z)|^2\le L^2 R_z^{2N}
$$
holds for every $z$. Let $z$ run over the conjugates of a root $\alpha$ of $P$. The algebraic integer $U(\alpha)$ belongs to $m\mathbb Z[\alpha]$ and is nonzero, so its absolute norm is at least $m^d$. Every $v_j(\alpha)-v_k(\alpha)$ is a nonzero algebraic integer since $\alpha$ is nonzero and is not a root of unity. Each therefore has absolute norm at least one. Divide the displayed inequality by $R_z^{2N}$, average over the conjugates and bound each average on the left by its geometric mean. Since the product of the $R_z$ is $e^h$, this proves (1).

In particular a divisibility $P\mid X^N\pm1\bmod m$ gives
$$
   h\ge\frac d{2N}\log\frac{m^2+1}{4}.
   \tag{2}
$$
This type of binomial congruence estimate is classical. Our use of (1) is for arbitrary coefficients as well.


## 2. Uniform inner coefficients

Suppose $P=X^d+\sum_{j=1}^{d-1}a_j X^j+1$ is reciprocal, with $a_j\equiv r\bmod m$ for all inner coefficients. Then
$$
  M(P)\ \ge\ \sqrt{9/5}.
 \tag{3}
$$
The lower bound holds with the same constant for every modulus $m\ge2$ and every residue $r$. It exceeds Lehmer's number. We assume irreducibility and noncyclotomicity throughout.

The degree is even, since a reciprocal polynomial of odd degree vanishes at $-1$. If the degree is two or four, write $P(X)=X^{d/2}T(X+1/X)$ for a monic integer polynomial of degree at most two. If $M(P)<\sqrt{9/5}$, every root $t$ of $T$ has $|t|<2.1$, by pairing the two inverse roots and using $M(P)+1/M(P)<2.1$. A real root outside $[-2,2]$ would force $0<|T(2)|<0.1\cdot4.1<1$ or the analogous contradiction at $-2$. If the roots are nonreal, they are a conjugate pair and each comes from an exterior root of modulus $\sqrt{M(P)}<6/5$. So $|\Im t|<6/5-5/6<1/2$, impossible since a quadratic with negative integer discriminant has imaginary parts of modulus at least $1/2$. All roots then lie on the unit circle, contradicting Kronecker's theorem.

Henceforth $d\ge6$. Reduce the original congruence modulo any prime $p\mid m$. Write $c=r-1\bmod p$ and
$$
 A=1-X^{d+1},\qquad B=X-X^d,\qquad
 (1-X)P\equiv A+cB\pmod p .
$$
In particular $P$ divides $aA+bB$ modulo $p$ whenever $b\equiv ac\bmod p$.

### Actual divisibility

If some nontrivial $aA+bB$ is divisible by $P$ over the integers, then $a\ne0$ since $B$ is divisible by $X$ and $P(0)=1$. The leading and constant coefficients force
$$
  aA+bB=a(1-X)P,\qquad c_*:=b/a\in\mathbb Z .
$$
Indeed $c_*$ is the linear coefficient of $(1-X)P$. If $|c_*|\le1$ the resulting polynomial $A+c_*B$ is a product of cyclotomic polynomials up to sign, impossible. If $c_*\ge2$, $A+c_*B$ is negative at $-2/3$. If $c_*\le-2$, its value at $2/3$ is at most $1-4/3+(2-2/3)(2/3)^4<0$, by monotonicity in $c_*$. Since its value at zero is one, $P$ has a root of modulus at most $2/3$, giving $M(P)\ge3/2$. Thus in proving (3) we may assume that none of the nontrivial combinations used below is an actual multiple.

### Binomial cases

For $p=2$, either $P\equiv X^d+1$ or $(1-X)P\equiv 1-X^{d+1}$ modulo two. In either case $\alpha^n\equiv1\bmod 2\mathbb Z[\alpha]$ for $n=d$ or $d+1$, so $\alpha^{2n}\equiv1\bmod 4\mathbb Z[\alpha]$. Monic division and the basis $1,\alpha,\ldots,\alpha^{d-1}$ show that $P\mid 1-X^{2n}\bmod4$. By (2),
$$
 M(P)^2\ge(17/4)^{d/(2n)}\ge 2^{6/7}>9/5.
$$
For odd $p$, $c=0,-1\bmod p$ imply respectively $P\mid1-X^{d+1}$ or $P\mid1+X^d$ modulo $p$. Equation (2) gives $M(P)^2\ge(5/2)^{6/7}>9/5$.

If $c=1\bmod p$, we have $P\mid(1+X)(1-X^d)\bmod p$. Hence $\deg\gcd(P,1-X^d)\ge d-1$ modulo $p$. Multiplication by $1-\alpha^d$ on $\mathbb Z[\alpha]$ has rank at most one modulo $p$, since in the quotient ring over $\mathbb F_p$ its image has dimension $d-\deg\gcd(P,1-X^d)$. Thus its nonzero determinant is divisible by $p^{d-1}$, by elementary row reduction or Smith normal form. Applying the same norm argument as in (1) with $p^{(d-1)/d}$ in place of $m$ gives
$$
 M(P)^2\ge\frac{p^{2-2/d}+1}4
     \ge \frac{3^{5/3}+1}4>9/5 .
$$
These cases include every residue for $p=3$.

### Two combinations for five and seven

On the unit circle $A,B$ have a common complex phase up to signs, since for $X=e^{i\theta}$
$$
 A=-2i e^{i(d+1)\theta/2}\sin((d+1)\theta/2),\qquad
 B=-2i e^{i(d+1)\theta/2}\sin((d-1)\theta/2).
$$
Thus the supremum of a homogeneous product of two real linear forms in $A,B$ is bounded by the maximum of its absolute value on the real square $[-2,2]^2$.

For $p=5,\ c=2$, take
$$
   U=A+2B,\qquad V=-2A+B.
$$
For $p=7,\ c=2$, take
$$
   U=A+2B,\qquad V=-3A+B.
$$
Both polynomials in each pair are divisible by $P$ modulo $p$. For $c=-2$ change $B$ to $-B$. For $p=7,\ c=\pm3$, interchange $A,B$ in the appropriate formula, since $3^{-1}=-2\bmod7$ and $(-3)^{-1}=2\bmod7$.

The product on the real square has absolute value at most $25/2$ for $p=5$ and $24$ for $p=7$. To verify this, write $s=2,3$ respectively and use homogeneity to restrict $(x+2y)(-sx+y)$ to the edges $x=2$ or $y=2$, with simultaneous negation covering the other edges. For $x=2$ the quadratics are $2y^2-6y-8$ and $2y^2-10y-12$. Their extrema on $[-2,2]$ occur at endpoints or at $3/2$ in the first case. For $y=2$ they are $-2x^2-6x+8$ and $-3x^2-10x+8$, giving the asserted bounds by testing endpoints and vertices.

In either case $\|UV\|_\infty\le p^2/2$. By the maximum modulus principle applied inside and to the reversal outside, $|U(z)V(z)|\le(p^2/2)R_z^{2(d+1)}$ for all $z$. Taking norms at $\alpha$, the nonzero integer norm on the left has modulus at least $p^{2d}$, so
$$
  M(P)^2\ge 2^{d/(d+1)}\ge2^{6/7}>9/5.
$$
### Larger primes

For $p\ge11$ choose a nonzero pair of integers $(a,b)$ with $b\equiv ac\bmod p$ and $\ell=|a|+|b|\le\sqrt{2p}$. Indeed these pairs form a lattice of covolume $p$. If its shortest nonzero length in this norm is $\ell$, the open diamond of radius $\ell/2$ packs modulo that lattice, giving $\ell^2/2\le p$.

Apply (1) to $aA+bB$, whose degree is $d+1$ since $a\ne0$ by the length bound. This gives
$$
 e^{2(d+1)h/d}\ge \frac{p^2}{4\ell^2}+\frac12-
       \frac{a^2+b^2}{4\ell^2}
 \ge \frac{p^2}{4\ell^2}+\frac14 .
$$
For $p\ge17$ the last expression is at least $p/8+1/4>2$. For $p=11$ we have $\ell\le4$, again sufficient. For $p=13$ only $\ell=5$ needs attention. Neither coordinate then vanishes since $c\ne0$ and $\ell<p$, so $a^2+b^2\le17$. The first bound on the right is at least $169/100+1/2-17/100>2$. This finishes the proof of (3).

## 3. What remains

Given $P$ with $h$ small, every nonzero modular multiple with least residues and degree $O(d)$ must have coefficient length exceeding $(1+\epsilon)m$ for any fixed $0<\epsilon<(\sqrt{33}-5)/4$, unless it is an actual multiple. The condition quantifies over all moduli. It does not show existence of a short modular multiple outside the ideal of actual multiples.
