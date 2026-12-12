# Letting the number of exterior roots grow in the phase argument

[Technical notebook](../notes.md)

This supplements the [endpoint argument](../endpoint.md). Constants in the result below are absolute. It permits an increasing number of exterior roots, with a stated loss.

Let $P$ be an integer polynomial of Mahler measure between one and two. We can remove powers of $X$ and choose $P(0)=1$. Write $r\ge1$ for the number of roots in the open unit disk with multiplicity, $\beta_j=e^{-t_j}e(-\theta_j)$ for these roots with $e(x)=\exp(2\pi i x)$, and $t=\max_j t_j$. Write $h=\log M(P)=\sum_j t_j$ and $Y=\log(1/t)$. The result also holds for exterior roots upon reversing $P$. The boundary functions may be corrected by any signed cyclotomic factors as in the [moment argument](../moments.md).

Suppose the positive coefficients $G_n$ in the moment argument are Fourier coefficients of a complex measure of total variation at most $K$, with $K\ge1$. For example take $K=1+2\|g\|_1$ for the centered boundary logarithm $g$, or $K=1+2\pi\|D\|_1+4h$ for the centered [angular discrepancy](angular-gap.md) $D$. We obtain
$$
  \boxed{\,Y\ \ll\ rK(1+\log(rK))\,}.
$$
Thus even bounded first angular moments suffice for a gap when $r$ is fixed. With bounded $K$, a hypothetical sequence approaching one must satisfy $r\gg Y/(1+\log Y)$.

## Two elementary estimates

**Power sums.** If $|z_j|\le1$ for $1\le j\le r$ with equality for at least one, then
$$
 \max_{r\le l<2r}\left|\sum_j z_j^l\right|\ge (Cr)^{-r}.
$$
Rotate so that $z_1=1$ and set $s_m=\sum z_j^m$. The real part of $1+2\sum_{m=1}^L (1-m/(L+1))z^m$ is nonnegative on the disk by the Fejér kernel, and is $L+1$ at $1$. With $L=16r^2$, summing over $j$ shows that some $r\le m\le L$ satisfies $|s_m|\ge1/4$. Indeed the constant and first $r-1$ terms contribute at most $2r^2$, and if every remaining power sum were smaller their contribution would be at most $L/2$. Put $\epsilon=\max_{r\le l<2r}|s_l|$. The series $\sum_{i\ge0} s_{r+i}X^i$, multiplied by $\prod_j(1-z_jX)$, becomes a polynomial of degree less than $r$ whose coefficients have modulus at most $2^r\epsilon$. The inverse product has coefficients bounded by $\binom{i+r-1}{r-1}$, so all $s_m$ with $r\le m\le L$ have modulus at most $2^r\binom{L+r}r\epsilon\le(Cr)^r\epsilon$. This proves the estimate after increasing $C$.

**Derivative bound.** Let $H$ be an exponential polynomial on $[-1,0]$ annihilated by $\prod_{j=1}^m(d/dv-\gamma_j)$ with $|\gamma_j|\le C_0$. Then
$$
 \|H'\|_\infty\ll_{C_0}m^2\|H\|_\infty .
$$
Here is an elementary uniform proof. Put $R=2(1+C_0)m$, $a_j=H^{(j)}(0)$, and $A=\max_{j<m}|a_j|/R^j$. The constant-coefficient recurrence bounds $|a_j|\le AR^j$ for all $j$, since $(1+C_0/R)^m-1<1$. Truncate the Taylor series at $L=\lceil 1000 R\rceil$ to obtain $Q$. The value and derivative tails on $[-1,0]$ are at most $2A(1+R)(eR/L)^L$ by the factorial bound and the geometric tail.

The absolute coefficient sum of any polynomial of degree $\le L$ on this interval is at most $(4e)^L$ times its supremum norm. Indeed interpolate at $-j/L$ for $0\le j\le L$. Each Lagrange basis polynomial has coefficient sum at most $2^L L^L/(j!(L-j)!)$, and summing gives the claim. As $j!\le R^j$ for $j<m$, we have $A\le(4e)^L\|Q\|_\infty$. Thus the tails cost at most $\|Q\|_\infty/2$ by the chosen $L$, giving $\|Q\|_\infty\le 2\|H\|_\infty$. The polynomial Markov inequality on this interval gives $\|Q'\|_\infty\le 2L^2\|Q\|_\infty$, proving the estimate. For complex polynomials take a real part after rotating at a point of maximal derivative.

## Tracking the dependence on $r$

It suffices to rule out sequences with $Y/(rK(1+\log(rK)))\to\infty$. All limits in the rest of the proof are along such a sequence. In particular $r,K\le Y$ eventually and $r\log(2r)=o(Y)$. By formal integrality as in [Section 1 of the endpoint argument](../endpoint.md), with $\mu$ the Möbius function,
$$
 a_n=\frac1n\sum_{j=1}^r e(n\theta_j)(e^{nt_j}-e^{-nt_j}),\qquad
 (UG)_n-(Ua)_n\in\mathbb Z,\qquad
 (Uw)_n=\sum_{d\mid n}\frac{\mu(d)}d w_{n/d}.
$$
The sequences in this display are real. Use the fixed cutoff $D_0=32$, and set $A_0=\operatorname{lcm}(1,\ldots,D_0)$, $L=\lfloor\exp(Y/(2r+2))\rfloor$, $\rho=1/L$. By simultaneous approximation there is $1\le b\le L^r$ with $\|b\theta_j\|\le\rho$ for every $j$, where the norm denotes distance to the nearest integer. Thus $q=A_0 b$ satisfies $qt\le A_0 e^{-Y/2}=o(\rho)$, and $\|q\theta_j/d\|\le A_0\rho$ for $d\le D_0$.

Choose the least $N\ge5Y/(rt)$ with $N\equiv1\bmod q$, so $rNt=5Y+o(1)$. Apply the power sum estimate to $z_j=e(N\theta_j)e^{N(t_j-t)}$. At some $n_*=lN$, $r\le l<2r$, the growing sum in $a_{n_*}$ has modulus at least $\exp(n_*t-o(Y))$. In particular $5Y\le n_*t\le 10Y+o(1)$. The negative exponential terms and the contributions to $Ua$ from $2\le d\le D_0$ have total modulus $O(r e^{n_*t/2}/n_*)$. Writing $U_J$ for truncation to divisors at most $J$, it follows that
$$
  |(U_{D_0}a)_{n_*}|\ge \exp(4Y-o(Y)).
$$
For $n\le n_*$, the discarded tail is at most
$$
 2rt\,e^{n_*t/D_0}(1+\log n_*)=o(1)
$$
by $2\sinh u\le2u e^u$ for $u\ge0$.

Choose $n_0\equiv n_*\bmod q$ in $[1/t,2/t]$, put $n(x)=n_0+qx$, $x_*=(n_*-n_0)/q$, and let $\eta_{jd}$ be the representative of $q\theta_j/d$ closest to zero. The smooth real function
$$
 F(x)=\frac{1}{n(x)}
 \sum_{\substack{d\le D_0\\d\mid n_0}}\mu(d)
 \sum_{j=1}^r e(n_0\theta_j/d)e(\eta_{jd}x)
     \left(e^{t_j n(x)/d}-e^{-t_j n(x)/d}\right)
$$
interpolates $(U_{D_0}a)_{n(x)}$ at integer $x$. It is real by conjugation and the choice of $q$, including for negative real interior roots. On $0\le x\le2/\rho$ we have $n(x)\asymp1/t$, $qt=o(\rho)$ and $|F^{(j)}(x)|\ll rt\rho^j$ for $0\le j\le2$. Since $x_*\le (10Y+1)/t$, Taylor's formula and the lower bound at $x_*$ imply a first $x_1>2/\rho$ with $|F''(x_1)|=\rho$.

Set
$$
 H(v)=\frac{n(x_1+v/\rho)^3}{n(x_1)^3}\frac{F''(x_1+v/\rho)}{\rho},
 \qquad -1\le v\le0 .
$$
Then $|H(v)|\le1$ and $|H(0)|=1$. Multiplication by $n^3$ clears the denominators after two derivatives. The remaining exponential polynomial has at most $2rD_0$ terms with prefactors of degree at most two and absolutely bounded exponents, since $qt/\rho=o(1)$ and $|\eta_{jd}|\le A_0\rho$. The derivative bound above gives $\|H'\|_\infty\ll r^2$, with an absolute constant because $D_0,A_0$ are fixed. Hence on $[x_1-c/(r^2\rho),x_1]$, the derivative $F''$ has fixed sign and modulus between $\rho/2$ and $\rho$, for an absolute $0<c\le1$.

Let $I$ be the integers whose unit cells lie in this interval. Then $|I|\gg1/(r^2\rho)$, since $\log(1/\rho)\sim Y/(2r+2)\gg\log(2r)$ with ratio tending to infinity. The second derivative estimate yields
$$
 \sup_{\theta}\left|\sum_{x\in I}e(F(x)+\theta x)\right|\ll\rho^{-1/2}.
$$
Indeed the phase increments are monotone with total range at most one, spaced by at least $\rho/2$. Discard $O(\rho^{-1/2})$ increments within $\sqrt\rho$ of integers, then sum by parts on the bounded number of remaining runs as in [the one-root proof](../one-root.md).

Finally, $\gcd(n_0,q)=\gcd(l,q)\le2r$. Set $R=\lceil 4000 rK\rceil$. For each $d$, at most $1+2r|I|/d$ elements of $I$ satisfy $d\mid n(x)$, since the congruence requires $\gcd(d,q)\mid n_0$. Thus the average error in truncating $UG$ at $R$ is at most
$$
  K\left(\frac{2r}{R}+\frac{1+\log n_*}{|I|}\right)\le 1/1000+o(1).
$$
Here $Kr^2 Y\rho\to0$ because $Y/r$ dominates $\log(2rK)$ and also $\log Y=\log r+\log(Y/r)$. The preceding estimates and integrality imply
$$
 \left|\sum_{x\in I}e(F(x)-(U_RG)_{n(x)})\right|\ge |I|/2
$$
eventually. The coefficients $U_RG$ have a representing complex measure of norm at most $K(1+\log R)$, by lifting the measure for $G$ equally to all $d$th roots in the summand at $d$. Exponentiation gives a Fourier transform of norm at most $\exp(2\pi K(1+\log R))$, by the convolution series. Its harmonics restrict to linear phases on the progression. We conclude
$$
  \frac1{r^2\rho}\ll \rho^{-1/2}\exp(2\pi K(1+\log R)).
$$
Taking logarithms contradicts $Y/(rK(1+\log(rK)))\to\infty$. This proves the bound.
