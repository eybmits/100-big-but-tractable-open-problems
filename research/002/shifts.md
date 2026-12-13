[Technical notebook](notes.md) · [Least-shift scan](scan.md)

# Completing every small admissible denominator at once

The [scan](scan.md) asks for one successful shift $c=4x-p$. Here we ask for success at **all** small shifts compatible with the prime, and count the completions at each one.

Write $\tau$ for the number of positive divisors and $\varphi$ for Euler's totient. Put

$$
 \alpha_0=\frac49-\frac{\sqrt3}{3\pi}=0.2606\ldots
$$

**Partial theorem.** Let $0<\alpha<\alpha_0$. There is an $\eta>0$ such that, outside $O_\alpha(X/(\log X)^{1+\eta})$ primes $p\le X$, the following holds simultaneously for every

$$
 3\le c\le(\log X)^\alpha,\qquad c\equiv-p\pmod4.
$$

Put $x=(p+c)/4$. Among unordered solutions of $4/p=1/x+1/y+1/z$ with this $x$, the Type I and Type II counts are respectively

$$
 \frac{\tau(x^2)}{\varphi(c)}\big(1+O_\alpha((\log X)^{-\eta})\big),
 \qquad
 \frac{\tau(x^2)}{2\varphi(c)}\big(1+O_\alpha((\log X)^{-\eta})\big).
 \tag{1}
$$

Both types therefore occur at every one of these shifts for almost all primes. The assertion also holds in any fixed reduced prime progression, in the sense of relative density one. The exceptional set can contain arbitrarily large individual primes.

For context, [Dahan, §2](https://arxiv.org/abs/2608.24035) gives divisor tests for a prescribed denominator. [Work on fixed shifts and odd quadratic characters](https://hexagonmath.org/pdf/2612.00589v2) gives finer estimates for failures at a fixed shift on $p\equiv1\bmod24$. Our aim is uniformity in a growing range and relative estimates for the counts.

## 1. Count the two types

Ignore $p\le\sqrt X$, so $3\le c<p$ and $(c,px)=1$. The [two-factor identity](scan.md) gives $(cy-px)(cz-px)=p^2x^2$. Both $y$ and $z$ exceed $px/c>x$. In Type I precisely one factor on the left contains $p^2$, so naming it first gives exactly one divisor $d\mid x^2$ with $4d\equiv-1\bmod c$. In Type II both factors have a single $p$, and we get $d\mid x^2$ with $d\equiv-x\bmod c$. These divisors are paired by $d\mapsto x^2/d$. There is no fixed point since $d=x$ would force $c\mid2x$. Conversely each divisor gives a solution of the asserted type, by the formula for $y,z$ in the scan. Thus we need equidistribution of divisors of $x^2$ in the unit group modulo $c$.

## 2. Bound a nonprincipal character on divisors

Write $L=\log X$, take a small fixed $0<\delta<1$, and put

$$
 Y=\exp(L^\delta),\qquad z=\exp\left(\frac{L}{(\log L)^2}\right).
$$

For a nonprincipal character $\chi\bmod c$ of exact order $j\ge2$ put

$$
 H_\chi(p,c)=\left|\frac1{\tau(x^2)}\sum_{d\mid x^2}\chi(d)\right|,\qquad
 h(u)=\frac{|1+2\cos u|}{3},\qquad
 \mu_j=\frac1j\sum_{i=0}^{j-1}h(2\pi i/j).
$$

At a prime $r$ dividing $x$ exactly once, the absolute value of the local factor is $h(\arg\chi(r))$. Every other local factor is at most one. Exclude primes for which some $r>Y$ has $r^2\mid p+c$ for any $c\le L^\alpha$. Even counting integers, their number is $O(L^\alpha(X/Y+\sqrt X))$ by summing $X/r^2+1$ up to $\sqrt{2X}$. This is negligible at every fixed logarithmic precision.

Write $g_r=1-h(\arg\chi(r))$ for primes $Y<r\le z$. The sum of $H_\chi(p,c)$ over the remaining primes with $c\equiv-p\bmod4$ is at most

$$
 \sum_{n\le X}\prod_{r\le z}(1-U_r(n)),\qquad
 U_r(n)=\mathbf1_{r\mid n}+\mathbf1_{r>Y}\,g_r\,\mathbf1_{r\mid n+c},
 \tag{2}
$$

where the product is over primes and the second term is zero for $r\le Y$. Indeed every prime under consideration exceeds $z$, and the product retains just the local factors from $(Y,z]$. For $r>Y>c$ the two excluded classes are distinct. Hence $0\le U_r\le1$ and its uniform residue mean is

$$
 u_r=\frac{1+\mathbf1_{r>Y}g_r}{r}.
$$

For completeness truncate the inclusion-exclusion expansion in (2) at the even degree $k=2\lceil100\log L\rceil$. It is a pointwise upper bound by Bonferroni, applied for each $n$ to independent events of probabilities $U_r(n)$. Every product of $i$ distinct factors $U_r$ expands into at most $2^i$ weighted classes modulo the product of those primes, with coefficients at most one. Thus replacement by $X$ times the product of the means costs at most $(k+1)(2z)^k=X^{o(1)}$ in total, by the Chinese remainder theorem. The corresponding truncated expression for the means exceeds $\prod(1-u_r)$ by at most

$$
 \frac{(\sum_{r\le z}u_r)^{k+1}}{(k+1)!}\ll L^{-10},
$$

by the next Bonferroni bound and $\sum u_r\le 2\log\log z+O(1)$.

For $s\ge Y$ we have $c\le(\log s)^{\alpha/\delta}$. By the [Siegel–Walfisz theorem](https://arxiv.org/pdf/1403.4085#page=12), Theorem 5.4 there, and partial summation,

$$
 \sum_{Y<r\le z}\frac{g_r}{r}
 =(1-\mu_j)(\log\log z-\log\log Y)+o(1),
$$

uniformly. Indeed the character takes all $j$ values of its image equally often on the unit group. In passing from the von Mangoldt sum to reciprocal primes, the contribution from higher powers above $Y$ is negligible and the error per class is at most a polynomial in $\log Y$ times $\exp(-C\sqrt{\log Y})$, which absorbs the sum over at most $L^\alpha$ classes. Since $\sum_{r\le z}1/r=\log\log z+O(1)$, (2) is at most

$$
 X L^{-1-(1-\delta)(1-\mu_j)+o(1)}.
 \tag{3}
$$

## 3. Sum over the orders

We have $\mu_2=2/3$. For $j>2$, the mean of $h^2$ over these roots of unity is $1/3$ by orthogonality, so $\mu_j\le1/\sqrt3$. Also the Riemann sums give

$$
 \lim_{j\to\infty}\mu_j
 =\frac1{6\pi}\int_0^{2\pi}|1+2\cos u|\,du
 =\frac19+\frac{2\sqrt3}{3\pi}=1-2\alpha_0.
$$

Fix a large integer $J$. For odd $c$ the number of characters of order at most $J$ is at most $\sum_{j\le J} j^{\omega(c)}$, by the cyclic group at each odd prime power. Here $\omega(c)$ counts distinct prime factors. This bound is $L^{o(1)}$ uniformly in $c\le L^\alpha$, since $\omega(c)!\le c$. Thus there are at most $L^{\alpha+o(1)}$ pairs $(c,\chi)$ of bounded order, and at most $L^{2\alpha}$ of larger order.

Choose $\delta$ small and then $J$ large enough that

$$
 \alpha<(1-\delta)/3,\qquad
 2\alpha < (1-\delta)\inf_{j>J}(1-\mu_j).
$$

Summing (3) over the two groups costs $O(XL^{-1-2\eta})$ for some $\eta>0$. By Markov's inequality, except on the claimed number of primes, even the sum of all the relevant $H_\chi(p,c)$ is at most $L^{-\eta}$. At any unit residue modulo any of the admissible $c$, character orthogonality now shows that the divisor count differs from $\tau(x^2)/\varphi(c)$ by at most $L^{-\eta}$ times that main term. Applying §1 proves (1).

This is a simultaneous statement with a small exceptional **set of primes**. It provides no cutoff at which every prime must be represented.
