# Integer Taylor coefficients and bounded positive logarithmic means

[Technical notebook](../notes.md)

This is a proof for review. It gives a structural statement under a bounded-characteristic hypothesis. A classical qualitative result is [D. G. Cantor, Power series with integral coefficients, Theorem 1](https://www.ias.edu/sites/default/files/Cantor%20-%20Power%20series%20with%20integral%20coefficients.pdf), which uses triangular operations on Hankel determinants. No priority claim is made here.

## Claim

Fix a finite $C$. Among all analytic functions $P$ on the unit disk with integer Taylor coefficients satisfying
$$
\sup_{0<r<1}\int_{\mathbb T}\log^+|P(rz)|\,dz\le C
$$
for probability Haar measure $dz$, every nonzero one is a quotient of two integer polynomials with both the number and absolute values of their nonzero coefficients bounded in terms of $C$ alone. The degrees need not be bounded.

In particular, for an integer polynomial modified by multiplication or division by finite cyclotomic products, a bound on the boundary integral of $\log^+|P|$ suffices. Such a rational function has no pole in the disk and its logarithms on circles tend to their boundary values in $L^1$, by factoring into linear factors. For a circle factor this follows for example from square summability of the coefficients of $\log(1-z)$. The positive logarithm is subharmonic, so its means are nondecreasing. All these rational functions have integer Taylor coefficients because the cyclotomic denominators have constant coefficient $\pm1$.

## Bounded analytic functions

Each such $P$ can be written $S/T$ with $T(0)=1$, $T$ zero-free and
$\|S\|_\infty,\|T\|_\infty\le M=e^C$.
Indeed the nonnegative subharmonic function $u=\log^+|P|$ has a positive harmonic majorant $H$ with $H(0)\le C$. Take a weak limit of the boundary measures $u(rz)\,dz$ along radii tending to one and use the Poisson formula on the radius-$r$ disks. If $A$ is analytic with $\operatorname{Re} A=H$ and $A(0)=H(0)$, set $T=\exp(A(0)-A)$ and $S=TP$. Both coefficient sequences have Euclidean norm at most $M$.

## Uniformity by an ultraproduct

Suppose no such uniform bounds exist. Take a sequence $P_j$ such that no representation has both bounds at most $j$. Write $P_j=S_j/T_j$ as above. Fix a nonprincipal ultrafilter $\omega$ on the positive integers and take the abelian group $G=\prod_\omega\mathbb Z$. Its elements are integer sequences identified when equal on a set belonging to $\omega$. For $a=[a_j]\in G$, let
$$
s(a)=\lim_\omega [z^{a_j}]S_j,\qquad t(a)=\lim_\omega [z^{a_j}]T_j,
$$
taking negative coefficients to be zero. These limits exist by boundedness. Both functions lie in $\ell^2(G)$ with norms at most $M$, since distinct elements of each fixed finite set have distinct representatives on a common set belonging to $\omega$. Write $\tau_a s(x)=s(x-a)$.

For every finite nonempty $F=\{a_1,\ldots,a_k\}\subset G$, the $2k$ vectors
$$
(\tau_{a_i}s,\tau_{a_i}t)_{i=1}^k
$$
have Gram determinant at least one. We give the proof because the lower bound is essential.

Consider the $2k$ formal Laurent series $z^{a_{i,j}}P_j, z^{a_{i,j}}$ in the corresponding order, where $a_{i,j}$ represents $a_i$. All columns are bounded below in exponent for each $j$. Form their integer coefficient matrix, selecting rows in increasing exponent order when they increase the row rank. If its column rank is $r$, these $r$ selected rows span all the rows. Multiplying every column by $T_j$ replaces each selected row by that row plus a combination of earlier selected rows, since $T_j(0)=1$. Consequently **every** $r$-column minor on those rows is unchanged. The new columns are the translates of $S_j,T_j$, so all these minors have absolute value at most $M^r$ by Hadamard.

If $r<2k$, choosing an invertible $r$-column minor and one additional column yields a nonzero integer relation among the original columns, with coefficients bounded by $M^r$, by Cramer's rule. The relation holds on all rows, not only the selected ones. Whenever the exponents are distinct and $P_j\ne0$, it gives a quotient of two nonzero Laurent polynomials each supported inside the chosen $k$ exponents. A common shift makes both polynomials ordinary. This contradicts the choice of $P_j$ once $j>\max(k,M^{2k})$. Hence the rank is $2k$ on a set belonging to $\omega$.

The $2k$ selected row exponents therefore represent $2k$ distinct elements of $G$ (define them arbitrarily on the complementary set). Their minor after multiplication by $T_j$ has absolute value at least one because it equals a nonzero integer. Taking the ultralimit entry by entry gives a minor on those coordinates of the claimed translates of $s,t$, still of absolute value at least one. Its squared modulus is at most the Gram determinant, by orthogonal projection or Cauchy–Binet.

## Upper bound for the Gram determinant

Fix $0<\eta<1$. Choose a finite set $E\subset G$ containing zero outside which both $s,t$ have Euclidean norm at most $\eta$. Choose a finite nonempty $F\subset G$ with $|F+E|\le3|F|/2$. For instance, the group generated by $E$ is finitely generated and torsion-free, hence free abelian, and large boxes in a basis have this property. Write $k=|F|$.

Each of our $2k$ translates splits into a vector of norm at most $M$ supported on $F+E$ and a remainder of norm at most $\eta$. In the expansion of their exterior product, any term with more than $3k/2$ supported vectors vanishes by dimension. Each other term has norm at most $M^{2k}\eta^{k/2}$. Thus the volume, the square root of the Gram determinant, is at most
$$
2^{2k}M^{2k}\eta^{k/2}.
$$
Choosing $\eta<(4M^2)^{-2}$ contradicts the lower bound of one. This proves the claim.

## From sparse ratios to the logarithm

For completeness the uniform $L^2$ estimate on the logarithm has a short elementary proof. For a trigonometric polynomial $A$ with at most $k$ nonzero terms and a coefficient with modulus at least one, there are constants $c_k,\delta_k>0$ for which
$$
\big|\{t\in\mathbb R/\mathbb Z:|A(t)|<\varepsilon\}\big|\le c_k\varepsilon^{\delta_k}\quad(\varepsilon>0).
$$
For one term this is immediate. Suppose there are two or more, name the large coefficient first, and let $n_1,n_2$ be the first two frequencies. If the sublevel set $U$ has measure $b>0$, then $\int|U\cap(U-\tau)|\,d\tau=b^2$. The shifts with $|e^{2\pi i(n_1-n_2)\tau}-1|< b$ have measure at most $b/2$ by the chord inequality, and contribute at most $b^2/2$ to that integral. Some remaining shift has overlap at least $b^2/2$. The polynomial $(A(t+\tau)-e^{2\pi i n_2\tau}A(t))/b$ has one fewer term, a coefficient of modulus at least one, and modulus less than $2\varepsilon/b$ on the overlap. Induction gives $b^2/2\le c_{k-1}(2\varepsilon/b)^{\delta_{k-1}}$, as required.

With integer coefficients and bounded number and size of terms, the positive logarithm is uniformly bounded, and the negative logarithm has a uniform exponential tail by this estimate. Therefore the logarithm of the modulus of every such quotient has uniformly bounded $L^2$ norm on the circle. Applied to the balanced rational functions above and the second-moment argument in the project notes, this gives a gap under a uniform $L^1$ bound on the centered boundary logarithm. Indeed the positive logarithmic integral is at most this bound plus the logarithmic Mahler measure, which can be assumed small. A uniform way to arrange that bound by cyclotomic balancing remains missing.
