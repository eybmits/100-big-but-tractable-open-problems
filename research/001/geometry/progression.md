# Logarithmic gain for angles near an arithmetic progression

[Technical notebook](../notes.md)

Here is a complement to [the angular dispersion estimate](dispersion.md). The count of interior roots can again be unbounded. Instead of the fourth-moment condition we assume that their angular frequencies lie close to an arithmetic progression of bounded rank. For example, the argument covers a uniform grid and bounded perturbations of size comparable to the maximum radial logarithm. It makes no assertion for unrestricted angles.

Use the notation of [the dispersion estimate](dispersion.md) with $r$ now counting **all** the interior zeros. Suppose
$$
t/4\le t_i\le t=\max_i t_i,\qquad
|\theta_i-\theta_j|_{2\pi}\ge C_* t\quad(i\ne j)
$$
where $C_*$ is a sufficiently large absolute constant. Fix an integer $s\ge1$ and $B\ge1$. Suppose there are real $\omega_1,\ldots,\omega_s$ and integers $L_a\ge1$, $m_{ia}$ with
$$
\prod_{a=1}^s L_a\le Br,\qquad |m_{ia}|\le L_a,\qquad
\left|\theta_i-\sum_{a=1}^s m_{ia}\omega_a\right|_{2\pi}\le Bt .
$$
A translation can be included as one generator with $L_a=1$. Then for all sufficiently small $h=\sum t_i$ depending only on $s,B$,
$$
\min(\|g\|_2^2,\|D\|_2^2)\gg_{s,B} \frac{\log(1/h)}{h} .
\tag{1}
$$
In particular this does not need a bound on the number of near coincidences of the angle pair sums, which can be of order $r^3$ for a uniform grid. Cyclotomic products and quotients are allowed in $g,D$ as before.

## 1. Sums over separated angular frequencies

Use $Z=\log(1/h)$ and $z_i=t_i+i\theta_i$, where the imaginary unit in this formula is understood. Write
$$
F_n=\frac1n\sum_i e^{nz_i},\qquad
a_n=F_n-\frac1n\sum_i e^{-nt_i+in\theta_i}\quad(n\ge1).
$$
For $w_j=(1-(jt)^2)_+^3$ and $S_j(c)=\sum_i c_i e^{j z_i}$, the first inequality of (7) of [the dispersion estimate](dispersion.md) gives
$$
t\sum_j w_j |S_j(c)|^2\asymp \sum |c_i|^2
\tag{2}
$$
with no use of its fourth-moment assumption. The upper estimate also holds with $t_i$ replaced by $-t_i$, since the kernel bound there is unchanged for real exponents in $[-4,4]$. In particular on an interval of integers of length at most $1/t$ the unweighted sum of $|S_j(c)|^2$ is at most $C\sum |c_i|^2/t$ when the interval is centered at zero. For arbitrary centers one absorbs the translation into the coefficients. To see the unweighted bound, the weights are uniformly positive on $|jt|\le 3/4$.

## 2. A range of blocks with growing amplitudes

Put
$$
\mathcal A(x)=\left(\sum_i e^{2xt_i}/x^2\right)^{1/2},\qquad x>0.
$$
Since $h\le rt\le4h$, the first integer $H_0\ge Z/(2t)$ with $\sqrt r\,\mathcal A(H_0)\ge1$ satisfies
$$
Z/(2t)\le H_0\le 5Z/t+1,\qquad
1\le\sqrt r\,\mathcal A(H_0)\le e^t.
$$
Indeed at the lower end use $r e^{xt}/x$ as an upper bound, tending to zero. At $5Z/t$ use $r e^{xt/4}/x$ as a lower bound, tending to infinity. The function increases in this range, with ratios over one step at most $e^t$.

Fix $\kappa=1/(20(s+1))$. Use every integer $H$ with
$$
H_0\le H\le H_0+\kappa Z/t.
$$
At each such center put $b_i=e^{Ht_i}/H$, $A=\mathcal A(H)$. Thus
$$
1\le\sqrt r\,A\le e^t h^{-\kappa}.
\tag{3}
$$
Use $I$ for the integers in the enlarged interval $[H_0-2/t,H_0+\kappa Z/t+2/t]$, with $N=\max I$ and $M=|I|$. We have $M\asymp_s Z/t$, $\min I>N/2$ for all sufficiently large $Z$, and $\sqrt r\,\mathcal A(N)\ll h^{-\kappa}$.

## 3. Finding a short difference

Choose a small absolute $\tau>0$. Define
$$
D_H(l)=\max\left(Atl,\ \left(\sum_i b_i^2|l\theta_i|_{2\pi}^2\right)^{1/2}\right)
$$
for positive integers $l$. We claim that some $l$ satisfies
$$
\frac{\tau}{2\sqrt r}\le D_H(l)\le\frac{\tau}{\sqrt r}.
\tag{4}
$$
Put $U=\sqrt r A$. Simultaneous approximation to the $s$ generators gives a positive integer $b'$ with
$$
|b'\omega_a|_{2\pi}\le\tau/(100s L_a U),\qquad
b'\le C_{s,\tau}\prod_a L_a\,U^s\le C_{s,\tau,B}\,r U^s .
$$
For example partition the $a$th circle into $\lceil 200\pi s L_a U/\tau\rceil$ equal arcs and subtract two of the first one plus the product of those counts of multiples which lie in the same box. By (3),
$$
U t b'\ll_{s,\tau,B} rt\,U^{s+1}\ll_{s,\tau,B} h^{1-\kappa(s+1)}\to0.
$$
Therefore $|b'\theta_i|_{2\pi}\le\tau/(100U)+Btb'\le\tau/(20U)$ for all sufficiently small $h$. This gives $D_H(b')\le\tau/(10\sqrt r)$. As in [the large-root argument](../large-root.md), along the multiples of $b'$ the values grow without bound and adjacent values differ by at most $D_H(b')$. The first crossing proves (4).

Take $c_i=e^{H z_i}(e^{l z_i}-1)/H$. Equation (4) and $t/4\le t_i\le t$ give
$$
\tau/(10\sqrt r)\le\|c\|_2\le4\tau/\sqrt r,\qquad tl\le\tau/U\le\tau .
$$
For the lower bound use $|e^{x+iy}-1|\ge\max(x,(2/\pi)|y|_{2\pi})$ when $x\ge0$. For the upper bound use $e^{lt}-1\le2lt$ and the triangle inequality.

For $|j|\le1/t$ the leading term $V_j=H S_j(c)/(H+j)$ is real and has modulus at most $2e\sqrt r\|c\|_2\le8e\tau<1/2$ by choosing $\tau$ small. Its weighted second moment with weights $tw_j$ is at least $c_*\tau^2/r$ for some absolute $c_*>0$ by (2). The difference
$$
F_{H+j+l}-F_{H+j}-V_j
=\left(\frac H{H+j+l}-\frac H{H+j}\right)
   S_j\big((e^{(H+l)z_i}/H)_i\big)
$$
has weighted second moment $O((lA/H)^2)=O(\tau^2/(r Z^2))$ by (2). Since distance to the integers is 1-Lipschitz and equals $|V_j|$ on the leading term, its weighted second moment for $F_{H+j+l}-F_{H+j}$ is $\gg 1/r$.

The two indices in every difference belong to $[H-2/t,H+2/t]$. Each occurs at most twice for fixed $H$. Use the triangle inequality for distances modulo one, square, remove $w_j\le1$, and sum over all centers. There are $\gg_s M$ centers, and each integer belongs to $O(1/t)$ such enlarged blocks. We conclude that
$$
\sum_{n\in I}\operatorname{dist}(F_n,\mathbb Z)^2\gg_s M/r .
\tag{5}
$$

## 4. Lower frequencies cost little

First, $\sum_{n\in I}|F_n-a_n|^2\ll M r t^2/Z^2=o(M/r)$ by (2) with the negative radial shifts, since $n\gg Z/t$ there. Explicitly, partition into intervals of length at most $1/t$, apply the unweighted bound in Section 1 with the exponentials at the center absorbed into the coefficients, and use $rt\le4h$.

We also have
$$
\sum_{1\le n\le N/2}|a_n|^2=o(M/r).
\tag{6}
$$
For this estimate write
$$
a_n=\int_{-1}^1\sum_i t_i e^{n u t_i+in\theta_i}\,du .
$$
The upper estimate in (2) is uniform for $t_i$ replaced by $u t_i$ with $|u|\le1$. On subintervals of length at most $1/t$, centering the frequencies as before and using Cauchy–Schwarz in $u$ therefore bounds the total in (6) by
$$
C M t^2\sum_i e^{N t_i}
\le C M t^2 N\sqrt r\,\mathcal A(N)
\ll M t Z h^{-\kappa}.
$$
This is $o(M/r)$ by $rt\le4h$.

## 5. Using finite-group variance instead of inversion

Put $L_n=[z^n]\log P$ as a formal coefficient and $G_n=2\widehat g(n)$, so $L_n=G_n-a_n$. The integer-valued function $Q_n$ of [Section 1 of the variance proof](../variance.md) has mean $L_n$. Its variance bounds the squared distance of that mean to the nearest integer. By Parseval,
$$
\operatorname{dist}(L_n,\mathbb Z)^2
\le\sum_{d\mid n,\ d>1}\frac{\varphi(d)}{d^2}|L_{n/d}|^2 .
\tag{7}
$$
Since $\min I>N/2$, upon summing (7) over $n\in I$ each $|L_i|^2$ with $i\le N/2$ has total weight at most $\sum_{d:N/2<id\le N}1/d\le2$. Thus
$$
\sum_{n\in I}\operatorname{dist}(F_n,\mathbb Z)^2
\ll \sum_{n\le N}|G_n|^2 + o(M/r)
$$
using (6) and the first estimate of Section 4. By (5) and Parseval this proves $\|g\|_2^2\gg_s M/r\gg_s Z/h$.

For the projected angular discrepancy, twice the positive Fourier coefficients $G_{0,n}$ of the projected log modulus differ from $G_n$ by a sum over all off-circle roots. The original polynomial is reciprocal or anti-reciprocal in our range of small $h$, by the [reciprocal reduction](../five.md), and its cyclotomic corrections are already on the circle. Hence, up to sign,
$$
G_n-G_{0,n}=2\sum_i e^{in\theta_i}(1-e^{-nt_i})/n
=2\int_0^1\sum_i t_i e^{-nut_i+in\theta_i}\,du .
$$
The argument of (6) now bounds the sum of these squared differences up to $N$ by $C M r t^2=o(M/r)$. Therefore $\sum_{n\le N}|G_{0,n}|^2\gg_s Z/h$ as well. Since $G_{0,n}=-2\pi i\widehat D(n)$ this finishes (1).
