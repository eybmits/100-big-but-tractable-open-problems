# A bound for the $L^p$ Lehmer problem for $2\le p\le\infty$

[Technical notebook](../notes.md)

## Statement and context

Let $\alpha\in\overline{\mathbb Q}^{\times}$ have degree $d$ and suppose $\alpha$ is not a root of unity. Write $K=\mathbb Q(\alpha)$. At a place $v$ of $K$ take the absolute value extending the usual absolute value on the corresponding completion of $\mathbb Q$ (in particular $|q|_v=q^{-1}$ over a rational prime $q$). Give the place weight $n_v/d$, where $n_v$ is its local degree, equal to one for a real place and two for a complex place. Put
$$
h_p(\alpha)=\left(\frac1d\sum_v n_v\,\big|\log|\alpha|_v\big|^p\right)^{1/p}
\quad(1\le p<\infty),\qquad
h_\infty(\alpha)=\max_v\big|\log|\alpha|_v\big|.
$$

**Main claim.** For every $2\le p\le\infty$,
$$
d h_p(\alpha)\ge\frac1{\sqrt{10}}.
$$

This is the range $2\le p\le\infty$ of [Fili and Miner, Conjecture 1 on p. 5](https://web.ma.utexas.edu/users/zminer/norms.pdf). The case $p=1$ is the usual Lehmer problem since $d h_1(\alpha)$ is twice the logarithmic Mahler measure of the primitive integer minimal polynomial. The argument does not prove a uniform positive lower bound for $d h_p$ when $1\le p<2$.

For an algebraic integer of degree $d$ with conjugates $\alpha_i$, [Dubickas, pp. 301–303](https://www.numdam.org/item/JTNB_1998__10_2_301_0.pdf) considers the archimedean power means
$$
M_p(\alpha)=\left(\frac1d\sum_{i=1}^d\big|\log|\alpha_i|\big|^p\right)^{1/p},\qquad
M_\infty(\alpha)=\max_i\big|\log|\alpha_i|\big|.
$$
The argument gives the same bound for $dM_p$ with $2\le p\le\infty$.

The proof below uses [Dimitrov's 2019 preprint, Theorem 4, Corollary 5 and the proof of Theorem 1](https://arxiv.org/pdf/1912.12545), replacing the estimate using the longest segment by a sum of radial contributions. The [Annals listing of the revised paper](https://annals.math.princeton.edu/articles/22975) mentions an application to the number of noncyclotomic irreducible factors of lacunary polynomials. Only the 2019 version was checked in detail here. The factor application in Sections 2–4 concerns lower bounds for the measures of individual factors. No priority claim is made for either result.

### Reduction to algebraic units

If $\alpha$ is not an algebraic unit, take a finite place where the integer valuation $k$ is nonzero, with residue degree $f$ and ramification index $e$ over the rational prime $q$. Its contribution alone gives
$$
d h_p\ge d(ef/d)^{1/p}|k|\log(q)/e\ge\log2,
$$
using $ef\le d$ and the convention $1/\infty=0$. In the algebraic-integer nonunit case also $dM_p\ge dM_1\ge\log2$, since the absolute field norm is an integer at least two.

For units the nonarchimedean terms vanish, so $h_p=M_p$. Monotonicity of power means reduces both assertions to the following estimate for $p=2$.

## 1. A lower bound on squared radial logarithms

Let $P$ be monic irreducible in $\mathbb Z[X]$ of degree $d$, with $|P(0)|=1$, and not cyclotomic. Write $\alpha_i$ for its roots and $u_i=\log|\alpha_i|$. Then
$$
d\sum_{i=1}^d u_i^2\ge\frac1{10}.
\tag{1}
$$

First, if $P(X)=Q(X^2)$, pass to $Q$ and repeat. The integer polynomial $Q$ is irreducible with the same hypotheses. Each $u$ for a root of $Q$ gives two values $u/2$ for $P$, so the left side in (1) is unchanged. Assume therefore that $P$ has no such form.

The first input is the hedgehog construction in [Dimitrov, Theorem 4 and its application in the proof of Theorem 1](https://arxiv.org/pdf/1912.12545). The compact set $K$ consisting of the $2d$ radial segments from zero to $\alpha_i^2$ and $\alpha_i^4$ has logarithmic capacity at least one. Here is why the hypotheses hold. Write $P_k(z)=\prod_i(1-\alpha_i^k z)$. We have $P_4\equiv P_2\pmod4$ coefficientwise. For each coefficient, the underlying power sum over the products of a fixed number of distinct roots is the trace of an integral matrix power, for instance on the corresponding exterior power of the companion matrix. For the trace of a fourth power, expand along closed walks of length four. Orbits of period four under cyclic permutation vanish modulo four. The remaining contributions come from repeating walks of length two, with their weights squared. Off the diagonal the terms pair and $2v^2\equiv 2v\pmod4$. On the diagonal $v^4\equiv v^2\pmod4$. This proves the congruence. Therefore $\sqrt{P_2P_4}=P_2\sqrt{1+4A/P_2}$ has integer Taylor coefficients, where $4A=P_4-P_2$ and the series for $\sqrt{1+4x}$ has integer coefficients by the Catalan formula. The roots $\alpha_i^2$ are distinct, since a pair of opposite roots would force $P(X)$ to have the excluded form by irreducibility and its nonzero constant term. No $\alpha_i^2$ can equal $\alpha_j^4$ since the absolute logarithmic heights of those powers are respectively twice and four times the same positive height. Thus this series is not rational. Replacing $z$ by $1/z$ gives a Laurent germ at infinity that continues to the complement of $K$, using the individual square roots with radial cuts. If $K$ had capacity less than one, the rationality criterion in the cited theorem would yield a contradiction.

We bound the capacity from above by adjoining a closed disk $D$ of radius $e^{-t}$, $t>0$. For a compact union $E$ of this disk and finitely many radial segments, denote by $g_E$ the Green function of its exterior with pole at infinity. It vanishes continuously on the boundary, and
$$
g_E(z)=\log|z|-\log\operatorname{cap}E+o(1)
$$
at infinity. Equivalently, it is the logarithm of the modulus of the normalized exterior conformal map to the exterior of the unit disk. These compacta have simply connected exterior on the sphere and locally connected boundary.

Write $E_j=D\cup[0,w_j]$ for the individual enlarged slits and $E=\bigcup_j E_j$. Then
$$
\log\operatorname{cap}E-\log\operatorname{cap}D
\le\sum_j(\log\operatorname{cap}E_j-\log\operatorname{cap}D).
\tag{2}
$$
In fact $g_D-g_{E_j}\ge0$ on the exterior of $E_j$, by harmonic comparison including the removable point at infinity. On the boundary of $E$, at least one of the $g_{E_j}$ vanishes. Hence $g_D-\sum_j(g_D-g_{E_j})\le0$ there. Subtract $g_E$ and apply the maximum principle including infinity. The value there gives (2).

If $h=(t+\log|w_j|)_+$, the corresponding increment is exactly
$$
2\log\cosh(h/2)\le h^2/4.
$$
After rotation and rescaling the compactum is the closed unit disk with a slit to $e^h$. The Joukowsky map $z+1/z$ carries its exterior conformally to the exterior of $[-2,2\cosh h]$. Its derivative at infinity is one, so the capacity is the interval length divided by four, equal to $\cosh^2(h/2)$. The inequality follows from $\tanh x\le x$ for $x\ge0$.

Apply (2) to all $2d$ segments. By monotonicity of capacity, by $(x_+)^2\le x^2$, and by $\sum_i u_i=0$,
$$
0\le \log\operatorname{cap}E\le
-t+\frac14\sum_i\big((t+2u_i)^2+(t+4u_i)^2\big)
=-t+\frac d2t^2+5\sum_i u_i^2 .
$$
Taking $t=1/d$ proves (1).

## 2. A leading pair of monomials

Fix $K\ge1$ and $0<\delta<1$. Suppose
$$
F(X)=X^N+\sigma X^{N-l}+G(X),\qquad
1\le l\le N,\quad |\sigma|=1,\quad
\deg G\le(1-\delta)N,\quad \sum_k|G_k|\le K,
\tag{3}
$$
with $G\in\mathbb C[X]$. Every primitive irreducible integer factor $P$ of $F$, other than $X$ and cyclotomics up to sign, has
$$
\log M(P)\gg_{K,\delta}1 .
\tag{4}
$$
Here a factor means divisibility in $\mathbb C[X]$. In particular the assertion does not require the complementary factor to have small measure.

It suffices to treat the case $1<M(P)\le1.19$, so $P$ is monic up to sign with constant term of modulus one. By the reciprocal reduction in [the five-term argument](../five.md), the radial logarithms of $P$ come in opposite pairs. Put $d=\deg P$, $m=\log M(P)$, $h=m/d$, $\rho=l/N$, and $T_i=N\max(0,u_i)$. For every $T_i>0$ the relation $F(\alpha_i)=0$ yields
$$
|1+\sigma\alpha_i^{-l}|\le K e^{-\delta T_i},\qquad
1-e^{-\rho T_i}\le K e^{-\delta T_i}.
\tag{5}
$$
When $T_i\ge1$, the left side of the latter estimate is at least $1-e^{-\rho}\ge\rho/2$. Consequently
$$
0\le T_i\le H=1+\delta^{-1}\log(2K/\rho),\qquad
l h=\rho d^{-1}\sum_i T_i\le\rho H .
\tag{6}
$$

We use a weak quantitative angular equidistribution estimate, proved below. For an algebraic unit of positive absolute logarithmic height $v$, the proportion of its conjugate arguments in any arc $I$ is at most
$$
\frac{|I|}{2\pi}+C v^{1/8}
\tag{7}
$$
with an absolute constant. Apply this to $\alpha^l$, of height $v=l h$, counting repeats with equal multiplicity among the $\alpha_i^l$. From (5) and $1-|\alpha_i|^{-l}\le |1+\sigma\alpha_i^{-l}|$, the argument of $\alpha_i^l$ for $T_i>t\ge0$ lies within chord distance $2K e^{-\delta t}$ of $-\sigma$. Thus
$$
\frac1d\#\{i:T_i>t\}\ll K e^{-\delta t}+(\rho H)^{1/8}.
$$
Integrating against $2t\,dt$ over $[0,H]$ gives
$$
\frac1d\sum_i T_i^2\ll K\delta^{-2}+\rho^{1/8}H^{17/8}\ll_{K,\delta}1.
$$
By (1) and reciprocity, $d\sum_i T_i^2\ge N^2/20$. Hence $d\gg_{K,\delta}N$. Now apply [the dominant-coefficient factor bound](../bounds/factor.md) with $\gamma(F)\ge1/(K+2)$ to obtain (4).

The two Boyd polynomials in [Boyd, p. 49](https://ems.press/content/book-chapter-files/27392?nt=1#page=5) have this property for their signed monomial specializations. For the seven-term one, choose the nonnegative exponents $a\le b$ as in [the Boyd-family proof](../boyd.md). If $a>0$, set $N=2(a+b)$ and $l=a$. After normalizing the leading sign, the remainder has degree at most $3N/4$ and coefficient length at most five, also when $a=b$ and some terms coincide. For $a=0$ and $b>0$, the specialization is a signed monomial or has the form $2z^{2b}\pm3z^b+2$ up to sign and monomials. In the latter case each irreducible integer factor of positive measure has leading coefficient or constant coefficient of modulus at least two by Kronecker's theorem, since every root has modulus one. For the five-term polynomial use $1+s(z^a+z^{-a})+t(z^b+z^{-b})$, with $0\le a\le b$. If $0<a<b$, take $N=2b$, $l=b-a$ and $\delta=1/2$. For $a=0$ or $a=b$, after normalizing a monomial the polynomial has degree at most two in $z^b$. In the latter case its nonconstant primitive part is either absent or quadratic with all roots on the circle. When $a=0$ we have two isolated outer terms and a constant central coefficient of modulus one or three, so (3) applies with $l=N$ by choosing the constant outer term for the second monomial. The cases where both exponents vanish are constant.

## 3. Proof of the weak angular estimate

For any algebraic unit of degree $b$ and positive absolute logarithmic height $v$, (1) and $\sum_i|u_i|=2bv$ imply $b\gg v^{-2/3}$. We may take $0<v<1/2$. For its conjugates $\beta_i$ write $w_i=\beta_i/|\beta_i|$ and $z_i=\beta_i/\max(1,|\beta_i|)^2$. The elementary energy inequality in [Section 1 of the factor-counting note](../bounds/energy.md), at $r=b/(b+1)$, gives
$$
\sum_{n\ge1}\frac{r^n}{n}\left|\frac1b\sum_i z_i^n\right|^2
\ll v+\frac{1+\log b}b\ll v^{1/2}.
$$
Take $J=\lfloor v^{-1/4}\rfloor\ge1$. Since $J\ll b$, we have $r^J\gg1$. The difference between the averages of $w_i^n$ and $z_i^n$ has modulus at most $2nv$. Cauchy–Schwarz gives
$$
\sum_{n\le J}\frac1n\left|\frac1b\sum_i w_i^n\right|
\ll Jv+v^{1/4}\sqrt{1+\log J}\ll v^{1/8}.
$$
The Erdős–Turán discrepancy bound now yields (7). Alternatively one can avoid that inequality just for the short-arc estimate needed above. The Fejér kernel of order $J$ has height at least $4J/\pi^2$ within angular distance $1/J$ of zero. Its average at any translate is $O(1+Jv^{1/4}+J^2 v)$ by Cauchy–Schwarz on the displayed energy. Cover an arc by $O(1+J|I|)$ such intervals to get the upper bound $O(|I|+v^{1/4})$, which also suffices.

## 4. A cyclotomic leading block

There is a more general statement. In (3) replace the first two terms by $X^N A(X^{-1})$ where $A(0)=1$, $A$ is a product of cyclotomic polynomials up to sign, $\deg A\le N$, and $\sum_j|A_j|\le K$. Then (4) still holds. In fact every noncyclotomic irreducible integer factor of measure at most $1.19$ has degree $\gg_{K,\delta}N$.

First, there is a bound $q(K)$ such that every such $A$ is a product and quotient of at most $q(K)$ factors $1-X^s$ with positive integer exponents $s$. For if not, take a contradicting sequence with the minimal number of factors tending to infinity. After passing to a subsequence there are fixed integer coefficients and a fixed number $k$ of terms, and only the exponent vectors $\mathbf n_j\in\mathbb Z^k$ vary. By diagonal extraction assume that for every $v\in\mathbb Z^k$ the truth value of $v\cdot\mathbf n_j=0$ is eventually constant. Let $L$ be the subgroup of eventually true relations. It is saturated, so $\mathbb Z^k/L$ is free abelian. Passing to the tail makes the maps $v\mapsto v\cdot\mathbf n_j$ vanish on a finite basis of $L$. The given polynomials are now monomial specializations of the fixed Laurent polynomial $A_*$ in the group ring of $\mathbb Z^k/L$ with the original coefficients and exponents the classes of the standard basis vectors. Those classes are distinct, and the specialization maps have shortest nontrivial relation tending to infinity in any fixed basis of the quotient. The constant case is immediate. Otherwise [Boyd–Lawton as stated by Smyth, Proposition 12](https://arxiv.org/pdf/1606.04338) implies $M(A_*)=1$. The [multivariable Kronecker theorem, Proposition 5 there](https://arxiv.org/pdf/1606.04338), implies $A_*$ is a monomial times a product of cyclotomic polynomials in monomials up to sign. Write these as a fixed product and quotient of binomials. Each nonconstant monomial specializes to a nonconstant monomial eventually. Reversing any binomials with negative exponent and using $A(0)=1$ removes the final signed monomial. This is a contradiction.

For a factor $P$ of measure in $(1,1.19]$ use the same $T_i,h$ as before and write $T=Nh=d^{-1}\sum_i T_i$. Let $s_1,\ldots,s_q$ be the numerator exponents in the binomial representation with repeats, and set
$$
Z_{ij}=\begin{cases}
\max(0,-\log |1-\alpha_i^{-s_j}|),&T_i\ge1,\\
0,&T_i<1.
\end{cases}
$$
Applying the root relation to $T_i\ge1$, the product of numerator factors in modulus is at most $2^{q(K)}K e^{-\delta T_i}$. It follows that
$$
T_i\ll_{K,\delta}1+\sum_j Z_{ij}.
$$
For each $j$ put $r=s_j/N>0$. The radial inequality $1-|\alpha_i|^{-s_j}\ge1-e^{-r}$ when $T_i\ge1$ implies
$Z_{ij}\le 1+\log^+(2/r)$. If $Z_{ij}>u\ge0$, the unit angle of $\alpha_i^{s_j}$ has chord distance at most $2e^{-u}$ from one. Apply (7) at height $s_j h=rT$, and integrate the resulting estimate against $2u\,du$ up to the preceding upper bound. This gives
$$
\frac1d\sum_i Z_{ij}^2
\ll 1+\min(1,(rT)^{1/8})(1+\log^+(2/r))^2
\ll 1+\log^2(2+T).
$$
For the last inequality use $\log^+(2/r)\le\log(2+2T)+\log^+(1/(rT))$ and boundedness of $x^{1/8}\log^2(1/x)$ for $0<x\le1$.

Consequently $T^2\le d^{-1}\sum_i T_i^2\ll_{K,\delta}1+\log^2(2+T)$. This first bounds $T$, then the second moment. Apply (1) and the dominant-coefficient factor bound as before. This argument also applies directly when $A$ is a polynomial with bounded coefficient length admitting a bounded number of binomial factors and quotients as above with arbitrary unit-modulus phases. No common scale among those exponents is needed.
