# A uniform estimate for two widely separated blocks

[Technical notebook](../notes.md)

Write $m(P)=\log M(P)$ and $A^*(z)=z^d A(1/z)$ for a degree-$d$ polynomial. All circle integrals use $d\theta/(2\pi)$. The classical [Salem–Boyd construction](https://www.math.fsu.edu/~hironaka/papers/RIMS.pdf) considers a fixed polynomial and separates it from its reversal. We give an estimate allowing both the degree and the coefficients of the polynomial to vary.

**Claim.** Suppose $A\in\mathbb Z[z]$ has degree $d\ge1$, $A(0)\ne0$, and $\gcd(A,A^*)=1$ over $\mathbb Q$. For $|\sigma|=1$ and $N\ge256d$, let $P=A+\sigma z^N A^*$. Then
$$
-\frac dN\big(2036\,m(A)+46\big)
\le m(P)-m(A)
\le\frac dN\big(m(A)+\log 2\big).
\tag{1}
$$
In particular $N\ge8000d$ implies $M(P)>1.19$. Section 6 deduces the corresponding result for two arbitrary blocks with integer coefficients, with no bound on the number of terms.

## 1. Energy from the resultant

For each root $\alpha_i$ of $A$, counted with multiplicity, put
$$
w_i=\alpha_i/\max(1,|\alpha_i|)^2 .
$$
No root lies on the circle by coprimality. Let $I$ and $O$ index the roots inside and outside respectively. Define
$$
E=\sum_{k\ge1}\frac1k\left|\sum_i w_i^k\right|^2,\qquad
G=\sum_{i\in I,\ j\in O}-\log\left|\frac{w_i-w_j}{1-\overline w_j w_i}\right|.
$$
Then
$$
E+2G=2d\,m(A)-\log|\operatorname{Res}(A,A^*)|\le 2d\,m(A).
\tag{2}
$$
Indeed, for leading coefficient $a$, the resultant in modulus is $|a|^{2d}\prod_{i,j}|1-\alpha_i\overline\alpha_j|$. Divide each factor in the product by $\max(1,|\alpha_i|)\max(1,|\alpha_j|)$. For indices on the same side of the circle this gives $|1-w_i\overline w_j|$, and for opposite sides it gives $|w_i-w_j|$. The log series gives $E=\sum_{i,j}-\log|1-w_i\overline w_j|$. The resultant is a nonzero integer. Both $E$ and $G$ are nonnegative.

Use the Poisson kernels
$$
K_i(\theta)=\frac{1-|w_i|^2}{|e^{i\theta}-w_i|^2},\qquad S=\sum_i K_i .
$$
Each kernel has mean one, and $E=\sum_{k\ge1}|\widehat S(k)|^2/k$.

## 2. A bound for the entropy of the kernels

We prove
$$
\int S\log(S/d)\le 3(E+d).
\tag{3}
$$
Put $t=d/(d+1)$ and $\tau=1-t$. For $z=w_i\overline w_j$ define
$$
H_{ij}(u)=\frac{1-|uz|^2}{|1-uz|^2},\qquad
L_{ij}=\log^+\frac{\tau}{|1-z|}.
$$
Since $|1-tz|\ge\sqrt t\,|1-z|$ and $|1-tz|\ge\tau$, we have
$$
\sum_{i,j}L_{ij}
\le \sum_{i,j}\log\frac{|1-tz|}{|1-z|}+\frac{d^2}{2}\log(1/t)
\le E+d/2 .
$$
Here the first sum on the right is $E-\sum_{k\ge1}t^k|\widehat S(k)|^2/k$. Also
$$
H_{ij}(1)\le8e^{L_{ij}}H_{ij}(t).
$$
For $|1-z|\ge\tau$ use $|1-tz|\le2|1-z|$. Otherwise $H_{ij}(1)\le 2/|1-z|$ and $H_{ij}(t)\ge1/(4\tau)$.

The kernel product identity $\int K_i K_j=H_{ij}(1)$ follows by the Fourier series. Jensen's inequality for $\log$ under the probability kernel $K_i$ gives
$$
\begin{aligned}
\int S\log(S/d)
&\le\sum_i\log\left(\frac1d\sum_j H_{ij}(1)\right)\\
&\le d\log8+\sum_{i,j}L_{ij}
+\sum_i\log\left(\frac1d\sum_j H_{ij}(t)\right).
\end{aligned}
$$
For the second inequality bound $\max_j L_{ij}$ by the sum in that row. The last sum is at most
$$
\frac1d\sum_{i,j}H_{ij}(t)-d
=\frac2d\sum_{k\ge1} t^k|\widehat S(k)|^2\le2E
$$
by $\log x\le x-1$ and $kt^k\le\sum_{\ell=1}^k t^\ell\le d$. This proves (3).

## 3. Removing roots near high peaks

Let $\lambda=N/8$ and let $J$ range over the open arc components of $\{S>\lambda\}$. This set is not the whole circle since $\lambda\ge32d$. It has finitely many components since $S$ is real analytic. Use lengths $\ell_J$ in radians. For $w_i=\exp(-t_i+i\theta_i)$, remove index $i$ if $\theta_i\in J$ and $t_i\le\ell_J$ for some $J$. Denote the removed set by $R$ and the remaining set by $T$. We claim
$$
\sup_\theta\sum_{i\in T}K_i(\theta)\le N/2,\qquad
N\sum_{i\in R}t_i\le500E .
\tag{4}
$$

Outside the arcs the first bound is immediate. For $\theta\in J$ choose the nearer endpoint $y$, at distance $\delta\le\ell_J/2$. If $\theta_i\notin J$, then the angular distance from $y$ to $\theta_i$ is at most twice that from $\theta$ to $\theta_i$, so the same bound holds for the corresponding chord lengths. If $\theta_i\in J$ and $i\in T$, then $t_i>\ell_J$. In this case
$$
\left|\sin\frac{y-\theta_i}{2}\right|
\le\left|\sin\frac{\theta-\theta_i}{2}\right|+\delta/2,\qquad
\delta/2\le \sinh(t_i/2).
$$
In either case $K_i(\theta)\le4 K_i(y)$, using that its denominator up to a constant is $\sinh^2(t_i/2)+\sin^2((\theta-\theta_i)/2)$. Sum and use $S(y)=\lambda$.

For the second bound put $\phi_J=\operatorname{dist}(\theta,J^c)/\ell_J$ on $J$, extended by zero. Write $a_J=\int \phi_J S$. Since $\int\phi_J=\ell_J/(8\pi)$,
$$
a_J\ge\lambda\ell_J/(8\pi).
$$
For a root removed in $J$ we have throughout $J$
$$
K_i(\theta)=\frac{\sinh t_i}{\cosh t_i-\cos(\theta-\theta_i)}
\ge\frac{2t_i}{t_i^2+(\theta-\theta_i)^2}\ge\frac{t_i}{\ell_J^2},
$$
where both angles are lifted to the same arc. This uses $\cosh t-1\le(t/2)\sinh t$ and $1-\cos x\le x^2/2$. Hence
$$
\sum_{i\in R}t_i\le8\pi\sum_J\ell_J a_J
\le\frac{64\pi^2}{\lambda}\sum_J a_J^2.
\tag{5}
$$

For a Lipschitz function $f$ define $[f]^2=\sum_{k\in\mathbb Z}|k|\,|\widehat f(k)|^2$. The equivalent formula
$$
[f]^2=\iint \frac{|f(x)-f(y)|^2}{|e^{ix}-e^{iy}|^2}
$$
uses probability Haar measure in both variables. It follows by Parseval at fixed $x-y$ and integration of the squared geometric sum. Since $\phi_J$ are nonnegative with disjoint supports except for endpoints, $f=\sum_J a_J\phi_J$ satisfies
$$
[f]^2\le\sum_J a_J^2[\phi_J]^2,\qquad
[\phi_J]^2\le\|\phi_J\|_2\|\phi'_J\|_2=\frac1{4\pi\sqrt3}.
$$
Finally Cauchy–Schwarz on the Fourier coefficients gives
$$
(1-d/\lambda)\sum_J a_J^2\le\int f(S-d)\le\sqrt{2E}\,[f].
$$
Combining with (5), using $\lambda=N/8$ and $d/\lambda\le1/32$, gives
$$
N\sum_{i\in R}t_i\le\frac{256\pi}{\sqrt3}(32/31)^2 E<500E
$$
when $E>0$. If $E=0$ the removed set is empty. This proves (4).

## 4. Phase and clipping

Let $B,C$ be the finite Blaschke products with zeros $(w_i)_{i\in I}$ and $(w_i)_{i\in O}$ respectively. On the circle, for a constant $|\xi|=1$,
$$
e^{i\psi(\theta)}=\sigma z^N A^*(z)/A(z)=\xi z^N C(z)/B(z),\qquad z=e^{i\theta}.
$$
The phase has derivative and winding number
$$
\psi'=N+\sum_{i\in O}K_i-\sum_{i\in I}K_i,\qquad q=N+|O|-|I|.
$$
Writing $\langle u\rangle$ for the mean of a function of one angle, we have
$$
\int \psi' u(\psi)=q\langle u\rangle.
\tag{6}
$$
For continuous $u$ this is integration of an antiderivative. It also holds for $u(x)=\log|1+e^{ix}|$ by clipping and passage to the limit. The composed logarithm is integrable since it is $\log|P/A|$ on the circle and $P$ is nonzero.

Put $g=u(\psi)$ for this logarithm, so $\bar g=\int g=m(P)-m(A)$. Set $M=\log(N/d)$, $u_M=\max(u,-M)$ and $g_M=u_M(\psi)$. As $\langle u\rangle=0$ and $|1+e^{ix}|\ge 2|x-\pi|/\pi$ for $0\le x\le2\pi$,
$$
0\le\langle u_M\rangle\le e^{-M}/2,\qquad
\left\langle e^{|u_M|/2}\right\rangle\le 2\sqrt2.
$$
For the first inequality integrate the sublevel bound $\Pr(u<-s)\le e^{-s}/2$ over $s\ge M$. For the second use $e^{|u_M|/2}\le\sqrt2+|1+e^{ix}|^{-1/2}$ and integrate the same chord estimate.

Since $|\psi'-N|\le S$, (6) implies
$$
\int e^{|g_M|/2}\le (1+d/N)2\sqrt2+(d/N)e^{M/2}<5 .
$$
Applying $xy\le x\log x-x+e^y$ to $x=S/d$ and $y=|g_M|/2$ and using (3) yields
$$
\int S|g_M|\le 6E+14d,\qquad
N\int g_M\le q\langle u_M\rangle+\int S|g_M|\le 6E+15d.
\tag{7}
$$

## 5. Lower and upper bounds

Apply (6) with $u$ to obtain
$$
N\bar g=\sum_{i\in I}\int K_i g-\sum_{i\in O}\int K_i g.
\tag{8}
$$
The function $g$ on the circle equals $\log|B+\xi z^N C|$. Its Poisson extension majorizes the logarithm of the modulus of that analytic function. This follows by factoring its numerator and denominator as in [Section 2 of the sparse quotient argument](sparse-ratio.md). Evaluating at the zeros of $B$ and $C$ gives
$$
\int K_i g\ge
\begin{cases}
-Nt_i+\log |C(w_i)|& (i\in I),\\
\log |B(w_i)|& (i\in O).
\end{cases}
$$
Each sum of the Blaschke logarithms over its indicated index set is $-G$. Also $g\le\log 2$. This gives the upper bound in (1) immediately by (2).

For the lower bound in (8) the indices $I\cap R$ contribute at least $-500E-G$ by (4). For the remaining interior indices, (4) and (7) show
$$
\begin{aligned}
-\sum_{i\in I\cap T}\int K_i g
&\le\int S|g_M|+\frac N2\int(g_M-g)\\
&\le 9E+22d-\frac N2\bar g .
\end{aligned}
$$
The exterior indices cost at most $d\log 2$. Rearranging (8) now gives
$$
N\bar g\ge-1018 E-2G-46d\ge -2036 d\,m(A)-46d
$$
by (2), as claimed.

The [reciprocal reduction](../five.md) applies whenever $2(M(A)-1/M(A))<1$. Since $A$ cannot be reciprocal or anti-reciprocal, $m(A)\ge\log((1+\sqrt{17})/4)>0.247$. Thus for $N\ge8000d$,
$$
m(P)\ge(1-2036/8000)\,0.247-46/8000>0.178>\log 1.19 .
$$

## 6. A consequence for two unrestricted blocks

Let $U,V\in\mathbb Z[z]$ have nonzero constant terms and degrees at most $d\ge1$. Suppose $N\ge8000d$ and $M(U+z^N V)\le1.19$. Then necessarily
$$
V=\pm U,\qquad M(U+z^N V)=M(U).
$$
In particular, coprime blocks give only measure one below the threshold.

Indeed, the reciprocal reduction makes the full polynomial reciprocal or anti-reciprocal. Reversal exchanges the two separated support intervals, so $\deg U=\deg V$ and $V=\pm U^*$. The extreme coefficients of $U$ are units. Write $D=\gcd(U,U^*)$ monic and $U=DA$ over $\mathbb Z[z]$. Reversal gives $D^*=\pm D$ and $\gcd(A,A^*)=1$. If $A$ has positive degree then (1) gives $M(U+z^N V)=M(D)M(A\pm z^N A^*)>1.19$, a contradiction. Thus $A$ is constant and $V=\pm U$, as required.
