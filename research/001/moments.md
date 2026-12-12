# A gap under a bound on the boundary logarithm

[Technical notebook](notes.md)

Let $P$ be a nonzero integer polynomial and let $h=\log M(P)$. On the circle with probability Haar measure write
$$
g(t)=\log |P(e^{it})|-h,\qquad V=\int g(t)^2\,dt .
$$
Here and below $dt$ denotes normalized measure. The logarithmic singularities at circle zeros are integrable to every finite power. We give two restrictions on any hypothetical sequence with $0<h\to0$. These are project arguments for checking, without a claim to priority. For related background on higher Mahler measures see [Lalín and Sinha](https://arxiv.org/abs/1106.1304).

1. For each fixed $p>1$ a uniform bound on $\|g\|_p$ implies an absolute gap on that family. More generally the same holds if $g$ is uniformly integrable.
2. There is a numerical $c>0$ such that whenever $h>0$,
$$
h\ \ge\ \frac{c}{(1+V)(1+\log(2+V))^6}.
\tag{1}
$$

The proofs are uniform under multiplication or division by finite products of cyclotomic polynomials. Thus one may first choose the cyclotomic factors to reduce the variation of the logarithm. A universal upper bound for the resulting variation is missing.

## 1. Analytic and integral coefficients

We may discard powers of $X$ and assume $0<h<1/4$. The nonzero constant term has modulus at most $M(P)<2$, so take $P(0)=1$ by choosing the sign. We allow multiplication by a rational function $\prod_m(1-z^m)^{a_m}$ with integral exponents of finite support. Its Taylor coefficients are integers, its only zeros or poles are on the circle, and its logarithm of modulus has mean zero. In this case $P$ below denotes the modified rational function, $h$ is unchanged, and $g,V$ use that modified function.

Define $f$ as the product over the zeros $\beta$ of $P$ inside the disk of the factors
$$
\frac{|\beta|}{\beta}\frac{\beta-z}{1-\overline\beta z}.
$$
By Jensen's formula $f(0)=e^{-h}$. Put $B=f/f(0)$ and $G=\log(P/B)$ with $G(0)=0$. This logarithm is analytic in the disk since the zeros there cancel. The boundary real part of $G$ is $g$, since $|B|=e^h$ there. Direct expansion of each linear factor gives
$$
G_n=[z^n]G=2\widehat g(n)\quad(n\ge1),\qquad
\sum_{n\ge1}|G_n|^2=2V.
$$
This remains true for circle factors by $L^2$ convergence of their logarithmic series. Also
$$
B(0)=1,\quad \|B-1\|_\infty\le 1+e^h,\qquad
\|B-1\|_2^2=e^{2h}-1\le 4h .
\tag{2}
$$

Use formal series at zero to write
$$
P(z)=\prod_{m\ge1}(1-z^m)^{-c_m},\qquad
L_n=[z^n]\log P=\sum_{m\mid n}\frac{m}{n}c_m .
$$
The $c_m$ are integers. To see this, remove the first $m-1$ factors, take the integral coefficient of $z^m$ of the residual series as $c_m$, then multiply by $(1-z^m)^{c_m}$ to remove it. Infinite formal products here require only finitely many factors at each index. There must be infinitely many nonzero $c_m$ if $h>0$, since otherwise $P$ would equal a finite rational product of measure one.

Write $E_n=L_n-G_n=[z^n]\log B$ as a formal coefficient. Define the transform
$$
(Ua)_n=\sum_{d\mid n}\frac{\mu(d)}d a_{n/d}.
$$
Then $UL=c$ by Möbius inversion. Directly differentiating $B$ gives
$$
E_n=B_n-\sum_{j=1}^{n-1}\frac{j}{n} E_j B_{n-j}.
\tag{3}
$$
This identity does not require the series for $\log B$ to converge on the unit circle.

## 2. A qualitative argument using uniform integrability

Consider a sequence with $h\to0^+$. Suppose $g$ is uniformly integrable along this sequence, meaning
$$
\lim_{A\to\infty}\sup_g\int_{|g|>A}|g|\,dt=0 .
\tag{4}
$$
This property follows from any uniform $L^p$ bound with $p>1$. It gives a uniform bound on the $|G_n|$. It also gives a uniform bound on the number of $n$ with $|G_n|\ge1/4$. Indeed, remove the part where $|g|>A$ with $A$ fixed large enough to change $2\widehat g(n)$ by less than $1/8$ uniformly, then use Parseval for the remaining bounded function.

### An integer constraint on finite prefixes

Suppose $|L_n|\le C$ through index $N$, with $C\ge1$. Write
$$
J=\{n\le N: |L_n|\ge1/2\},\qquad
S=J\cup\{pj:j\in J,\ p\le2C\text{ prime}\}.
$$
Every index $n\le N$ with $c_n\ne0$ is a least common multiple of a subset of $S$. To prove it, proceed in increasing order. The case $n\in J$ is immediate, as is $n=1$ since $L_1=c_1$. Otherwise consider the proper divisors $m\mid n$ with $c_m\ne0$. If their least common multiple is $n$, use induction. If it is smaller, choose a prime $p\mid n$ whose full exponent is missing. All such proper divisors then divide $n/p$. The displayed formula for $L_n$ in Section 1 gives
$$
L_n=c_n+\frac1p L_{n/p}.
$$
Since $|c_n|\ge1$ and $|L_n|<1/2$, we have $|L_{n/p}|>p/2$, hence $n/p\in J$ and $p\le 2C$. Thus $n\in S$. The empty least common multiple here is one. In particular at most $2^{|S|}$ exponents in the prefix are nonzero.

### Why the estimate applies at moving indices

Let $n_k$ be the index of the $k$th nonzero $c_m$, separately for each polynomial. For each fixed $k$ we claim
$$
\max_{n\le n_k}|E_n|\to0.
\tag{5}
$$
Proceed by induction, assuming the first $k-1$ nonzero exponents have bounded magnitudes. For $1\le j<n_k$, $E_j$ is the $j$th Fourier coefficient of
$$
w(t)=-2\sum_{m<n_k} c_m\log|1-e^{imt}|-2g(t).
$$
This family is uniformly integrable because the finitely many added logarithms with bounded coefficients are uniformly bounded in $L^2$. The convolution term of (3) for $n\le n_k$ equals the $n$th Fourier coefficient of the product $wF_n$, where
$$
F_n(t)=\sum_{\ell=1}^{n-1}(1-\ell/n)B_\ell e^{i\ell t}.
$$
Indeed, the product uses only indices $j=1,\ldots,n-1$ of $w$ at that index. The $F_n$ are Fejér means of $B-1$, so by (2) they are uniformly bounded in sup norm and tend to zero in $L^2$ uniformly in $n$. Splitting at $|w|=A$ shows $\int|w F_n|\to0$ uniformly. Also $\sup_{n\ge1}|B_n|\to0$. This proves (5). Now $L_{n_k}=E_{n_k}+G_{n_k}$ is bounded. Subtracting the contributions of the previous $k-1$ exponents proves that $c_{n_k}$ is bounded, completing the induction. There is no assumption on the growth of $n_k$ itself.

For any fixed $k$, take $N=n_k$. Eventually the error in (5) is less than $1/4$. We may take $C=1+\sup_{g,n}|G_n|$ and bound $|J|$ by the uniform count of $|G_n|\ge1/4$ from (4). Both bounds are independent of $k$. The finite-prefix constraint therefore bounds $k$ by a constant fixed before choosing $k$. Choosing a larger $k$ contradicts the existence of the sequence. This proves the qualitative assertion.

## 3. A quantitative second-moment bound

Write $A=1+\sqrt{2V}$, $s=1+\log(100A)$, $T=64As^2$. Suppose for a contradiction that $0<h<(400sT)^{-2}$. The coefficients $E_n$ cannot be square summable, since the Taylor series of $\log B$ would then converge throughout the disk and its exponential would equal $B$ there, which has an interior zero by $h>0$. Take the first $N$ with $\|E_{1:N}\|_2>T$, using the Euclidean norm of a finite prefix.

By (2), (3) and Cauchy–Schwarz, for $n\le N$ we have
$$
|E_n|\le 2\sqrt h(1+T)\le 1/(100s),
\qquad \|E_{1:N}\|_2\le 2T .
$$
In $UE$ split at $D=\lceil(8T)^2\rceil$. For every $n\le N$ this gives
$$
|(UE)_n|\le \frac{1+\log D}{100s}+\frac{2T}{\sqrt D}<\frac12,
$$
using $s\ge 1+\log 100$ and $\log T=\log(64A)+2\log s$. Let $S$ be the set of indices $n\le N$ with $c_n\ne0$, and $k=|S|$. If $k=0$ then $E_{1:N}=-G_{1:N}$ has norm at most $A$, a contradiction. Otherwise $|c_n|\le2|(UG)_n|$ on $S$ by integrality.

The following elementary pair of bounds handles the divisibility sums. Write $(Wa)_n=\sum_{d\mid n}a_{n/d}/d$.
$$
\|(UG)|_S\|_2\le(2+\log k)\|G\|_2,\qquad
\|Wa\|_2\le(2+\log k)\|a\|_2\quad\text{if }a\text{ is supported on }S.
$$
Here $\|G\|_2$ refers to the positive Taylor coefficients. In both estimates the part $d\le k$ is bounded by the triangle inequality. For the first tail, Cauchy–Schwarz gives $\|G\|_2/\sqrt k$ per row in $S$. For the second, each of the $k$ columns has tail norm at most $1/\sqrt k$, so use the triangle inequality and $\|a\|_1\le\sqrt k\|a\|_2$.

Thus $\sqrt k\le \|c|_S\|_2\le 2(2+\log k)A$. This implies $2+\log k\le 4s$, since $e^{(u-2)/2}/u$ is increasing for $u\ge2$ and exceeds $2A$ at $u=4s$. Finally $L_{1:N}$ is the prefix of $W(c\mathbf1_S)$, so
$$
\|E_{1:N}\|_2\le A+2(2+\log k)^2 A\le A+32s^2A<T.
$$
The contradiction establishes (1), with the explicit bound $h\ge(400sT)^{-2}$ in the above notation. The bound also holds when $h\ge1/4$ by inspection.
