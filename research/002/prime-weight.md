[Technical notebook](notes.md) · [Moment bound](moments.md)

# Keeping the prime density in the moment bound

The [moment argument](moments.md) transfers from random residues to all integers. To bound the number of primes in $(X/2,X]$ we can save a factor of $\log X$ by applying a Selberg upper-bound sieve. We leave out the entire interval of large witness primes when forming the sieve. This preserves the conditional independence in the moment argument. Here is a proof including the sieve weights.

## Hypotheses

Write $Z=e^t$ and let $\mathcal L$ be the primes in $(Z^{9/10},Z]$. Put $P_{\mathcal L}=\prod_{\ell\in\mathcal L}\ell$ and let $M$ be coprime to $P_{\mathcal L}$. Let $D(n)$ be a real linear combination of residue class indicators with sum of absolute coefficients at most $Z^2$, all moduli dividing $M P_{\mathcal L}$. Suppose that for a uniform random residue $n$ modulo $M P_{\mathcal L}$ we have

$$
 \mathbb E\big(D(n)^{2k}\mid n\bmod M\big)\le (C k t^d)^k
 \qquad(1\le k\le t^d)
$$

for every conditioning class, where $d$ is a fixed positive integer. In [§4 of the moment argument](moments.md), $d=3$, $M$ is the least common multiple of the $mq$, and the proof of (7) gives this conditional bound before averaging.

## Sieve weights

Set $R=\lfloor X^{1/32}\rfloor$. Let $\mathcal D$ be the squarefree integers up to $R$ with no factor in $\mathcal L$. Put $G=\sum_{r\in\mathcal D}1/\varphi(r)$. Writing each integer as a square times a squarefree number, then separating the primes in $\mathcal L$ from the squarefree part, gives

$$
 \log R \le \sum_{n\le R}\frac1n
 \le \zeta(2)\prod_{\ell\in\mathcal L}(1+1/\ell)
                \sum_{r\in\mathcal D}\frac1r\ll G .
$$

The implied constant is absolute since $\sum_{Z^{9/10}<\ell\le Z}1/\ell=O(1)$ over primes by Mertens' estimate, uniformly in $Z\ge2$.

For $r,d'\in\mathcal D$ set

$$
 y_r=\frac{\mu(r)}{\varphi(r)G},\qquad
 \lambda_{d'}=d'\sum_{\substack{r\in\mathcal D\\d'\mid r}}
                        \mu(r/d')y_r,\qquad
 W(n)=\left(\sum_{\substack{d'\in\mathcal D\\d'\mid n}}\lambda_{d'}\right)^2 .
$$

Then $\lambda_1=1$, $|\lambda_{d'}|\le d'$ and $W(p)=1$ on primes $p>R$. Let $J$ be the least common multiple of the integers in $\mathcal D$. For a uniform residue modulo $J$, the identity $\gcd(a,b)=\sum_{r\mid a,\,r\mid b}\varphi(r)$ and Möbius inversion on the divisor-closed set $\mathcal D$ give

$$
 \mathbb E W
 =\sum_{a,b\in\mathcal D}\frac{\lambda_a\lambda_b}{\operatorname{lcm}(a,b)}
 =\sum_{r\in\mathcal D}\varphi(r)
   \left(\sum_{\substack{a\in\mathcal D\\r\mid a}}\frac{\lambda_a}{a}\right)^2
 =\sum_{r\in\mathcal D}\varphi(r)y_r^2
 =1/G\ll 1/\log X.
$$

## Transfer

Take a uniform residue modulo $\operatorname{lcm}(J,M)\prod_{\ell\in\mathcal L}\ell$. Conditional on the residue modulo $\operatorname{lcm}(J,M)$, the weight $W$ is fixed, and all the large prime coordinates remain independent and uniform. Hence

$$
 \mathbb E(WD^{2k})\ll (C k t^d)^k/\log X .
$$

In the expansion of $WD^{2k}$, every product of indicators is zero or a single residue class. Thus the counting error over $1\le n\le X$ is at most the sum of absolute coefficients, bounded by $R^4 Z^{4k}$ since $\sum_{a\in\mathcal D}|\lambda_a|\le R^2$. Nonnegativity gives

$$
 \sum_{X/2<p\le X}D(p)^{2k}
 \ll \frac X{\log X}(C k t^d)^k+X^{1/8}Z^{4k}.
$$

In particular, for fixed $c_0>0$ the number of primes in this interval with $|D(p)|\ge c_0t^d$ is at most

$$
 \frac X{\log X}\exp(-c_1 t^d)
 \qquad\text{if}\qquad
 t_0\le t\le b(\log X)^{1/(d+1)}
$$

for all sufficiently large $X$, with $c_1,b,t_0>0$ depending only on $c_0,C,d$. Indeed take $k=\lfloor\gamma t^d\rfloor$ with $0<\gamma<\min(1,c_0^2/(2C))$, $t_0$ large and $b$ small enough that $4\gamma b^{d+1}\le1/4$. The main term after division by $(c_0t^d)^{2k}$ is $O((X/\log X)2^{-k})$, and the remainder is $O(X^{3/8})$. The latter is negligible uniformly since $t^d=o(\log X)$ in this range.
