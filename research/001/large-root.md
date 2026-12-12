# An extra logarithm when one root carries a fixed fraction

[Technical notebook](notes.md) · [General variance bound](variance.md) · [One exterior root](one-root.md)

Let $P$ be an integer polynomial of logarithmic Mahler measure $h>0$, with arbitrary cyclotomic products and quotients allowed as corrections. On the circle put $g=\log|P|-h$, using probability Haar measure. Fix $0<\delta\le1$. Suppose $P$ has an exterior root with $\log|\alpha|\ge\delta h$, or a nonzero interior root with $-\log|\alpha|\ge\delta h$. No bound on the number of the remaining roots is needed.

**Claim.** For sufficiently small $h$ depending only on $\delta$ and $1<p\le2$, $q=p/(p-1)$,
$$
\|g\|_p\gg_\delta \left(\frac{\log(1/h)}{h}\right)^{1/q}.
\tag{1}
$$
In particular the variance is $\gg_\delta\log(1/h)/h$. This strengthens the [general estimate](lp.md) in this range. The hypothesis covers every fixed bound on the number of exterior roots, including Salem polynomials. It need not hold uniformly when the radial mass is spread among a growing number of roots.

## 1. The phase determined by the interior zeros

Remove a monomial and reverse the polynomial if needed so that an interior zero carries the stated fraction. Normalize at zero and use [the formal logarithm argument](moments.md). Write the interior zeros with multiplicity as $\exp(-t_j-i\theta_j)$ with $t_j>0$, and put $t=\max t_j$. Thus $\delta h\le t\le h=\sum_j t_j$. Put
$$
a_n=\frac1n\sum_j e^{in\theta_j}(e^{nt_j}-e^{-nt_j}),\qquad
G_n=2\widehat g(n),\qquad
(Ux)_n=\sum_{d\mid n}\frac{\mu(d)}d x_{n/d}.
$$
The formal logarithm of the normalized Blaschke product has coefficient $-a_n$. The Euler exponents are integral, so $(UG)_n-(Ua)_n\in\mathbb Z$. The sums are real by conjugation.

Put $Y=\log(1/t)$, $R=Y/t$, $r_0=\lceil 2/\delta\rceil$, $\varepsilon=1/(20(r_0+1))$, and let $J$ consist of the integers in
$$
[(1+\varepsilon)R,(1+2\varepsilon)R].
$$
For $n\in J$ we have, uniformly,
$$
(Ua)_n = F_n+o_\delta(1),\qquad
F_n=\frac1n\sum_{t_j>t/2} e^{n(t_j+i\theta_j)} .
\tag{2}
$$
In fact the total of the terms with divisors $d\ge2$ in $Ua$ is at most $2h e^{nt/2}(1+\log n)$, using $2\sinh x\le2x e^x$ for $x\ge0$. The indices with $t_j\le t/2$ cost at most $2h e^{nt/2}$ at $d=1$, and the discarded negative exponentials for the rest cost at most $r_0/n$. All three estimates tend to zero. There are $1\le r\le r_0$ terms left.

It suffices to show
$$
\sum_{n\in J}\operatorname{dist}(F_n,\mathbb Z)\gg_\delta R.
\tag{3}
$$
Indeed, the left side is then bounded above by $o_\delta(R)+\sum_{n\in J}|(UG)_n|$. Each $|G_i|$ has total weight at most $\sum_{d:\,id\in J}1/d\le 2$ in the latter sum. Therefore $R\ll_\delta\sum_{i\le2R}|G_i|$. Hölder and the Hausdorff–Young inequality give (1).

## 2. Selecting many blocks with nonvanishing leading sums

Suppose (3) fails along a sequence with $h\to0$, so that the ratio of the left side to $R$ tends to zero. Pass to subsequences throughout. Fix $r$, label the retained terms, and write $z_j=t_j+i\theta_j$. For every pair take limits of the differences $(t_j-t_k)/t$ and of the principal angular differences divided by $t$, allowing infinite limits. Group indices into clusters $C$ when both limits are zero. Choose in each cluster a leader $c$ of largest $t_j$ there, fixed along the subsequence. Use lifts of the arguments near that leader. Thus $z_j-z_c=o(t)$ for $j\in C$.

Consider integers $H$ with $H/R$ in the interval
$$
I=[1+5\varepsilon/4,\,1+7\varepsilon/4].
$$
There are constants $\kappa,\eta>0$ along this subsequence such that at least $\eta R$ of these integers satisfy, simultaneously in every cluster,
$$
\left|\sum_{j\in C}e^{H(z_j-z_c)}\right|\ge\kappa .
\tag{4}
$$
To prove it, multiply the sums over all clusters and view the product as a function of $x=H/R$. It is a bounded finite sum of exponentials with exponents $R\sum_C(z_j-z_c)$ of nonpositive real part. The all-leader choice gives exponent zero. Pass to subsequences so that real parts converge in $[-\infty,0]$ and imaginary differences have finite or infinite limits. Terms whose real parts tend to $-\infty$ vanish uniformly on $I$. Group the remaining terms by bounded imaginary differences. After removing a common imaginary frequency from each group its sum converges uniformly on $I$ to a finite exponential sum, nonzero as an analytic function because its value at zero is the number of terms in that group. Cross terms between groups go to zero upon integration by the Riemann–Lebesgue lemma. The integral of the squared modulus therefore has positive lower limit. The samples at $H/R$ have the same limit after multiplication of their sum by $1/R$, since the original exponents have modulus $o(R)$ and the squared modulus has derivative $o(R)$ on $I$. Each factor has modulus at most $r_0$. This proves (4).

## 3. A step chosen for each block

Take a good $H$ from (4). Put
$$
A_j=e^{Ht_j}/H,\quad A=e^{Ht}/H,\quad
D(b)=\max\left(Atb,\ \max_j A_j\,\operatorname{dist}(b\theta_j,2\pi\mathbb Z)\right)
$$
for positive integers $b$. We have $A\to\infty$ uniformly and $A\le t^{-2\varepsilon}$. Fix a sufficiently small constant $\tau>0$ depending only on $r_0$. By simultaneous approximation there is $1\le b\le\lceil 20\pi A/\tau\rceil^r$ with every angular distance at most $\tau/(10A)$. This follows by partitioning the $r$-torus into equal boxes and taking the difference of two of the first $1+\lceil20\pi A/\tau\rceil^r$ multiples in one box. Since $t A^{r+1}\to0$, also $Atb\le\tau/10$ eventually. Thus $D(b)\le\tau/10$. The values $D(kb)$ grow without bound because of the first term, and consecutive ones differ by at most $\tau/10$ by the triangle inequality. Taking the first crossing of $\tau/2$ gives a positive integer $l$ with
$$
\tau/2\le D(l)\le\tau,\qquad tl\le\tau/A=o(1).
\tag{5}
$$
For $d_j=A_j(e^{lz_j}-1)$ we have
$$
\max_j |d_j|\le 4\tau,\qquad \max_j |d_j|\ge \tau/\pi.
\tag{6}
$$
The upper bound follows from (5) and $tl=o(1)$. For the lower bound use a root with $t_j=t$ if $Atl\ge\tau/2$, and otherwise use $|e^{x+iy}-1|\ge (2/\pi)\operatorname{dist}(y,2\pi\mathbb Z)$ for $x\ge0$.

For $H\le n\le H+1/t$ the indices $n,n+l$ belong to $J$ for sufficiently small $t$. Write $x=t(n-H)$. Uniformly for those indices,
$$
F_{n+l}-F_n=\sum_{j=1}^r d_j e^{x t_j/t}e^{in\theta_j}+o(1).
\tag{7}
$$
Replacing $1/(n+l)$ by $1/n$ costs $O_{r_0}(A l/H)=O_{r_0}(\tau/Y)$, and then $H/n=1+O(1/Y)$. Thus choosing for instance $\tau=1/(100r_0)$ makes the modulus of (7) at most $1/2$ for all large indices of the sequence.

## 4. The difference cannot be small on most of a good block

For $j\in C$ we have
$$
d_j=(A_j/A_c)d_c+o(1)
$$
uniformly, since $A_j l|z_j-z_c|\le A l\,o(t)=o(1)$. Also $n-H\le1/t$. Thus, with a uniform $o(1)$ error, the cluster contributes in (7)
$$
D_C e^{x t_c/t}e^{i(n-H)\theta_c},\qquad
D_C=d_c e^{iH\theta_c}\sum_{j\in C} e^{H(z_j-z_c)} .
$$
By (4), (6) and $A_j/A_c\le1$, at least one $|D_C|$ is bounded below by a positive constant, uniformly over good $H$.

The average over this block of the squared modulus of the resulting sum is bounded below by a positive constant independent of good $H$ along the chosen subsequence. To see it, form the Gram matrix of the displayed functions of $n-H$. Between leaders whose angular differences divided by $t$ diverge in modulus, entries tend to zero by the finite geometric series formula, since the modulus of the angular difference is at most $\pi$ in principal value. Within any group of bounded scaled differences, subtract one common angular frequency. The matrix entries then converge by Riemann sums to the Gram matrix on $[0,1]$ of exponentials with distinct complex exponents. Here we may first take limits of each $t_c/t\in[1/2,1]$. Equal limiting exponents would put the two leaders in the same cluster. The limiting matrix is positive definite by linear independence of exponentials, for example by differentiating at zero. There are only finitely many groups. This proves the claimed lower bound, including the uniform error in (7).

Consequently $\sum_{H\le n\le H+1/t}|F_{n+l}-F_n|\gg1/t$. Each difference is real and has modulus at most $1/2$. Its modulus is therefore at most the sum of the distances of $F_n$ and $F_{n+l}$ from the nearest integers. Both indices lie in $[H,H+2/t]$, and for each fixed $H$ each index occurs at most twice. Sum over the at least $\eta R$ good choices of $H$. Every integer belongs to $O(1/t)$ of these enlarged blocks, so the sum of the distances on $J$ is $\gg R$, contradicting the assumed sequence. This proves (3), and hence (1).

## 5. More general distributions of the radial mass

Here is a version allowing $t/h$ to tend to zero. Fix $0<\sigma<1$ and an integer $r_*>0$. Suppose at most $r_*$ interior roots satisfy
$$
t_j>(1-\sigma)t\frac{\log(1/h)}{Y}.
$$
Retain exactly those roots, including at least one with $t_j=t$. Take $\varepsilon=\min(\sigma/8,1/(20(r_*+1)))$. The conclusion now is
$$
\int_{\mathbb T}|g|\min(1,|g|/R)\gg_{\sigma,r_*}1,\qquad
\|g\|_p\gg_{\sigma,r_*}R^{1-1/p}\quad(1\le p\le2),\qquad R=Y/t.
\tag{8}
$$

To check the change in (2), only an average $o(1)$ error over $J$ is needed. The discarded roots in all divisors together contribute in modulus at most
$$
2h^{1-(1+2\varepsilon)(1-\sigma)}\sum_{d\mid n}\frac1d .
$$
For retained roots the terms with divisors $d\ge2$ contribute at most $2 r_* t^{1-(1+2\varepsilon)/2}\sum_{d\mid n}1/d$. Both bounds have mean $o(1)$ since $\sum_{n\le2R}\sum_{d\mid n}1/d\le 2R\sum_{d\ge1}d^{-2}$. The negative exponentials for retained roots at $d=1$ are still negligible. Sections 2–4 use only $0\le t_j/t\le1$ for retained roots, with one ratio equal to one. In particular the Gram matrices remain positive definite even if some ratios tend to zero. Thus $\sum_{i\le2R}|G_i|\gg_{\sigma,r_*}R$.

For any decomposition $g=u+v$, the triangle inequality and Parseval give
$$
\sum_{i\le2R}|G_i|\le4R\|u\|_1+2\sqrt{2R}\,\|v\|_2.
$$
Use $u=g$ on $|g|>R$ and zero elsewhere, with $v=g-u$. This forces the first inequality of (8), and $\min(1,x)\le x^{p-1}$ for $x>0$ gives the second. The same truncated conclusion on scale $R$ follows under the original fixed-fraction hypothesis directly from Section 1.

One can also project every nonzero root radially onto the unit circle before computing the centered boundary logarithm. Its positive Fourier coefficients, doubled, change by at most $\sum_j|\log|\alpha_j||=2h$ at each index, where this sum now runs over all nonzero roots of the original polynomial. This follows by expanding the logarithm of each linear factor and using $(1-e^{-nu})/n\le u$ for $u\ge0$. The total change is $O(Rh)=o(R)$ on the prefix, so (8) holds for the projected logarithm as well.
