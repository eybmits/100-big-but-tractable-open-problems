# Bounded first moments with several interior roots

[Technical notebook](notes.md)

We use the notation of [the general argument](moments.md). Let $P$ have integer coefficients, constant term one and at most $r$ zeros in the open unit disk with multiplicity, for fixed $r$. We may multiply by a finite rational product of cyclotomic factors. Let $h=\log M(P)>0$ and $g(t)=\log |P(e^{it})|-h$. The first norm uses probability Haar measure. We claim, as $h\to0^+$,
$$
1+\|g\|_1\gg_r\frac{\log(1/h)}{(1+\log\log(1/h))}.
\tag{1}
$$
In particular, bounded first norm suffices for a gap when the number of interior roots stays bounded. Reversing the original polynomial gives the analogous implication for boundedly many exterior roots, as its leading coefficient has modulus one when $h$ is small enough. The one-root argument [here](one-root.md) has a simpler proof and a stronger second-moment bound. This proof does not provide a uniform bound when $r$ grows.

## 1. The fixed phase from the inside zeros

Write the $k\le r$ interior zeros as $\beta_j=\exp(-t_j-2\pi i\theta_j)$ with $t_j>0$, set $t=\max t_j$, $Y=\log(1/t)$ and write $e(v)=\exp(2\pi i v)$. Then $t\le h=\sum_j t_j\le rt$. We may restrict attention to sufficiently large $Y$ depending on $r$. By the Blaschke factorization and integral exponent calculation in [the general argument](moments.md), for $n\ge1$ we have
$$
a_n=\frac1n\sum_{j=1}^k e(n\theta_j)(e^{nt_j}-e^{-nt_j}),\qquad
(UG)_n-(Ua)_n\in\mathbb Z,
\quad G_n=2\widehat g(n),\quad (Uv)_n=\sum_{d\mid n}\frac{\mu(d)}d v_{n/d}.
\tag{2}
$$
All these quantities are real by conjugation. We exhibit a long progression on which $e((Ua)_n)$ has cancellation against every linear phase. If $\|g\|_1$ is too small, the identical sequence $e((UG)_n)$ is too easy to approximate by a Fourier transform of bounded mass for this to be possible.

## 2. A progression on which the phase acquires curvature

Take $D=12r$. Set $A=\operatorname{lcm}(1,\ldots,D)$, $L=\lfloor t^{-1/(2r+2)}\rfloor$ and $\rho=1/L$. The box principle applied to the multiples $0,\ldots,L^k$ of the vector $(\theta_j)$ modulo one gives $1\le b\le L^k$ with $\|b\theta_j\|\le1/L$ for every $j$. For $q=Ab$ and $d\le D$ this implies
$$
qt=o_r(\rho),\qquad \|q\theta_j/d\|\le A\rho .
$$
Here $\|\cdot\|$ denotes distance to the nearest integer. Choose $N$ to be the smallest integer at least $5Y/t$ with $N\equiv 1\pmod q$. Then $Nt=5Y+o(1)$. For some integer $n_*=lN$, $1\le l\le k$, we have
$$
\left|\sum_j e(n_*\theta_j)e^{n_*t_j}\right|\ge c_r e^{n_*t}.
$$
Indeed $z_j=e(N\theta_j)e^{N(t_j-t)}$ are in the closed disk and at least one lies on the boundary. Their first $k$ power sums cannot all vanish by Newton's identities, and compactness supplies a positive lower bound for their maximum.

Use only divisors $d\le D$ in $Ua$, denoting this truncation by $U_Da$. For $1\le n\le rN$,
$$
|(Ua)_n-(U_Da)_n|\le 2rt\,e^{rNt/D}(1+\log(rN))=o(1)
\tag{3}
$$
by $2\sinh x\le2x e^x$ for $x\ge0$. At $n_*$ the $d=1$ contribution dominates all the others, since the negative exponentials contribute at most $k/n_*$ and the $2\le d\le D$ terms together contribute $O_r(e^{n_*t/2}/n_*)$. Hence
$$
|(U_Da)_{n_*}|\gg_r t^{-4}/Y.
\tag{4}
$$

Pick $n_0\equiv n_*\pmod q$ in $[1/t,2/t]$, possible since $qt=o(1)$. Write $n(x)=n_0+qx$, $x_*=(n_*-n_0)/q$. All divisibility conditions $d\mid n(x)$ for $d\le D$ are fixed at integer $x$. Interpolate $(U_Da)_{n(x)}$ by the smooth function
$$
F(x)=\frac{1}{n(x)}
\sum_{\substack{d\le D\\d\mid n_0}}\mu(d)
\sum_j e(n_0\theta_j/d)e(\eta_{jd}x)
\left(e^{t_j n(x)/d}-e^{-t_j n(x)/d}\right),
$$
where $\eta_{jd}$ is the representative of $q\theta_j/d$ in $(-1/2,1/2]$. It is real by conjugation, also for negative real zeros, since $A\rho<1/2$ eventually. Its numerator is a sum of at most $2rD$ exponentials of exponents $O_r(\rho)$.

For $0\le x\le 2/\rho$, $n(x)\asymp 1/t$ and the exponentials in the numerator have bounded modulus. Differentiating gives $|F^{(j)}(x)|\ll_r t\rho^j$ for $0\le j\le2$. Yet by (4), $|F(x_*)|\gg_r t^{-4}/Y$, with $x_*\ll_r Y/t$. Taylor's formula implies $|F''|$ must reach $\rho$ before $x_*$. Let $x_1$ be the first such point. We have $x_1>2/\rho$.

The function
$$
H(v)=\frac{n(x_1+v/\rho)^3}{n(x_1)^3}\frac{F''(x_1+v/\rho)}{\rho},\quad -1\le v\le0,
$$
has $|H|\le1$ and $|H(0)|=1$. It is a sum of at most $2rD$ exponentials with bounded exponents times polynomials of degree at most two, by differentiating $F$. Thus $\|H'\|_\infty\ll_r1$. For completeness, each summand is annihilated by $(d/dv-\gamma)^3$ for its exponent $\gamma$. Taking the product and padding with zero exponents gives a monic differential equation of fixed order and bounded coefficients. Its companion matrices lie in a bounded set. If the vector of initial derivatives of orders below that order were unbounded, divide by its norm and take a subsequence with convergent matrices and unit initial vectors. Continuity of the matrix exponential gives a limiting solution with identically zero first component on $[-1,0]$ and a unit vector of derivatives at zero, a contradiction. Bounded initial vectors also bound the derivative throughout the interval.

It follows that $F''$ has constant sign and $\rho/2\le |F''|\le \rho$ on $[x_1-c_r/\rho,x_1]$ for a constant $0<c_r\le1$. Indeed the prefactor involving $n$ in $H$ is positive and at most one. Let $I$ be the block of integers $x$ with their cells $[x,x+1]$ in this interval. Then $|I|\asymp_r1/\rho$ and
$$
\sup_\theta\left|\sum_{x\in I}e(F(x)+\theta x)\right|\ll_r \rho^{-1/2}.
\tag{5}
$$
The phase increments are monotone with total range at most one and consecutive gaps at least $\rho/2$. Discard the $O(\rho^{-1/2})$ within $\sqrt\rho$ of integers. On each remaining run between consecutive integers, summation by parts gives $O(\rho^{-1/2})$ using the monotone imaginary part of $(1-e(\Delta))^{-1}$ and its $O(\rho^{-1/2})$ modulus. There are a bounded number of runs, as in [the single-root argument](one-root.md).

## 3. Transferring cancellation to a bound on the boundary logarithm

Put $K=1+2\|g\|_1$. We may assume $K\le Y$. Set $R=\lceil 1000 r K\rceil$. Since $n_*=lN$ and $N\equiv1\pmod q$, we have $\gcd(n_0,q)=\gcd(n_*,q)\le r$. Thus $d\mid n(x)$ is possible only if $\gcd(d,q)\le r$, and in that case there are at most $1+r|I|/d$ solutions in $I$. Consequently
$$
\frac{1}{|I|}\sum_{x\in I}|(UG)_{n(x)}-(U_RG)_{n(x)}|
\le K\left(\frac r R+\frac{1+\log(rN)}{|I|}\right)\le 1/1000+o(1).
$$
The truncated coefficients $b_n=(U_RG)_n$ are Fourier coefficients of a signed measure of total variation at most $K(1+\log R)$, by the root-lifting construction in [the single-root argument](one-root.md).

By (2), (3), the averaged tail bound and $|e(s)-1|\le2\pi|s|$, the modulus of the sum of $e(F(x)-b_{n(x)})$ over $x\in I$ is at least $|I|/2$ eventually. Expand $e(-b_{n(x)})$ in its exponential series. Each power of $b$ comes from the corresponding convolution power of the measure, and its Fourier character restricted to $n(x)=n_0+qx$ is a linear phase in $x$ times a constant of modulus one. Applying (5) term by term gives
$$
|I|/2\ll_r \rho^{-1/2}\exp(2\pi K(1+\log R)).
$$
As $\log(1/\rho)\sim Y/(2r+2)$, this forces $K\gg_r Y/(1+\log Y)$, which proves (1).
