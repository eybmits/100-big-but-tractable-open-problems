# A necessary variance bound on arithmetic subsequences

[Technical notebook](notes.md) · [Integer logarithms](moments.md) · [Variance estimate](variance.md)

Let $P$ be an integer polynomial modified by arbitrary cyclotomic products and quotients as in [the variance estimate](variance.md). Remove any initial monomial and normalize $P(0)=1$. Write $h=\log M(P)>0$, $g=\log|P|-h$ and $G_n=2\widehat g(n)$ for $n>0$. For an integer $k\ge1$ put
$$
H=kh\prod_{p\mid k}(1+1/p)
$$
where $p$ runs over primes. For $0<H<c$ with a sufficiently small absolute $c>0$, we obtain
$$
\sum_{n\ge1}\left|\sum_{d\mid k}\frac{\mu(d)}d G_{kn/d}\right|^2
\gg \frac1H .
\tag{1}
$$
In particular for a prime $p$ with $(p+1)h<c$,
$$
\sum_{n\ge1}|G_{pn}|^2+p^{-2}\sum_{n\ge1}|G_n|^2\gg \frac1{ph}.
$$
Applying the basic variance bound directly to the polynomial of $p$th powers would give a bound of order $1/(p^3h)$ for the first sum alone. Here the subtraction of the lower-frequency coefficients matters.

## 1. Extracting integer data

Write $L_n=[z^n]\log P=\sum_{a\mid n}(a/n)c_a$, with integer $c_a$ by the [Euler expansion](moments.md). Put
$$
J_n=\sum_{d\mid k}\frac{\mu(d)}d L_{kn/d}
=\sum_{\substack{b\mid n\\(b,k)=1}}\frac1b c_{kn/b}.
\tag{2}
$$
For the equality, a given $c_j$ with $j\mid kn$ collects the multiplier $\sum_{d\mid\gcd(k,kn/j)}\mu(d)$, which vanishes unless $kn/j$ is coprime to $k$. Fix the part $a$ of $n$ supported on primes dividing $k$ and write $n=am$. Thus $m$ is coprime to $k$. On these indices $J_{am}=\sum_{b\mid m}c_{ka(m/b)}/b$, an ordinary integer Euler expansion in $m$. Applying the [cyclic group bound](variance.md) separately at each fixed $a$ gives
$$
|J_n|\le \sum_{d\mid n}\frac1d |J_{n/d}|^2 .
\tag{3}
$$

## 2. Analytic comparison

For $r\ge1$ form $P_r$ by raising each inverse root to the $r$th power in the factorization $P=\prod(1-\lambda z)^{\pm1}$. Its formal log coefficients are $r L_{rn}$. Let $B_r$ be the product of the normalized inside Blaschke factors for $P_r$. Its sup norm is $e^{rh}$ and $B_r(0)=1$. The formal log of $P_r/B_r$ has coefficients $r G_{rn}$ by expanding the normalized linear factors, including circle factors. Put
$$
E=\frac1k\sum_{d\mid k}\mu(d)\log B_{k/d},\qquad
B=\prod_{d\mid k,\,\mu(d)\ne0}B_{k/d},\qquad
A_n=\sum_{d\mid k}\frac{\mu(d)}d G_{kn/d}.
$$
Then $J=A+E$, $\|B\|_\infty=e^H$ and $\|B-1\|_2^2=e^{2H}-1$. The formal log $E$ cannot have square-summable coefficients. Indeed $\exp(kE)$ equals a quotient of finite Blaschke products with an interior zero. The zero of smallest modulus in $B_k$ comes from an original interior zero of minimal modulus, so it has modulus strictly smaller than any zero of $B_{k/d}$ for $d>1$. It survives cancellation. A square-summable logarithm would give an analytic and nonvanishing exponential throughout the disk.

Using $S_U V(z)=\int_0^z U(w)V'(w)\,dw$ formally, we have
$$
E=D-S_{B-1} E,\qquad
D=\frac1k\sum_{\substack{d\mid k\\\mu(d)\ne0}}\mu(d)S_{B/B_{k/d}}(B_{k/d}-1).
$$
By the [primitive estimate](lp.md) at the second power, the operators $S_{B/B_{k/d}}$ have bounded norm on $H^2$ since their multipliers are products of a subset of the factors of $B$. Each $\|B_{k/d}-1\|_2\ll\sqrt H$, and the number of divisors is at most $k$. Hence $\|D\|_2\ll\sqrt H$.

## 3. Crossing

Take the first prefix through $N$ on which the norm of $E$ exceeds the full sequence norm $\|A\|_2$. By Cauchy–Schwarz on the $D$ term and the residue-class Hilbert matrix estimate of [Section 2 of the variance argument](variance.md) on the convolution, uniformly in $i\ge1$,
$$
\sum_{d\le N/i}\frac{|E_{id}|}d\ll \sqrt H(1+\|A\|_2).
$$
By (3) and the strict crossing,
$$
\tfrac12\sum_{n\le N}|J_n|^2
<\Re\sum_{n\le N}J_n\overline{E_n}
\ll\sqrt H(1+\|A\|_2)\sum_{n\le N}|J_n|^2 .
$$
The sum on the left is positive since $J=A+E$ on the prefix. This proves (1).

The resulting constraints hold for many different $k$ at once. The sampled frequencies overlap, so adding the lower bounds without accounting for their multiplicities would be invalid. This prevents a direct deduction of a gap by summing (1).
