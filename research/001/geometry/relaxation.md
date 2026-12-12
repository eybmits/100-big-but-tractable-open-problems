# A proposed obstruction to a resultant-inequality approach

[Technical notebook](../notes.md)

This is a proof for review. It does not settle Lehmer's question. It isolates the information lost when one replaces integer resultants by lower bounds for their absolute values. All logarithms are natural. No claim of priority is made.

## Statement

Let $\Phi_q$ be the $q$-th cyclotomic polynomial, $\varphi$ Euler's totient, $\mu$ the Möbius function and $\Lambda$ the von Mangoldt function, with $\Lambda(1)=0$. For a list of nonzero complex roots $\alpha_1,\ldots,\alpha_D$ let
$$
L_q=\sum_i\log|\Phi_q(\alpha_i)|,
\qquad
B_{abq}=\sum_{i,j}\sum_{\zeta\text{ primitive of order }q}
\log|\alpha_i^a-\zeta\alpha_j^b|.
$$
When $a=b$ and $q=1$ omit $i=j$. All indices $a,b,q$ are positive integers. Without loss take $a\le b$. Define $k_{abq}$ as follows.
* For $a=b$ put $k_{aaq}=\Lambda(q)$.
* For $b/a=p^t$, with $p$ prime and $t\ge1$, put $k_{ab1}=(v_p(a)+1)\log p$, $k_{ab,p^j}=\log p$ for $j\ge1$, and zero at other indices.
* Otherwise put $k_{abq}=0$.

**Claim.** For each fixed $m>0$, and all sufficiently large even $D$, there is a real monic reciprocal polynomial of degree $D$ with exactly two roots off the unit circle, namely $e^m,e^{-m}$, such that
$$
L_q\ge0,\qquad B_{abq}\ge D k_{abq}
\tag{A}
$$
simultaneously for all $a,b,q$. The roots on the unit circle can be chosen distinct, with no quotient of distinct roots a root of unity.

These inequalities are necessary for the usual monic irreducible integer problem after excluding collisions of powers. In fact nonzero integer resultants give the bounds by zero. The diagonal terms for $a=b, q>1$ contribute $D\Lambda(q)$ for a unit. The remaining product over ordered distinct pairs is a nonzero integer. For $b/a=p^t$, write $P_n(X)=\prod_i(X-\alpha_i^n)$. Then $P_b\equiv P_a\pmod {p^{v_p(a)+1}}$. To see this, each coefficient up to sign is the trace of the $n$-th power of an exterior power of an integer companion matrix. For any integer matrix $T$, the expansion of $\operatorname{tr} T^{p^r}$ as weighted closed words of length $p^r$ gives $\operatorname{tr} T^{p^r}\equiv\operatorname{tr}T^{p^{r-1}}\pmod {p^r}$. A primitive rotation orbit of size $p^j$ contributes $p^j u^{p^{r-j}}$, where $u$ is the product of the entries around its primitive word. Use $u^{p^s}\equiv u^{p^{s-1}}\pmod {p^s}$ for $s\ge1$, and for $j=r$ the contribution already vanishes modulo $p^r$. Apply this to the appropriate prime-to-$p$ power of the matrix. Thus $P_b(\alpha^a)$ is divisible by $p^{v_p(a)+1}$, and one takes norms. For $q=p^j$, the polynomial $\prod_{\zeta}\prod_i(X-\zeta\alpha_i^b)$ reduces modulo $p$ to $P_b(X)^{\varphi(q)}$, because every primitive $p^j$-th root reduces to 1. Its value at $\alpha^a$ is divisible by $p$ and one again takes norms.

The construction below does **not** make the coefficients integers, nor does it make the resultants integers. It therefore supplies no counterexample to Lehmer's conjecture.

## 1. A finite positive definite matrix

Use $g(t)=\log|1-e^{2\pi i t}|$ on $\mathbb R/\mathbb Z$ and $g_q(t)=\log|\Phi_q(e^{2\pi i t})|$. Off the roots,
$$
g_q(t)=\sum_{r\mid q}\mu(q/r)g(rt).
$$
Its Fourier expansion is $-\sum_{n\ge1} c_q(n)\cos(2\pi n t)/n$, where
$c_q(n)=\sum_{r\mid(q,n)}r\mu(q/r)$. All uses under integrals against bounded densities are valid by $L^2$ convergence. Write $\tau(q)$ for the divisor count. We use $\tau(q)=q^{o(1)}$, $q/\varphi(q)\le2(1+\log q)$, and $\varphi(q)\ge\sqrt{q/2}$. The second follows by factoring off the product of $(1-p^{-2})^{-1}$ from $q/\varphi(q)$ and bounding the remaining divisor sum. The third follows prime by prime, with the factor at 2 the only possible loss.

Fix $h=m/8$. Choose $K\ge2$ such that $\log b\le hb/4$ for $b>K$. For a sufficiently large integer $L$ depending only on $m$, put $D_0=3K^2\log(eL)$ and form the real symmetric matrix $G$ on $1,\ldots,L$ by
$$
G_{ii}=1+D_0 i/L,
\qquad
G_{i,p^t i}=-\frac{p^t i}{L}(v_p(i)+1)\log p
\quad(p^t\le K,\ t\ge1,\ p^t i\le L),
$$
with all other off-diagonal entries zero except those obtained by symmetry. It is positive definite by strict diagonal dominance. At row $i$, the entries in larger columns have total absolute value at most $K^2 i\log(eL)/L$, since $(v_p(i)+1)\log p\le\log(p^t i)$, and the smaller columns contribute at most $K i\log(eL)/L$.

Extend $G$ by zeros beyond $L$. Set
$$
C_{ab}=\sum_{n\ge1}\frac{G_{an,bn}}n,\qquad
C_{abq}=\sum_{r\mid q}\mu(q/r)C_{ar,br}
       =\sum_{n\ge1}\frac{c_q(n)G_{an,bn}}n .
$$
For all $a\ge1$,
$$
C_{aa}=D_0+\log(L/a)+\gamma+O((D_0+1)a/L).
$$
Indeed for $a\le L$ the sum is $H_{\lfloor L/a\rfloor}+(D_0a/L)\lfloor L/a\rfloor$, using the harmonic numbers. For $a>L$ the same estimate holds since $\log(a/L)\le a/L$.
If $b/a=p^t\le K$, then
$$
C_{ab}=-(v_p(a)+1+1/(p-1))\log p+O((b/L)\log(eL)).
$$
For $b\le L$ this follows by summing
$-\frac bL\log p\,(v_p(a)+1+v_p(n))$
for $n\le L/b$, counting multiples of each $p^j$. For $b>L$ use $\log b\le (b/L)\log(eL)$. All other $C_{ab}$ with $a<b$ vanish.

We obtain for every triple other than $a=b,q=1$,
$$
C_{abq}\le h(a+b)\varphi(q)-k_{abq}.
\tag{1}
$$
Here are the details. For $q>1$, Möbius transformation kills constants, sends $-\log a$ on the diagonal to $-\Lambda(q)$, and sends $-v_p(a)\log p$ to $-\log p$ at powers of $p$, zero elsewhere. For $q=1,a<b$, the off-diagonal main term already has the desired sign and size. If $p^t>K$ the omitted bound is at most $\log b\le hb/4$. For $q\le L^4$, the transformed errors are bounded by
$$
O\left(\frac{(D_0+1)b}L\sum_{r\mid q}r\right)
=O\left(\frac{(D_0+1)b}L(1+4\log L)^2\varphi(q)\right),
$$
which is at most $hb\varphi(q)/4$ by enlarging $L$. If $q>L^4$, use $|c_q(n)|\le(q,n)\le n$ and hence $|C_{abq}|\le L(1+D_0)$. The first inequality follows from $c_q(n)=\varphi(q)\mu(q/(q,n))/\varphi(q/(q,n))$. Now $\varphi(q)\ge\sqrt{q/2}$ absorbs this and $k_{abq}\le\log b+\log q$, uniformly for sufficiently large $L$.

## 2. Positive trigonometric densities

Set $d=D-2=2N$. We will model $d$ unit-circle roots with a probability density $f$ on $\mathbb R/\mathbb Z$ depending on $d$. Constants may depend on fixed $m,K,L$. Factor $G=\sum_{t=1}^L u_t u_t^{\mathsf T}$ with real vectors $u_t$. Put $Q=d^{3/4}$, $J=\lfloor d^{1/2}\rfloor$. By the prime number theorem select $2LJ$ distinct primes $\ell\in[Q,2Q]$, arranged in $J$ pairs for each $t$. Write $\mathcal P$ for this set. For the primes $\ell,\ell'$ of a pair for $t$, define
$$
b_{\ell}=\epsilon\sqrt{\frac d{J(\ell+\ell')}}\,u_t,
\qquad b_{\ell'}=-b_\ell ,
$$
where $\epsilon$ is an independent uniform sign for each pair. The deterministic identities are
$$
\sum_\ell b_\ell=0,\qquad
\frac1d\sum_\ell \ell b_\ell b_\ell^{\mathsf T}=G,
\qquad
\max_{\ell,j}|b_{\ell,j}|=O(d^{-1/8}).
$$
Set $S_{\ell j}=\ell b_{\ell,j}$ for $1\le j\le L$, and all other positive $S_n=0$. The frequency sets do not overlap since $Q>L$. Define
$$
f(x)=1+\frac2d\sum_{n\ge1}S_n\cos(2\pi n x).
$$
There is a choice of signs with $\|f-1\|_\infty=o(1)$. In fact at a point the sum after subtracting one consists of independent signed contributions bounded by $O(\sqrt{Q/(Jd)})$. The sum of their squared bounds is $O(Q/d)$. Hoeffding's inequality and a union bound on a uniform grid of $\lceil d^3\rceil$ points give a bound $O(\sqrt{(Q/d)\log d})$ there with probability tending to one. The derivative is $O(Q\sqrt{JQ/d})=O(d^{7/8})$, so the bound extends to the whole circle. Fix these signs. In particular $1/2\le f\le2$ for large $d$.

The resulting linear test integrals satisfy
$$
d\int g_q(x) f(x)\,dx
=-\sum_n\frac{c_q(n)S_n}n=o(\varphi(q))
\tag{2}
$$
uniformly in $q$. If no $\ell\in\mathcal P$ divides $q$, then $c_q(\ell j)=c_q(j)$ and the expression vanishes. Otherwise take $\ell_0\in\mathcal P$ dividing $q$. For $\ell\ne\ell_0$, $|c_q(\ell j)|/\varphi(q)\le1/(\ell_0-1)$, and at $\ell_0$ use the trivial bound 1 for the ratio. This gives $O(d^{-1/8}(1+J/Q))$ after division by $\varphi(q)$.

For a pair of positive integers, define
$$
T_{abq}=\frac1d\sum_{n\ge1}\frac{c_q(n)S_{an}S_{bn}}n
=-d\iint g_q(ax-by) f(x)f(y)\,dx\,dy .
$$
For $a,b\le L$ and $q$ coprime to all selected primes, this equals $C_{abq}$. Indeed $an$ and $bn$ must involve the same selected prime, $n=\ell j$, and the covariance identity gives the result. If $a,b\le L$ and $\ell_0\mid q$ is selected, the previous Ramanujan sum estimate and $\ell b_{\ell,i}b_{\ell,j}/d=O(1/J)$ give
$|T_{abq}|/\varphi(q)=O(1/J+1/Q)$.
If $b>L$ and the sum is nonzero, then $b=\ell r$ with $r\le L$, and $n\le L$. Hence $|T_{abq}|/\varphi(q)=O(Q/J)=o(b)$. If $b>L$ and the sum is zero then $T_{abq}=C_{abq}=0$, so (1) applies directly. In both exceptional nontrivial cases $k_{abq}=o((a+b)\varphi(q))$ uniformly, using $k_{abq}\le\log b+\log q$ and the growth of the totient. We have proved
$$
T_{abq}\le 2h(a+b)\varphi(q)-k_{abq}
\quad\text{if }(a,b,q)\ne(a,a,1).
\tag{3}
$$
For the excluded case we will use $T_{aa1}=O_m(1)$ for $a\le L$, zero for $L<a<Q$, and $o(a)$ for $a\ge Q$.

## 3. Stratified sampling and the linear tests

Partition the circle into successive intervals $I_1,\ldots,I_N$ of equal $f$-mass $1/N$. Their lengths lie between $1/(2N)$ and $2/N$. Choose $X_i$ independently in $I_i$, initially with the conditional law of $f$. Use both $e^{2\pi iX_i}$ and $e^{-2\pi iX_i}$ as roots. We allow conditioning the law in any fixed number of cells by restricting it to the last quarter of the cell in length and renormalizing. For large $d$ this multiplies the density there by at most 8. The average of the resulting $N$ densities, denoted $f_*$, is uniformly bounded, and $\|f_*-f\|_1=O(1/N)$ with a constant depending on the fixed number of changes.

We first record uniform fluctuations applicable to any such choice. For every fixed even integer $p\ge2$, and all positive $r$,
$$
\left\|\sum_{i=1}^N (g(rX_i)-\mathbb E g(rX_i))\right\|_{L^p}\le C_p \sqrt{r}.
\tag{4}
$$
Here the constants are independent even of the number of changed cells. For each integer $2\le j\le p$, the sum of absolute centered moments of order $j$ is $O_j(r)$. For $r\ge N$ this follows by integrating $|g(rx)|^j$ against the bounded average density. For $r<N$, cells within $4/N$ of the grid $r^{-1}\mathbb Z$ are $O(r)$ in number. Their centered moments are bounded because
$$
g(rx)=\log(4\|rx\|)+O(1)
$$
where $\|\cdot\|$ is distance to the nearest integer. In such cells $\|rx\|\le 6r/N$, and the probability that $\|rX_i\|<u r/N$ for $0<u<1$ is $O(u)$ by the density bound $O(N)$ and the bounded number of nearby grid points. Subtract $\log(r/N)$ before centering. In cells at distance between $k/N$ and $(k+1)/N$ for $k\ge4$, the oscillation is $O(1/k)$ by the derivative bound on $g$. There are $O(r)$ such cells for each $k$. Summation proves the moment assertion. Expanding the $p$-th moment of the sum of independent centered variables, each surviving term has each index at least twice and at most $p/2$ distinct indices. The asserted bound on each centered moment sum now proves (4).

Consequently, by the divisor formula for $g_q$, Markov's inequality at $p=8$, and a union bound, there is an absolute $A_0$ such that with probability at least $3/4$, simultaneously in $q$,
$$
\left|2\sum_i g_q(X_i)-2\sum_i\mathbb E g_q(X_i)\right|
\le A_0\tau(q)q^{3/4}.
\tag{5}
$$
The failure probabilities are bounded by a constant times $A_0^{-8}q^{-2}$.

The contribution of $e^{\pm m}$ to $L_q$ is
$$
m\varphi(q)+2\sum_{r\mid q}\mu(q/r)\log(1-e^{-mr})
=m\varphi(q)+O_m(\tau(q)).
\tag{6}
$$
Fix $q_0$ sufficiently large that the errors in (5) and (6) together are at most $m\varphi(q)/3$ for $q>q_0$. For a fixed integer $W$ and each rational point $t$ on the circle of exact denominator at most $q_0$, modify $W$ cells just to its right. More precisely, start with the second whole cell strictly to its right and use the next $W$ whole cells including that one, conditioning to their last quarters. For all large $d$ these blocks are disjoint.

For $q\le q_0$, at each primitive rational of denominator $q$ this raises the expectation of the sum of the $g_q(X_i)$ by at least $c\log(W+1)-o(1)$ for an absolute $c>0$. Indeed, near such $t$, $g_q(x)=\log|x-t|+O_q(1)$, with the remainder smooth there. In the $j$-th modified cell the distance is at most $2(j+3)/N$. The logarithm has derivative at least $N/(2(j+3))$, and the expected shift to the right is at least $c'/N$, since before conditioning the first half has probability bounded below and the conditioned law is stochastically larger. The smooth remainder changes by $O_q(1/N)$ per cell. All other modified blocks change this test by $O_{q_0,W}(1/N)$. Thus, by (2), (5), and (6), choosing $W$ sufficiently large once and for all ensures $L_q\ge0$ for $q\le q_0$ on the event (5), for large $d$.

The modifications preserve $2\sum_i\mathbb E g_q(X_i)=o(\varphi(q))$ uniformly for $q>q_0$. For $q\le d^{1/4}$, every primitive rational of denominator $q$ is at distance at least $1/(q q_0)$ from the rational points defining the modified blocks, and at least half that distance from every modified cell for large $d$. Hence the total change is $O_{q_0,W}(q\varphi(q)/N)$ by summing the derivative bounds for individual logarithms. For $q>d^{1/4}$ the change is $O_{q_0,W}(\tau(q)\log(2N))$ because $\mathbb E |g(rX_i)|=O(\log(2N))$ in any cell, uniformly for all positive $r$. This last bound follows from the one-cell density bound $O(N)$ and the Lebesgue measure $O(e^{-t})$ of $\{|g(rx)|>t\}$ for $t\ge1$. Both errors are $o(\varphi(q))$ uniformly in their respective ranges. By (5) and (6), all linear tests hold on the same event.

## 4. Pair tests for the angular roots

In this section all choices of $m,L,q_0,W$ are fixed and $d$ tends to infinity. Write $A_{abq}$ for the part of $B_{abq}$ involving only the $d$ unit-circle roots. We will prove, with an error tending to zero in probability uniformly after division by $(a+b)\varphi(q)$,
$$
\frac{A_{abq}}d=-T_{abq}+o_{\mathbb P}((a+b)\varphi(q))
\quad ((a,b,q)\ne(a,a,1)).
\tag{7}
$$
For the diagonal without the trivial self-pairs, the corresponding estimate is
$$
\frac{A_{aa1}}d=-T_{aa1}+\log^+(N/a)+O(1)+o_{\mathbb P}(a).
\tag{8}
$$
The deterministic $O(1)$ in (8) is uniform, and the random error divided by $a$ tends to zero uniformly in probability.

### 4.1. Independent-copy integrals

For each of the four choices $\sigma,\eta\in\{-1,1\}$, put $F(x,y)=g(\sigma a x-\eta b y)$. Its integral in the second variable against $f$ has the finite expansion
$$
H(x)=-\frac1d\sum_{n\ge1} S_{bn}\cos(2\pi n a x)/n .
$$
The analogous first-variable projection has $a,b$ exchanged. Uniformly in $a,b$, $\|H\|_\infty=o(1)$. If $b\le L$, there are $O(J)$ terms, $n\ge Q$, and $|S_{bn}|=O(\sqrt{dQ/J})$, giving $O(\sqrt{J/(dQ)})$. If $b>L$ and the projection is nonzero, $b\ge Q$ and there are at most $L$ terms, giving $O(\sqrt{Q/(Jd)})$.

Replacing $f$ by $f_*$ changes the projection in supremum norm by $O(\log(2N)/N)$, uniformly for all frequencies and translations. This follows by truncating the logarithm at height $2\log(2N)$, using $\|f_*-f\|_1=O(1/N)$ for the bounded part and the exponential Lebesgue tail for the remainder. Thus
$$
d\left|\iint F(x,y)(f_*(x)f_*(y)-f(x)f(y))\,dx\,dy\right|=o(1)
\tag{9}
$$
uniformly, by changing one density at a time. By Möbius summation the error for $g_q$ is $o(1)\tau(q)$. Summing the four orientations and multiplying by $N^2/d$, the independent-copy integral with $f$ is exactly $-T_{abq}$ since $f$ is even and $d=2N$.

### 4.2. Expectations for pairs from one cell

Let $Y_i$ be an independent copy of $X_i$. The independent-copy integrals represent all terms for $i\ne j$ correctly. For $i=j$, a correction is needed. It has prefactor $N/d=1/2$ per orientation relative to the average over the cells.

First suppose $\sigma a-\eta b\ne0$. The distribution of $(\sigma a-\eta b)X_i$ modulo one for a uniformly chosen cell has bounded density since $f_*$ is bounded. The random variable $\sigma a X_i-\eta bY_i$, for a uniformly chosen cell, has
$$
\mathbb P(\|\sigma a X_i-\eta b Y_i\|<t)\le C t\qquad(0<t<1/2)
$$
uniformly in $a,b,N$. For $a\ge N$, condition on $Y_i$ and the cell, using the density $O(N)$ on an interval of length at most $2/N$ for $X_i$. The conditional bound is $O(t(1+N/a))$. For $a<N$, the event also implies $\|(\sigma a-\eta b)Y_i\|<t+2a/N$. This has probability $O(t+a/N)$. Combine this with the conditional bound when $t\le a/N$, and use just the latter event when $t>a/N$. Consequently both logarithms are uniformly integrable. Their expectation difference tends to zero for fixed $a,b$, by truncating near the singularities, since $|X_i-Y_i|\le 2/N$. It is bounded absolutely by a constant for all $a,b$. For $g_q$ the corresponding estimates are convergence to zero at fixed indices and the uniform bound $O(\tau(q))$ by Möbius summation.

The remaining case is $a=b,\sigma=\eta$. In every cell one has
$$
\mathbb E g(ar(X_i-Y_i))=\log\min(1,ar/N)+O(1)
\tag{10}
$$
uniformly. For $ar\ge N$ the conditional small-ball bound just used is $O(t)$ without any assumption on $\sigma a-\eta b$. For $ar<N$ the distance to the nearest integer is at most $2ar/N$, and has probability $O(u)$ to be below $u ar/N$ for $0<u<1$, proving (10). For $q=1$ omission of the true diagonal therefore adds $\log^+(N/a)+O(1)$ over the two same-sign orientations combined. For $q>1$ summing (10) with $\mu(q/r)$ removes the common term $\log\min(1,a/N)$, leaving $O(\tau(q)(1+\log q))$. The true diagonal is $g_q(0)=\Lambda(q)$. At fixed $a,q>1$ the difference tends to zero by continuity of $g_q$ at zero, and this holds also for $a=1,q>1$. Since $\tau(q)(1+\log q)/\varphi(q)\to0$, these expectation estimates together with (9) give the deterministic parts of (7) and (8) uniformly after division by the stated weights.

### 4.3. Pair fluctuations

For a fixed orientation and raw kernel $F=g(\sigma ax-\eta by)$, sum first over $i\ne j$. We show the centered sum divided by $d$ tends to zero in $L^2$ for fixed $a,b$, and for each fixed even $p\ge 2$ its $L^p$ norm is
$$
O_p(1+\sqrt{a+b})
\tag{11}
$$
uniformly in all $a,b,d$, with constants allowed to depend on $m$ and the fixed conditioning. Center $F(X_i,X_j)$ in each variable conditionally on the other, i.e. subtract both one-variable conditional means and add back the expectation. Call the resulting term $Z_{ij}$. It has conditional mean zero in each variable.

For $d^{-1}\sum_{i\ne j}Z_{ij}$, expansion of the $p$-th moment gives zero for every configuration of ordered pairs in which some index occurs only once, by independence and conditional centering. There are finitely many remaining coincidence patterns, each on at most $p$ indices. For a pattern with $v\le p$ distinct indices, the sum of the absolute contributions is $O_p(N^v)$ before normalization. To see it, average over uniformly chosen distinct labels for the indices and apply Hölder to the $p$ factors. Each factor has bounded averaged $p$-th absolute moment because centering increases the $L^p$-norm by at most 4, and the average of $\mathbb E|F(X_i,X_j)|^p$ over distinct labels is bounded by the independent integral against $f_*\otimes f_*$ times $N/(N-1)$. That integral is bounded by the finite $p$-th moment of $g$ times an absolute constant. This gives a uniform $O_p(1)$ norm. For fixed $a,b$ the averaged second moment of $Z_{ij}$ tends to zero. Approximate $F$ in Lebesgue $L^2$ by a continuous kernel, using the bounded average densities for the error. Conditional centering of a continuous kernel tends uniformly to zero as the cell diameters shrink. The second moment expansion, with only equal or reversed index pairs surviving, now gives the claimed convergence.

The one-variable parts in the first variable combine, before centering, to
$$
\frac1d\sum_i\left(N H_*(X_i)-\mathbb E[F(X_i,Y_i)\mid X_i]\right),
\qquad H_*(x)=\int F(x,y)f_*(y)\,dy.
$$
The second term after centering tends to zero in each fixed $L^p$ uniformly, since the conditional absolute expectations are $O(\log(2N))$ by one-cell truncation, and independence gives $O_p(\log(2N)/\sqrt N)$ for the centered sum divided by $d$. For the first term the centered summands are bounded, since $H_*$ is uniformly bounded. The sum of their variances is at most a constant times
$$
N\int |H_*(x)|^2\,dx
\ll \frac1d\sum_{n\ge1}\frac{|S_{bn}|^2}{n^2}
+O(\log^2(2N)/N)
$$
by (9)'s projection estimate and Parseval. The first term is $O(1/Q)$ if $b\le L$, and otherwise zero or $O(Q/J)$ with $b\ge Q$. This tends to zero for fixed $b$, and is always $O(1+b)$. Expanding the even moment of the independent centered sum as in (4), using boundedness to control all higher moments by a constant times the variance, gives (11) for this part. The other projection is treated with $a,b$ exchanged.

Where the orientation has $\sigma a-\eta b\ne0$, the additional true diagonal terms are independent with uniformly bounded averaged moments of all fixed orders. Their centered sum divided by $d$ has $L^p$ norm $O_p(N^{-1/2})$ by the same expansion. For equal signs and $a=b$ the true diagonal is omitted or deterministic. This completes the raw estimates.

Finally, by Möbius summation of the centered off-diagonal terms and the available diagonal terms, for every fixed triple the fluctuation in (7) or (8) tends to zero in $L^2$, and its $L^{12}$ norm is bounded by $C\tau(q)\sqrt{(a+b)q}$. The series
$$
\sum_{a,b,q\ge1}
\left(\frac{\tau(q)\sqrt{(a+b)q}}{(a+b)\varphi(q)}\right)^{12}
$$
converges. Applying Markov's inequality to the tails, and using convergence at fixed indices for the finitely many remaining triples, proves the claimed uniform convergence in probability. This proves (7) and (8).

## 5. Add the exterior pair and conclude

For any positive $a,b,q$, each angular root $u=e^{2\pi i x}$ gives
$$
\sum_{\zeta\text{ primitive of order }q}\sum_{\pm}
\log|e^{\pm am}-\zeta u^b|
=am\varphi(q)+2\sum_{r\mid q}\mu(q/r)
\log|1-e^{-arm}e^{2\pi i br x}|.
\tag{12}
$$
This follows by pulling out $e^{am}$ from the large term and using conjugation and inversion of the primitive roots. The second term is bounded absolutely by $O_m(\tau(q))$. Its angular average against the sampled roots tends in probability to zero at fixed indices. Indeed the summands are bounded continuous functions of mean zero on the circle, the average density tends to one in $L^1$, and the underlying cells are independent. The trivial bound divided by $(a+b)\varphi(q)$ tends to zero as the triple leaves any sufficiently large finite box. The same holds for the reverse orientation with $a,b$ exchanged. Thus all mixed terms together, after division by $d$, equal
$$
m(a+b)\varphi(q)+o_{\mathbb P}((a+b)\varphi(q))
$$
uniformly. The terms involving only exterior roots are bounded below by $-O_m(\tau(q))$ in total. For terms with unequal moduli one pulls out the larger modulus and uses the divisor formula with remaining ratio at most $e^{-m}$. The extracted factors have nonnegative combined logarithm because the exponents of the two radii are $am,-am$ in one list and $bm,-bm$ in the other, so the sum of their pairwise maxima is nonnegative. At equal moduli there are two same-root terms if $a=b$, omitted for $q=1$ and otherwise contributing together $2\Lambda(q)$. When omitted, the removed maxima sum to zero. This proves the claimed lower bound, which divided by $d(a+b)\varphi(q)$ is uniformly negligible.

For all cases except $a=b,q=1$, (3), (7) and (12) now yield, with probability tending to one,
$$
B_{abq}/d\ge k_{abq}+\tfrac12 m(a+b)\varphi(q)
$$
simultaneously. Since $k_{abq}/((a+b)\varphi(q))$ is bounded independently of the indices, this implies $B_{abq}\ge(d+2)k_{abq}$ for all sufficiently large $d$. For $a=b,q=1$, the estimate (8) gives, with probability tending to one,
$$
B_{aa1}/d\ge -T_{aa1}+\log^+(N/a)+ma-O(1)
$$
simultaneously in $a$. For $a\le L$, the logarithm dominates the uniformly bounded $T_{aa1}$ as $d\to\infty$. For $L<a<Q$ one has $T_{aa1}=0$, and $\log(N/Q)\to\infty$. For $a\ge Q$, $T_{aa1}=o(a)$ uniformly, so the positive term $ma$ dominates. Therefore the remaining diagonal inequalities hold as well.

The intersection with the event (5) has positive probability for large $d$. By independence and absolute continuity one may simultaneously exclude the countably many resonances $\sigma a X_i-\eta b X_j\in\mathbb Q$ for $\sigma,\eta\in\{-1,1\}$ and positive $a,b$, except the tautology $i=j,\sigma=\eta,a=b$. This includes powers of a single angle and quotients of reflected roots. The tautology contributes only the prescribed diagonal terms when $q>1$ and is omitted when $q=1$. The resulting polynomial is real, monic and reciprocal by the choice of pairs, and its logarithmic Mahler measure is exactly $m$. This proves the claim (A).

## Scope

The basic construction satisfies inequalities for absolute values. The leading and constant coefficients equal one. No integrality is forced for the interior coefficients in the basic construction. In fact, for fixed degree, integer polynomials form a countable set, so one can avoid them almost surely. The extension below imposes finitely many exact arithmetic conditions. Neither argument rules out a proof using stronger arithmetic information.

For the context of Frobenius congruences on power polynomials see [Dimitrov, §2](https://arxiv.org/pdf/1912.12545), and for the classical height results see [Smyth's survey](https://arxiv.org/pdf/math/0701397). The argument above is included for independent checking.

## 6. Optional extension to fixed exact arithmetic conditions

**Stronger claim.** Fix $m>0$ and any positive integers $s,t$. In addition to (A) one may arrange that the coefficients at $X^j$ and $X^{D-j}$ vanish for $1\le j\le s$, and that $\exp L_q$ is the square of a positive integer for every $1\le q\le t$. These index cutoffs are fixed before the degree grows. The square condition for $q=1,2$, when included, is an additional property of this construction and is not required of general reciprocal integer polynomials.

### 6.1. Flexible conjugate pairs

Reserve $r=s+t+2$ additional conjugate pairs on the unit circle, with angles $z_1,\ldots,z_r$. Thus now $d=D-2-2r=2N$ is the number of angular roots sampled by the preceding construction. Write
$$
F(x)=(2\cos(2\pi n x))_{1\le n\le s}\ \oplus     (2g_q(x))_{1\le q\le t},\qquad
\mathcal F(z)=\sum_{j=1}^r F(z_j).
$$
We will use the following elementary fact. There is a tuple $z^0$ of distinct points in $(0,1/2)$, avoiding the finitely many singularities, and a neighborhood $U$ of $y^0=\mathcal F(z^0)$ with this property. For every $y\in U$ there exists a probability law on $z$ with $\mathcal F(z)=y$ whose marginal density on any one or two distinct coordinates is bounded by an absolute constant depending only on the chosen tuple and the functions. The laws may be taken to depend measurably on $y$.

Indeed the $s+t$ derivative functions comprising $F'$ are linearly independent on every subinterval free of singularities. The derivatives of the logarithms are sums of cotangents with disjoint sets of poles at the primitive rational points, while the other derivatives are independent sine functions. A relation on a subinterval extends as a meromorphic identity, so each pole forces its coefficient to vanish. Consequently one can choose $s+t$ points where the corresponding derivative columns span the ambient space. Each of the finitely many maximal minors of the Jacobian of $\mathcal F$ is therefore a nonzero analytic function of the tuple in a product of the same regular interval. Choose $z^0$ where they are all nonzero.

Use the last two coordinates as free variables in the implicit function theorem at $z^0$. For $y$ in a small neighborhood and the free coordinates in a small fixed rectangle around their initial values, the other angles are smooth functions of these data. For any two chosen coordinates, their Jacobian in the two free variables is invertible at the initial tuple. Indeed a tangent vector in the kernel of this projection and in the kernel of the Jacobian of $\mathcal F$ would be supported on the remaining $s+t$ coordinates, whose minor is nonzero. After shrinking the neighborhood and rectangle, all these finitely many coordinate maps are injective in the two free variables with determinants bounded away from zero. For injectivity, take the rectangle convex and make the derivatives of each map uniformly close to its initial invertible derivative, then integrate along segments. Uniform sampling in the rectangle gives the asserted densities by change of variables, including the one-coordinate bounds by integration.

### 6.2. Adjusting the sampled roots

Before performing the sampling in §3, replace the density from §2 by
$$
f(x)+\frac2d\sum_{n=1}^s c_n\cos(2\pi n x),\qquad
c_n=-2\cosh(nm)-y^0_n .
$$
Here $y^0_n$ is the $n$-th cosine coordinate of $y^0$. The extra frequencies are disjoint from the original support for large $d$. This remains a positive probability density converging uniformly to one.

The required estimates in §§2–5 persist. More explicitly, equation (2) acquires an additive $O_{s,t,m}(1)$ since $|c_q(n)|\le n$, where $c_q(n)$ denotes the Ramanujan sum, distinct from the constants $c_n$. This is harmless by enlarging $q_0$ and then $W$. Each $T_{abq}$ changes by $o(\varphi(q))$ uniformly. Only terms with $n\le s$ can change and each new product divided by $d$ is $O_{s,t,m}((1+\sqrt{dQ/J})/d)$. This can be kept as an extra vanishing error in (3) and (8). Each raw projection in §4.1 has an additive $O_{s,t,m}(1/d)$, so all moment arguments apply without change. The concentration bounds in §3 only use the uniform density bounds and cell sizes.

After the bounded number of cell modifications, the random cosine sums over the sampled pairs satisfy
$$
2\sum_{i=1}^{N}\cos(2\pi n X_i)=c_n+o_{\mathbb P}(1)
\quad (1\le n\le s).
$$
Before the modifications the expectation equals $c_n$ by choice of density. A fixed number of modifications alters a smooth test's sum by $O(1/N)$ using the cell diameters. The total variance is $O(1/N)$ by independence and the same diameter bound. The required cosine coordinates for $\mathcal F(z)$ are therefore within $o_{\mathbb P}(1)$ of their values at $z^0$ if the first $s$ total power sums are to vanish.

Denote the cyclic logarithms of the sampled roots together with the exterior pair by $L_q^{\rm base}$. On the event (5), they may be made as large as any prescribed fixed constant for all $q\le t$, by taking $q_0\ge t$ and then $W$ sufficiently large in §3. Choose positive integers $n_q$ so that
$$
2\log n_q-L_q^{\rm base}
$$
is within any prescribed fixed tolerance of $y^0_{s+q}$ for $1\le q\le t$. Take the nearest integer to $\exp((L_q^{\rm base}+y^0_{s+q})/2)$ and use the fact that consecutive logarithmic spacings tend to zero. The closeness required here is fixed by the neighborhood $U$. These are the prescribed remaining coordinates of $\mathcal F(z)$. Together with the cosine coordinates they belong to $U$ with probability at least $3/4-o(1)$. Use the law from §6.1 conditional on the sampled points when the prescription succeeds. On failure one can use the law for $y=y^0$, retaining the uniform conditional density bounds for all outcomes.

### 6.3. Verifying that the new points preserve the other tests

The constants in the conditional density bounds are fixed before $q_0,W$ are chosen. Uniformly in the prescribed target, the angular contribution of the $r$ extra pairs to $L_q$ has $L^8$ norm at most $C\tau(q)$ by the one-coordinate density bound and Möbius summation. A union bound as in (5) gives absolute values at most $C'\tau(q) q^{1/4}$ simultaneously, with probability at least $7/8$, for a fixed sufficiently large $C'$. This error is $o(\varphi(q))$ as $q\to\infty$. Include it and the bounded error in (2) in the choice of $q_0$. Then increase $W$ as needed for all the finitely many remaining angular tests and the rounding of the first $t$ targets. This choice is noncircular because all constants defining the densities of the extra points are independent of $q_0,W$.

The new contributions to $B_{abq}$, divided by $d(a+b)\varphi(q)$, tend to zero in probability uniformly in the indices. For terms involving only the extra points, the conditional moment of order 12 of each raw logarithm is bounded uniformly in $a,b$, by the two-coordinate density bound, or by the one-coordinate bound for a nonzero frequency on a single angle. The diagonal is omitted or deterministic with known logarithm $\Lambda(q)$. The divisor formula, division by $d$, and the convergent series from §4.3 imply the assertion. Terms involving an extra point and an exterior point are deterministically $O_m((a+b)\varphi(q))$ per pair by (12) or its individual factors.

For an extra point and the sampled points, consider, for each fixed choice of signs, the average of $g(\sigma a z_j-\eta b X_i)$ over $i$. Its raw $L^{12}$ norm is uniformly bounded by Jensen's inequality and the conditional density bound on $z_j$, without any independence between $z_j$ and the sampled variables. For fixed $a,b$ the average tends to zero in probability. For a continuous truncation of $g$, the stratified sum converges uniformly in $z_j$ to its Lebesgue integral, since every selected point lies in its assigned cell, the cell diameters tend to zero, and the original sampling density tends uniformly to one. The conditional expectation of the absolute truncation error is bounded by a fixed constant times the Lebesgue $L^1$ error in $g$, by the bounded conditional density. The integral of $g$ is zero. This proves convergence for fixed indices. As in §4.3, the uniform moment bound and the convergent series upgrade it to the required uniform statement after Möbius summation. The same proof covers the reversed orientation.

Thus the pair estimates in §5 continue to give the required bounds. One may reserve any fixed smaller fraction of the margin there to cover the extra terms. The final replacement of $d$ by $D=d+2+2r$ costs only a bounded multiple of $k_{abq}$ for each triple. The intersection of all successful events has positive probability for large $d$, by the bounds $3/4-o(1)$, $7/8$, and the pair events with probability tending to one. The conditional one- and two-coordinate densities exclude all the same nontrivial rational linear resonances almost surely, including those between a sampled angle and a flexible angle. The prescribed logarithms give $\exp L_q=n_q^2$ exactly. Vanishing of the first $s$ power sums is equivalent by Newton's identities to vanishing of the first $s$ coefficients after the leading one, and reciprocity gives the other end. This proves the stronger claim.
