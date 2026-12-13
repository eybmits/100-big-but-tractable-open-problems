[Technical notebook](notes.md) · [Counts at prescribed shifts](shifts.md)

# Many completions at one prescribed shift

Let $K,c,F$ be fixed positive integers with $(K,c)=1$. Fix a unit class $b\bmod F$ with $b\equiv-c\bmod (F,K)$. Here $(F,K)$ denotes the greatest common divisor. Define $\theta=0.4736$.

**Partial theorem.** For every sufficiently large $X$ there are at least $X^{1-\theta-o(1)}$ primes $p\le X$ in the class $b\bmod F$ for which $x=(p+c)/K$ is integral and

$$
 \frac Kp=\frac1x+\frac1y+\frac1z
$$

has at least

$$
 \exp\left((\theta\log3-o(1))\frac{\log X}{\log\log X}\right)
$$

distinct unordered completions **of each type**. In Type I precisely one denominator is a multiple of $p$ and in Type II precisely two are. The $o(1)$ terms are for fixed input data. The compatibility hypotheses hold, for example, for $K=4,c=3,b=1,F=840$.

[Elsholtz and Planitzer, Theorem 4](https://arxiv.org/pdf/1805.02945#page=4) obtain an infinite sequence in each reduced progression with lower coefficient $5\log2/(12\,\mathrm{lcm}(K,F))$ for the total count and point to Harman's exponent. Here we use divisors of a **square** and reserve finitely many prime factors to adjust their residues. This removes the dependence of the main coefficient on the progression. We give a proof as an application of an existing prime distribution theorem. We have not established priority.

## 1. From many prime factors to many completions

For every unit residue $u\bmod c$ choose a different fixed prime $s_u\equiv u\bmod c$ not dividing $KF$, by Dirichlet's theorem. For $c=1$ take one fixed prime avoiding $KF$. Let $S$ be the product of these primes and $D=S\,\mathrm{lcm}(K,F)$. For a squarefree $R$ coprime to $cD$ prescribe

$$
 p\equiv b\bmod F,\qquad p\equiv-c\bmod KSR .
$$

This specifies a single reduced residue modulo $DR$. For $p>c$ sufficiently large, $p\nmid x$, $(c,px)=1$, and $SR\mid x$. Every divisor $d_0\mid R^2$ can be multiplied by one $s_u$ so the result $d$ lies in any desired unit class modulo $c$. The $3^{\omega(R)}$ products for a prescribed class are distinct, since $(R,S)=1$. Here $\omega(R)$ counts distinct prime factors.

As in the [binary split](scan.md), each $D_1\mid (px)^2$ with $D_1\equiv-px\bmod c$ gives a solution, by taking $cy=px+D_1$ and $cz=px+(px)^2/D_1$. For Type I use $D_1=p^2d$ with $Kd\equiv-1\bmod c$. For Type II use $D_1=pd$ with $d\equiv-x\bmod c$. Indeed $p\equiv Kx\bmod c$ and the factors have the required powers of $p$. Moreover $y,z>px/c>x$. Exchanging $y,z$ costs at most a factor two. Thus it remains to choose $R$ and find primes in the indicated progression.

## 2. Selecting a smooth modulus

We use Harman's theorem in the form stated by [Fan and Pollack, Proposition 3.1](https://arxiv.org/pdf/2510.14167#page=7). There is an absolute $\xi>0$. For fixed $\eta>0$ the lower bound

$$
 \pi(X;d,a)\gg_\eta X/(\varphi(d)\log X)
$$

holds for all sufficiently large $d<X^\theta$ and $(a,d)=1$, provided every prime factor of $d$ is less than $d^\xi$ and no primitive Dirichlet character of conductor dividing $d$ has a zero with

$$
 \Re s>1-(\log d)^{-3/4},\qquad
 |\Im s|\le\exp(\eta(\log d)^{3/4}).
 \tag{1}
$$

To arrange this, write $L=\log X$, $Y=100L$ and take

$$
 k=\left\lfloor\frac{\theta L-\log D-1}{\log(2Y)}\right\rfloor.
$$

Form $R$ by choosing $k$ distinct primes in $(Y,2Y]$. For every choice, $d=DR<X^\theta$, $\log d\sim\theta L$, $k\sim\theta L/\log L$, and the smoothness requirement holds. By the prime number theorem the pool has size asymptotic to $100L/\log L$.

Fix $C>(2/\theta)^{3/4}$. It suffices to exclude primitive characters with conductors dividing $d$ which have a zero with $\Re s>1-CL^{-3/4}$ and $|\Im s|\le \exp(\eta L^{3/4})$. We use the zero-free region with at most one exception and the log-free density bound in [Montgomery and Vaughan, §28.7, Theorem 28.14](https://personal.science.psu.edu/rcv4/571s25/Vol3.pdf#page=224). In their notation the parameter $T$ bounds both the conductors and the heights.

* Take $T_0=\exp(\eta L^{3/4})$. With $\eta$ a sufficiently small fixed positive constant the strip is inside the zero-free region for conductors at most $T_0$, apart from at most one real zero. Its conductor cannot divide the fixed $D$ for large $X$, since the finitely many fixed characters have no real zeros tending to one. If it can divide some $DR$, remove one of its prime factors in the pool before choosing $R$.
* For conductors $T_0<f\le X$ the number of offending conductors is $\le\exp(O(L^{1/4}))$ by the same theorem with $T=X$. If $f\mid DR$ is possible, $f/(f,D)$ is a product of at least $(\log T_0-\log D)/\log(2Y)$ distinct pool primes. Choose $R$ uniformly from the remaining $k$-element selections. Any prescribed $j$ primes have probability at most $2^{-j}$ of being selected together, since $k$ is below half the pool size. The union bound for all these conductors is at most
  $$
  \exp\big(O(L^{1/4})-\Omega(L^{3/4}/\log L)\big)=o(1).
  $$

Consequently some choice meets (1). Harman's estimate yields the claimed number of primes. All of them satisfy $p\ge KSR-c$, so they grow with $X$. Section 1 gives at least $3^k/2$ completions of each type. This proves the theorem.

The construction chooses the primes. In particular it cannot certify a solution at an arbitrary $p$.
