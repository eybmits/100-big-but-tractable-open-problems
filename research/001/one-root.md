# The endpoint for a Salem number

[Technical notebook](notes.md)

Take the minimal polynomial of a Salem number $\lambda=e^h>1$. We allow arbitrary finite products and quotients of cyclotomic polynomials as additional factors. Denote the resulting rational function by $P$, and set $g(t)=\log|P(e^{it})|-h$. Circle integrals use probability Haar measure. We obtain the following necessary growth rates as $h\to0^+$.

$$
\|g\|_1\gg\frac{\log(1/h)}{1+\log\log(1/h)},\qquad
\|g\|_2^2\gg\frac{\log(1/h)}h .
\tag{1}
$$

The implied constants are absolute. No statement about the existence of a sequence with $h\to0$ is intended. A uniform upper bound for even the first norm after choosing the extra factors would suffice to prove the Salem gap. This upper bound remains missing.

## 1. A phase fixed by integrality

Use the notation of [the general argument](moments.md). With one zero $\lambda^{-1}$ in the disk,
$$
B(z)=\frac{1-\lambda z}{1-\lambda^{-1}z},
\quad E_n=-a(n),\qquad a(x)=\frac{e^{hx}-e^{-hx}}{x}.
$$
With $G_n=2\widehat g(n)$ and $(Uw)_n=\sum_{d\mid n}\mu(d) w_{n/d}/d$, the integral exponents give
$$
(UG)_n-(Ua)_n\in\mathbb Z .
\tag{2}
$$
This is where using the formal logarithm and the boundary logarithm together matters. Since the coefficients of $P$ are real, $G_n$ is real.

## 2. A block for the first norm

Let $Y=\log(1/h)$ and take the large solution $x_0$ of $e^{hx_0}/x_0=1/h$. It exists for sufficiently small $h$, with $h x_0\sim2Y$ by taking logarithms. Let $I$ be the consecutive integers from $\lceil x_0\rceil$ through $\lceil x_0\rceil+\lfloor1/h\rfloor-1$, and $N=|I|$. Uniformly for $n\in I$,
$$
|(Ua)_n-a(n)|\le \frac{e^{hn/2}}{n}
+\frac{C n^{1/6}e^{hn/3}}{n}=o(1).
\tag{3}
$$
Indeed the $d=2$ term is $O(Y^{-1/2})$. For all $d\ge3$ use $\tau(n)\ll n^{1/6}$, giving a total $O(h^{1/6}Y^{-1/2})$. The elementary divisor bound follows by bounding $k+1\le p^{k/6}$ at all sufficiently large primes and absorbing the finitely many remaining prime-wise suprema.

Write $e(t)=\exp(2\pi i t)$. For every real $\theta$,
$$
\left|\sum_{n\in I}e(a(n)+n\theta)\right|\ll h^{-1/2}.
\tag{4}
$$
Indeed, $a''(x)\asymp h$ on this interval extended by two on either side, by differentiating $e^{hx}/x$ twice and using $hx\to\infty$. The negative exponential has negligible second derivative. The phase increments are increasing, spaced by at least $c h$, with bounded total range. The increments within $\sqrt h$ of integers account for $O(h^{-1/2})$ summands. On each of the boundedly many remaining runs lying between consecutive integers, summation by parts using $(1-e(\Delta_n))^{-1}=\tfrac12+\tfrac i2\cot(\pi\Delta_n)$ costs $O(h^{-1/2})$, by monotonicity of the cotangent. This proves (4).

Set $K=1+2\|g\|_1$. We may assume $K\le Y$ or the first assertion is immediate. Truncate $UG$ to the summands with $d\le D=\lceil 1000K\rceil$, calling the result $b_n$. Since $|G_j|\le K$,
$$
\frac1N\sum_{n\in I}|b_n-(UG)_n|
\le K\sum_{D<d\le\max I}\frac1d\left(\frac1d+\frac1N\right)
\le \frac K D +\frac{K(1+\log\max I)}N .
$$
Thus by (2), (3) and $|e(s)-1|\le2\pi|s|$,
$$
\left|\sum_{n\in I}e(a(n)-b_n)\right|\ge N/2
$$
for all sufficiently small $h$.

The $b_n$ are Fourier coefficients of a finite signed measure of total variation at most $K(1+\log D)$. For the term at $d$, lift the measure $2g(t)\,dt$ equally to the $d$th roots of its circle argument. This gives Fourier coefficient $G_{n/d}$ when $d\mid n$, zero otherwise. Now expand $e(-b_n)$ in its exponential series. The $j$th powers of $b_n$ are coefficients of the $j$th convolution powers of this measure. Using (4) term by term, with the point mass at zero for $j=0$, gives
$$
N/2\ll h^{-1/2}\exp(2\pi K(1+\log D)).
$$
Taking logarithms yields $Y\ll K(1+\log K)$, proving the first assertion of (1).

## 3. A longer block for the second norm

Put $R=Y/h$ and take $J$ to be the integers in $[5R/4,3R/2]$. Here $a(x)\to\infty$ uniformly, $a'(x)\sim h a(x)=o(1)$ uniformly, and $a$ increases. Again $(Ua)_n=a(n)+o(1)$ throughout, since $\tau(n)\ll n^{1/6}$ and $n^{-5/6}e^{hn/2}=o(1)$.

For a positive proportion of $n\in J$ the distance from $a(n)$ to the integers is at least $1/4$. To see this, partition the range of $a$ by its integer levels. On any complete unit range $[j,j+1]$ the derivative is asymptotic to $hj$ uniformly, since the minimum $j$ tends to infinity. Thus the middle half of each range occupies a proportion $1/2+o(1)$ of its preimage, also when counting integers since the shortest such preimage tends to infinity. The two incomplete ranges each have length $O(1/(h\min_J a))=o(R)$.

By (2), $\sum_{n\in J}|(UG)_n|\gg R$. On the other hand
$$
\sum_{n\in J}|(UG)_n|
\le \sum_{m\le 3R/2}|G_m| \sum_{d:\,md\in J}\frac1d
\ll \sqrt R\,\|g\|_2 .
$$
The inner harmonic sum is bounded absolutely since its endpoints are in a fixed ratio, and the last bound uses Parseval. This proves the second assertion of (1).
