# Boundary moments with many separated angular frequencies

[Technical notebook](../notes.md)

We extend the [argument for a large root](../large-root.md). One version allows an unbounded number of contributing roots, under conditions on their angles. The second version, in Section 6, needs only a bounded count above a moving threshold and allows arbitrary angles. Neither gives the general Lehmer gap.

Let $P$ be an integer polynomial of logarithmic Mahler measure $h>0$, modified if desired by any finite product or quotient of cyclotomic polynomials. Remove a monomial and normalize at zero for $h<1/4$. We may also reverse the initial polynomial. Write its interior zeros with multiplicity as $\exp(-t_j-i\theta_j)$, $t_j>0$, and put
$$
t=\max_j t_j,\qquad h=\sum_j t_j,\qquad Y=\log(1/t),\qquad
\sigma=\frac{\log(1/h)}{2Y}.
$$
Thus $0<\sigma\le1/2$. Let $g=\log|P|-h$ on the circle with probability Haar measure. Write $D$ for the [centered counting discrepancy of the projected arguments](../salem/angular-variance.md), including the signed corrections. Use $1<p\le2$, $q=p/(p-1)$, and $|x|_{2\pi}=\operatorname{dist}(x,2\pi\mathbb Z)$ for real $x$.

## 1. Statement

Let $J_0=\{j:t_j>\sigma t\}$. Suppose its angles are separated by at least $C_*t$ modulo $2\pi$, for a sufficiently large absolute $C_*$. Assume also that for a fixed $K\ge1$ and **every** nonnegative vector $(b_i)_{i\in J_0}$,
$$
\sum_{|\theta_i+\theta_j-\theta_k-\theta_l|_{2\pi}\le t}
       b_i b_j b_k b_l
\le K\left(\sum_i b_i^2\right)^2 .
\tag{1}
$$
This is a condition on weighted counts of approximate additive relations among the angles. For example, it suffices that each interval of length $2t$ contain a bounded number of ordered pair sums, apart from the pairs of opposite angles. Indeed the opposite pairs have total weight at most $\sum b_i^2$ by separation and Cauchy–Schwarz. For the other pairs apply $2xy\le x^2+y^2$ to $x=b_i b_j$, $y=b_k b_l$ in the sum. The cross terms with opposite pairs are bounded in the same way after combining the opposite pairs into one weight.

Put $J=\{j:t_j>t\max(1/4,\sigma)\}$, $r=|J|$. For $h$ sufficiently small depending only on $K$, we claim
$$
\min(\|g\|_p,\|D\|_p)\gg_K
\left(\frac{1+Y/r}{t}\right)^{1/q}.
\tag{2}
$$
In particular both squared second norms are $\gg_K\max(1/t,\log(1/h)/h)$, since $rt\le4h$. There is no bound on $r$ in the hypotheses. When $t\ge h^2$ the two sets $J,J_0$ coincide, so no conditions at all are placed on angles outside $J$.

## 2. Arithmetic reduction on a window

Put $z_j=t_j+i\theta_j$ and
$$
a_n=\frac1n\sum_j e^{in\theta_j}(e^{nt_j}-e^{-nt_j}),\qquad
F_n=\frac1n\sum_{j\in J}e^{nz_j},\qquad
(Ux)_n=\sum_{d\mid n}\frac{\mu(d)}d x_{n/d}.
$$
Both $a_n,F_n$ are real by conjugation. With $G_n=2\widehat g(n)$ the integer Euler exponents give $(UG)_n-(Ua)_n\in\mathbb Z$ as in [Section 1 of the large-root argument](../large-root.md).

Write $r_0=|J_0|$. Divide the circle into $\lceil2\pi/t\rceil$ equal arcs and count the ordered pair sums from $J_0$ in each arc. Calling the counts $n_i$ we have $\sum n_i=r_0^2$, $\sum n_i^2\le K r_0^2$ by (1). Thus
$$
r\le r_0\ll_K t^{-1/2}.
\tag{3}
$$
Consider an interval $I$ of $M\ge1/t$ integers in $[Y/(3t),1.2Y/t]$. Under the additional condition (5) below we have
$$
\sum_{n\in I}|(Ua)_n-F_n|=o_K(M).
\tag{4}
$$
Here and below limits concern $h\to0^+$. For $j\notin J_0$, use $2\sinh x\le2x e^x$ to bound their total contribution at index $n/d$ by $2h e^{1.2Y\sigma}=2h^{0.4}$. For $j\in J_0\setminus J$ the analogous bound is $2r_0t e^{0.3Y}=O_K(t^{0.2})$. The weight $\sum_{d\mid n}1/d$ has average $O(1)$ on $I$, by counting multiples and using $\log(2Y/t)=o(M)$. For the retained roots and $d\ge2$, a sharper estimate than the crude $rte^{nt/2}$ is useful. On the windows used below we also have
$$
\mathcal A(n):=\left(\sum_{i\in J}\frac{e^{2nt_i}}{n^2}\right)^{1/2}\le C t^{-1/20}
\tag{5}
$$
for an absolute $C$. Then Hölder gives
$$
2\sum_{i\in J}t_i e^{nt_i/2}
\le2t\sqrt n\,r^{3/4}\mathcal A(n)^{1/2}
\ll_K \sqrt Y\,t^{1/10}.
$$
This bounds the retained contribution at $n/d$ for every $d\ge2$. The remaining negative exponentials for $d=1$ cost at most $r/n=o_K(1)$. This proves (4) under (5).

Suppose such a window satisfies
$$
\sum_{n\in I}\operatorname{dist}(F_n,\mathbb Z)\gg_K M .
\tag{6}
$$
Then $\sum_{n\in I}|(UG)_n|\gg_K M$. The same holds for $G_{0,n}$, twice the positive Fourier coefficients of the centered real logarithm after projecting every root onto the circle. Indeed $|G_n-G_{0,n}|\le2h$ by expansion of the linear factors, and the divisor weight has bounded average. For any sequence $x$ we have
$$
\begin{aligned}
\sum_{n\in I}|(Ux)_n|
&\le\|x\|_{\ell^q}\sum_{d\le2Y/t}\frac1d(1+M/d)^{1-1/q}\\
&\ll M^{1-1/q}\|x\|_{\ell^q}
\end{aligned}
$$
by Hölder, $\sum d^{-2+1/q}\le3$ and $\log(2Y/t)=o(\sqrt M)$. Hausdorff–Young and $G_{0,n}=-2\pi i\widehat D(n)$ now give $\min(\|g\|_p,\|D\|_p)\gg_K M^{1/q}$. It remains to produce (6) with $M\gg_K(1+Y/r)/t$.

## 3. Two estimates for a block

For integers $j$ put $w_j=(1-(jt)^2)_+^3$. For any complex coefficients $c_i$, $i\in J$, set
$$
S_j(c)=\sum_{i\in J} c_i e^{j z_i}.
$$
Uniformly for small $t$ we have
$$
t\sum_j w_j |S_j(c)|^2\asymp \sum |c_i|^2,\qquad
t\sum_j w_j |S_j(c)|^4\ll K\left(\sum|c_i|^2\right)^2 .
\tag{7}
$$
Indeed, uniformly for $0\le u\le4$,
$$
\left|t\sum_j w_j e^{utj}e^{ijx}\right|
\ll (1+(|x|_{2\pi}/t)^2)^{-1}.
$$
The trivial bound is absolute. For the decay multiply by $(1-e^{ix})^2$ and take second differences. The functions $(1-v^2)_+^3e^{uv}$ have uniformly bounded second derivatives and fixed support, so the sum of absolute second differences of the samples is $O(t)$. The kernel at $x=0$ is bounded below by an absolute positive constant, by using $|jt|\le1/2$.

For the second moment the absolute off-diagonal row sums are $O(C_*^{-2})$ by separation, so choosing the absolute $C_*$ large proves both bounds by $2|c_i c_j|\le|c_i|^2+|c_j|^2$. For the fourth moment form the bins of Section 2, this time with weights $|c_i c_j|$ on ordered pair sums. For bin totals $v_a$, condition (1) gives $\sum v_a^2\le K(\sum |c_i|^2)^2$. Bins differing by $b$ steps in circular distance contribute at most $C/(1+b^2)$ times their product, since the width is between $t/2$ and $t$. Sum over $b$ using $\sum_a v_a v_{a+b}\le\sum_a v_a^2$. This proves (7).

A consequence we will use twice is the following. Fix a sufficiently small $\tau>0$ depending only on $K$. If $\tau/10\le\|c\|_2\le4\tau$ and the numbers
$$
v_j=\frac{H}{H+j}S_j(c)
$$
are real with $H\ge Y/(3t)$, then
$$
t\sum_{|j|\le1/t} \operatorname{dist}(v_j,\mathbb Z)\gg_K 1 .
\tag{8}
$$
The prefactor lies between $1/2$ and $2$ for large $Y$. By (7) the weighted second moment is $\gg\tau^2$, while the part on $|v_j|>1/2$ is at most four times the weighted fourth moment, $O(K\tau^4)$. On the rest $\operatorname{dist}(v_j,\mathbb Z)=|v_j|\ge2v_j^2$. Since $0\le w_j\le1$, this proves (8).

## 4. A single block if there are many roots

For $H\ge Y/(2t)$ the quantity $\mathcal A(H)$ of (5) is increasing, with consecutive ratios between $1$ and $e^t$ for sufficiently large $Y$, since $t_i>t/4$ on $J$. At the first such integer it tends to zero by (3). At $H=\lfloor 1.05Y/t\rfloor$ it exceeds one for all sufficiently large $Y$ by a root with $t_i=t$.

Let $c_0>0$ be a fixed small constant depending only on $K$, to be chosen in Section 5. For $r\ge c_0Y$ take the first $H$ in this range with $\mathcal A(H)\ge\tau$. Use $c_i=e^{H z_i}/H$ in (8) to obtain (6) on $[H-1/t,H+1/t]$, since $v_j=F_{H+j}$. On this window (5) holds by direct comparison with $\mathcal A(H)$. Its length is $\gg_K(1+Y/r)/t$, as required.

## 5. Many blocks if the count is smaller

Suppose now $r<c_0Y$. Let $H_0$ be the first integer in the preceding range with $\mathcal A(H_0)\ge1$. Fix $\kappa=1/100$ and consider every integer center $H$ in
$$
H_0\le H\le H_0+\kappa Y/(rt).
$$
Use as $I$ the interval from $H_0-2/t$ to $H_0+\kappa Y/(rt)+2/t$, retaining the integers. This interval lies in $[Y/(3t),1.2Y/t]$ and satisfies (5) for sufficiently large $Y$. In fact $\mathcal A(n)\le C\exp(\kappa Y/r)$ throughout it.

At a center put $b_i=e^{Ht_i}/H$, $A=\mathcal A(H)=\|b\|_2\ge1$. For a positive integer $l$ define
$$
D_H(l)=\max\left(Atl,\ \left(\sum_{i\in J}b_i^2|l\theta_i|_{2\pi}^2\right)^{1/2}\right).
$$
There exists $l$ with $\tau/2\le D_H(l)\le\tau$. To see this, simultaneous approximation gives an integer $1\le b'\le(C A/\tau)^r$ with every angular distance at most $\tau/(10A)$, by the box principle. Also $At b'\to0$ uniformly, since
$$
\log(At b')\le -Y+(r+1)(\kappa Y/r+t)+r\log(C/\tau)
$$
and we choose $c_0$ small enough in terms of $\tau$. Thus $D_H(b')\le\tau/10$. Along its multiples the values grow without bound while consecutive values differ by at most $D_H(b')$. The first crossing of $\tau/2$ suffices.

Put $c_i=(e^{H z_i}/H)(e^{l z_i}-1)$. Then $\tau/10\le\|c\|_2\le4\tau$. The upper bound follows by the triangle inequality and $lt\le\tau/A$. For the lower bound, if the radial part of $D_H$ reaches $\tau/2$ use $t_i>t/4$ and $e^{lt_i}-1\ge lt_i$. Otherwise use $|e^{x+iy}-1|\ge (2/\pi)|y|_{2\pi}$ for $x\ge0$. The coefficients respect conjugation, so (8) applies.

For $|j|\le1/t$ write
$$
F_{H+j+l}-F_{H+j}
=\frac H{H+j} S_j(c)+
\left(\frac H{H+j+l}-\frac H{H+j}\right)
S_j\big((e^{(H+l)z_i}/H)_i\big).
$$
The second term has weighted second moment $O((l A/H)^2)=O(\tau^2/Y^2)$ by (7). Thus its weighted first moment is $O(\tau/Y)$ by Cauchy–Schwarz. The proof of (8) gives the same positive lower bound with the weights $w_j$ included. Since distance to the integers is 1-Lipschitz, (8) therefore holds also for the differences. Their distances are at most the sums of the distances of their two terms.

Now both indices lie in $[H-2/t,H+2/t]$, and each appears at most twice for fixed $H$. Sum over all the centers. Each integer belongs to $O(1/t)$ such enlarged blocks. There are $\gg_K M$ centers, since $r<c_0Y$ and $M$ counts the integers in $I$. This proves (6) and finishes (2).

## 6. A separate extension without angular assumptions

Fix $0<\delta<1$ and an integer $r_*\ge1$. Suppose at most $r_*$ indices satisfy
$$
t_j>(1-\delta)t\log(1/h)/Y .
$$
Without any separation or additive hypothesis, the conclusion is
$$
\min(\|g\|_p,\|D\|_p)\gg_{\delta,r_*}(Y/t)^{1/q}.
$$
Indeed use these retained roots in [Sections 2–4 of the large-root argument](../large-root.md), with $\varepsilon=\min(\delta/8,1/(20(r_*+1)))$. Its cluster and Gram matrix arguments require only $0<t_j/t\le1$ and at least one $t_j=t$. The limiting real exponents can include zero because distinctness of the complex exponents is what gives linear independence. In its initial arithmetic estimate use the averaged divisor sum of Section 2 above, on the window $[(1+\varepsilon)Y/t,(1+2\varepsilon)Y/t]$. The discarded roots cost at most $2h\exp((1+2\varepsilon)(1-\delta)\log(1/h))=o(1)$ times that bounded average. For the retained roots, the terms with divisors at least two cost at most $2r_*t\exp((1+2\varepsilon)Y/2)=o(1)$ times the same average. The omitted negative exponentials cost at most $r_*/n$. This proves the required approximation in mean, and the final argument of Section 2 transfers the bound to both norms.
