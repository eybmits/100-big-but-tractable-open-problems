[Problem 006](../../problems/006.md) · [Session](README.md) · [Source checks](notes.md) · [PDF](report.pdf)

# Why ordinary Chowla implies Möbius disjointness

**Candidate · Review incomplete.** The argument below deduces the full conclusion from the cited arithmetic input. The independent project review was interrupted before a verdict. Let $X$ be a nonempty compact metric space and $T:X\to X$ a continuous map of zero topological entropy. For every continuous $f:X\to\mathbb C$ we will show

$$
\lim_{N\to\infty}\sup_{x\in X}
\left|\frac1N\sum_{n=1}^N\mu(n)f(T^n x)\right|=0 .
$$

This implies the requested statement for every starting point. [Sarnak, Lecture 1, Conjecture 4 and Theorem 5](https://www.math.ias.edu/files/wam/2011/PSMobius.pdf) gives the question and the classical implication from Chowla. We present the argument via short blocks, using only Liouville shifts. See also [Tao’s account of the block argument](https://terrytao.wordpress.com/2012/10/14/the-chowla-conjecture-and-the-sarnak-conjecture/).

## Arithmetic input

Write $\lambda(n)=(-1)^{\Omega(n)}$, counting prime factors with multiplicity. For every fixed finite nonempty $S\subset\{0,1,2,\ldots\}$ we use

$$
\lim_{N\to\infty}\frac1N\sum_{n=1}^N\prod_{h\in S}\lambda(n+h)=0. \tag{1}
$$

This is [Vojdanovski, Theorem 1](https://hexagonmath.org/pdf/2612.02033v2#page=1) for the forms $n+h$ and weight one. Their slopes are positive and their roots are distinct. The [released proof of the shift theorem](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/Solution.lean#L12-L17) takes [Dirichlet GRH](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/Chowla/GRH/Statement.lean#L31-L47) as an explicit premise. The proposed source for that premise is [OpenAI’s primitive Dirichlet character theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L179-L182). The [verification notes](notes.md) compare their hypotheses and distinguish the external checks from the argument below.

## Short blocks

It suffices to treat real $f$ with $|f|\le 1$, by rescaling and splitting real and imaginary parts. Fix $\eta>0$. Choose a finite open cover of $X$ on each member of which $f$ has oscillation at most $\eta$. For $H\ge 1$ take a smallest subcover of its join over times $0,\ldots,H-1$. Write $M_H$ for its size. By zero topological entropy, $\log M_H=o(H)$ for this fixed cover.

Choose one point from each member of the subcover and record the $H$ values of $f$ along its orbit. Every orbit block is within $\eta$ in each coordinate of one of these words, because corresponding iterates lie in a common cover member.

Fix an integer $R\ge2$. Let $b_R(n)$ equal one if no prime $p\le R$ has $p^2\mid n$, and zero otherwise. This sequence has period $Q=\prod_{p\le R}p^2$. Multiply each recorded word coordinatewise by the block starting at each of the $Q$ phases of this periodic sequence. The resulting collection $W_H\subset[-1,1]^H$ has at most $QM_H$ words. In particular it approximates the block $\big(b_R(n+h)f(T^{n+h}x)\big)_{0\le h<H}$ for every $n$ and $x$, by using the point $T^n x$ and the appropriate phase.

## Cancellation against all words at once

For $w\in W_H$ put $Z_w(n)=\sum_{h=0}^{H-1}w_h\lambda(n+h)$ and let $E_N$ denote the average over $1\le n\le N$. For fixed $H$ and $t>0$, expand

$$
e^{tZ_w(n)}=\prod_{h=0}^{H-1}
\big(\cosh(tw_h)+\lambda(n+h)\sinh(tw_h)\big).
$$

By (1) every nonconstant term has limiting mean zero. Thus for either sign,

$$
\lim_{N\to\infty} E_N e^{\pm tZ_w(n)}
=\prod_h\cosh(tw_h)\le e^{Ht^2/2},
$$

where $\cosh u\le e^{u^2/2}$ follows by comparing their power series. Jensen's inequality and the bound of a maximum by a sum give

$$
\exp\!\left(t E_N\max_{w\in W_H}|Z_w(n)|\right)
\le \sum_{w\in W_H} E_N\big(e^{tZ_w(n)}+e^{-tZ_w(n)}\big).
$$

For fixed $R,\eta,H$ this sum is finite. Taking logarithms and the upper limit gives

$$
\limsup_{N\to\infty}\frac1H E_N\max_{w\in W_H}|Z_w(n)|
\le \frac{\log(2QM_H)}{tH}+\frac t2 .
$$

## Returning to the orbit

Put $a_n(x)=\lambda(n)b_R(n)f(T^n x)$. Shifting its average by $h$ changes it by at most $2h/N$. Average over $0\le h<H$ and approximate each block by its word. Uniformly in $x$,

$$
|E_N a_n(x)|\le \frac{H-1}{N}+\eta+
\frac1H E_N\max_{w\in W_H}|Z_w(n)|.
$$

First take the upper limit in $N$, then let $H\to\infty$ with $R,\eta,t$ fixed. The resulting bound is $\eta+t/2$. Letting $\eta$ and $t$ decrease to zero proves cancellation for the periodic approximation. No estimate uniform in a growing number of shifts is used.

Finally, $\mu(n)=\lambda(n)$ on squarefree integers and vanishes elsewhere. The approximation can differ only on multiples of a prime square with $p>R$. Hence for every $N$,

$$
E_N|\mu(n)-\lambda(n)b_R(n)|
\le \frac1N\sum_{R<p\le\sqrt N}\left\lfloor\frac{N}{p^2}\right\rfloor
\le\sum_{m>R}\frac1{m^2}\le\frac1R .
$$

The upper limit of the original supremum is therefore at most $1/R$ for every $R$. This proves the implication from (1).
