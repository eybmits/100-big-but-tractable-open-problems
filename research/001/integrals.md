# Exact checks for small primitive phase relations

[Technical notebook](notes.md)

[Main theorem](limits.md) · [Two-dimensional estimate](phase.md)

This note verifies the last finite step of [the phase argument, equation (2)](phase.md). All code runs with Python 3.10 or later using integers and rational numbers.

```sh
python3 limits.py
python3 weighted.py
```

The scripts enumerate $2\le r\le9,\ 1\le s\le r,\ 0\le t\le s$, with $\gcd(r,s,t)=1$. For $2\le C\le12$ they impose $r\ge s+t$, which also implies $s<r$ for primitive relations with $r\ge2$ in this range. They omit $(2,1,1)$ and the unweighted case $(4,3,3,\pi)$ already handled analytically. With $\beta=b\pi/2$, the choices are $b=0,2$ and additionally $b=1$ for odd $r+s+t$, since $b=3$ gives the same cosine factors as $b=1$.

## 1. Truncation error

Take $N\in\{144,324,676,1600\}$, $J=\lfloor N/r\rfloor$ and $H=rJ$. Retain $1\le j\le J$. The tail after (4) of the phase argument is bounded by
$$
\begin{cases}
2.1/(r\sqrt H),&C=1,\\
(5.6+2.2C)/(r\sqrt H),&C\ge2 .
\end{cases}
$$
Indeed, the bounds after division by $n=jr$ decrease for $n\ge H\ge100$. Replace the sum by the integral starting at $J$. The integral of $x^{-3/2}$ is $2/\sqrt J$ over that ray, and the weighted mean of $\log(rx)$ is $\log H+2$. Use concavity of the square root. For $C=1$ this gives the constant $(4/\pi)(0.21+0.51\sqrt{2.76+\frac12\log H})<2.1$ for $H\le2000$. For $C\ge2$ use $0.68\sqrt{\log H+2}<2.2$. Both codes replace $\sqrt H$ by its integer floor and round the resulting error upwards in millionths.

## 2. Integrating the Chebyshev coefficients

Use $n=jr,\ \ell=j(s-t),\ p=j(s+t)$ as before. If $n-\ell$ is odd the term is zero. Otherwise the polynomial $2D_{n,\ell}(a)$ is
$$
\sum_{i=0}^{(n-\ell)/2} c_i a^{n-2i},\qquad
c_i=\frac{(-1)^i n(n-i-1)!}{i!((n-\ell)/2-i)!((n+\ell)/2-i)!}.
$$
This follows by subtracting the two radial polynomials in [Section 4](phase.md). It can also be obtained from the elementary Chebyshev recurrence. The codes generate the coefficients from the lowest power up using this factorial ratio and check division remainders.

### $C=1$

Since $n,\ell,p$ have the same parity here, the four quarters of the $v$ integral are equal. For $k=n-2i$ put
$$
J_k(p)=\int_{\pi/3}^{\pi/2}(2\cos v)^k\cos(pv)\,dv .
$$
Then $I_{n,\ell,p}(1)=\sum_i c_i J_{n-2i}(p)/\pi$. Let $D$ denote the least common multiple of $1,\ldots,3N$. We represent $J_k(p)$ as
$$
a_k\pi/6+b_k\sqrt3/(2D)
$$
with integers $a_k,b_k$. To see this, expand $(2\cos v)^k$ in exponentials. The frequencies after multiplying by $\cos(pv)$ can equivalently be taken as $k-2i+p$ with weights $\binom ki$ by symmetry. They are even integers of modulus at most $3N$, and the nonconstant integrals are $-\sin((k-2i+p)\pi/3)/(k-2i+p)$.

For fast evaluation use the differential equation for $f_k=(2\cos v)^k$,
$$
f_k''+k^2f_k=4k(k-1)f_{k-2}.
$$
Integrating by parts twice gives, at $k\ne p$,
$$
(k^2-p^2)J_k(p)=4k(k-1)J_{k-2}(p)
-k\sqrt3\cos(p\pi/3)+p\sin(p\pi/3).
$$
The endpoint term at $\pi/2$ vanishes by parity, also for $k=0,1$, when the term in $J_{k-2}$ is zero. At $k=p$ use the binomial expansion directly,
$$
J_p(p)=\pi/6-\sum_{i=1}^{p}\binom pi\frac{\sin(2i\pi/3)}{2i}.
$$
This includes $p=0$. Thus [limits.py](limits.py) obtains the exact form $I=a/6+b\sqrt3/(2D\pi)$.

The remaining constants are enclosed by integers. At scale $2^{4N+64}$ the program uses integer square root for $\sqrt3$ and the identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ for $\pi$. The identity follows from the addition law for tangent and the ranges of the angles. The two alternating Taylor series are bounded by rounding each term outward and adding one unit of error at the first term smaller than one unit. The sign of the coefficient of $\sqrt3/\pi$ determines the appropriate interval endpoint.

### $2\le C\le12$

Here $v$ covers the whole circle. For $k=n-2i$ the mean of $(2\cos v)^k\cos(pv)$ is $\binom{k}{(k-p)/2}$ if $k\ge p$ and zero otherwise. Hence
$$
2 C^n I_{n,\ell,p}(C)=\sum_{i:\,n-2i\ge p}
c_i C^{2i}\binom{n-2i}{(n-2i-p)/2}.
$$
[weighted.py](weighted.py) evaluates this integer by Horner's rule. It bounds $\log C$ from below by the first 24 positive terms of $2\operatorname{arctanh}((C-1)/(C+1))$.

## 3. Outcome

Each test subtracts the tail bound, using $b_1>0.322$ or the lower bound on $\log C$, and rounds the remaining contributions down. It increases $N$ only for inconclusive tuples. If any case still lacks the strict bound after the last cutoff, the program raises an exception.

| Test | Cases | Smallest certified lower bound |
| --- | ---: | ---: |
| [Unit coefficients](limits.py) | 411 | 0.230313 |
| [Interior coefficient from 2 to 12](weighted.py) | 2,409 | 0.289795 |

The numbers in the last column are lower bounds from the stopping rule. They are not estimates of the actual minima. This proves the claimed strict bound $h_H>0.23$ in all the remaining small-relation cases.
