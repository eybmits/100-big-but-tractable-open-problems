# Combining two conditions on the angles

[Technical notebook](notes.md) · [Block estimates](geometry/dispersion.md) · [Progression argument](geometry/progression.md)

This note interpolates between the fourth-moment and progression arguments. In particular it allows the rank and the fourth-moment parameter to grow together. Write $h=\log M(P)>0$, $Z=\log(1/h)$ and let $t_i,\theta_i,t,r,g$ have the meanings in [the progression argument](geometry/progression.md). Thus the $r$ interior zeros are $\exp(-t_i-\mathrm i\theta_i)$, $t=\max t_i$, $\sum t_i=h$ and $g$ is the centered logarithm with arbitrary cyclotomic corrections. Assume $t/4\le t_i\le t$ and that the angles are separated by at least $C_*t$ modulo $2\pi$ for a sufficiently large absolute $C_*$. Let $1\le K\le r$ be an admissible constant in the weighted pair-sum inequality (1) of [the block estimates](geometry/dispersion.md), imposed on **all** $r$ angles. The choice $K=r$ is always allowed under separation. Indeed the graph on ordered pairs connecting sums within $t$ has maximum row sum at most $r$ by fixing one member of the second pair.

For all sufficiently small $h$,
$$
\int |g|^2\gg \frac1{Kt}.
\tag{1}
$$
There is a gain if the angles can be written
$$
\theta_i=\sum_{a=1}^s m_{ia}\omega_a+O(t)\pmod{2\pi},\quad
|m_{ia}|\le L_a,\qquad
\prod_{a=1}^s L_a\le r h^{-1/4},\qquad
s\log(2s)\le Z/10,
\tag{2}
$$
where $s\ge1$, the $m_{ia}$ are integers, $L_a\ge1$, and the $O(t)$ error is at most $t$. Then
$$
\int |g|^2\gg \frac{Z}{sKt}.
\tag{3}
$$
In particular this gives the logarithmic gain $Z/h$ when $sK\ll r$. There is no bounded-rank hypothesis in (1). The separation and comparability hypotheses in both estimates are genuine restrictions.

## 1. Energy at a block center

Use $z_i=t_i+\mathrm i\theta_i$ and put
$$
A(x)=\frac{(\sum_i e^{2xt_i})^{1/2}}x,\qquad
F_n=\sum_i e^{nz_i}/n,\qquad
W=Z+\log(r/K).
$$
For $x\ge Z/(2t)$ the function $A(x)$ is increasing. At that endpoint $\sqrt K A(x)\le 8\sqrt h/Z$. At $x=8W/t$ the quantity $\sqrt K A(x)$ exceeds one for large $Z$, since
$$
\sqrt K A(x)\ge\frac{\sqrt{Kr}\,t}{8W} e^{2W}\ge\frac{h\sqrt{K/r}}{8W}e^{2W}.
$$
Fix a sufficiently small absolute $\tau>0$. For (1) take the first integer $H$ after the lower endpoint with $\sqrt K A(H)\ge\tau$. For (3) take the first such integer $H_0$ with $\sqrt K A(H_0)\ge1$ and use all integer centers
$$
H_0\le H\le H_0+\frac{Z}{40s t}.
$$
Ratios over one step are at most $e^t$. Thus for (1) $\sqrt K A(H)\in[\tau,2\tau]$, and for (3) $1\le U=\sqrt K A(H)\le e^t h^{-1/(40s)}$.

Use weights $w_j=(1-(jt)^2)_+^3$. For $S_j(c)=\sum c_i e^{j z_i}$, the estimates (7) of [the block argument](geometry/dispersion.md) give
$$
t\sum_j w_j|S_j(c)|^2\asymp\|c\|_2^2,\qquad
t\sum_j w_j|S_j(c)|^4\ll K\|c\|_2^4
$$
with absolute constants. Suppose $S_j(c)$ is real and $\tau/(10\sqrt K)\le\|c\|_2\le4\tau/\sqrt K$. Multiplying $S_j(c)$ by $H/(H+j)$ on the support of $w$ leaves these estimates valid up to absolute factors. The weighted second moment on values exceeding $1/2$ in modulus is at most four times the fourth moment, hence $O(\tau^4/K)$. For sufficiently small fixed $\tau$ this leaves weighted second moment $\gg\tau^2/K$ on the other values. Their distances to the integers equal their moduli. In (1), $c_i=e^{Hz_i}/H$ thus gives
$$
t\sum_{|j|\le1/t} w_j\operatorname{dist}(F_{H+j},\mathbb Z)^2\gg1/K.
\tag{4}
$$

## 2. A difference for the longer interval

For (3) choose a positive integer $b$ with $|b\omega_a|_{2\pi}\le \tau/(100s L_a U)$ simultaneously, where $|\cdot|_{2\pi}$ denotes distance to $2\pi\mathbb Z$. The box principle gives
$$
b\le(C s/\tau)^s U^s\prod_a L_a,\qquad
Utb\ll (C s/\tau)^s h^{3/4} U^{s+1}=o(1).
$$
Indeed $rt\le4h$, $s\log(2s)\le Z/10$ implies $s=o(Z)$ uniformly, and $U^{s+1}\ll h^{-1/20}$. Consequently $|b\theta_i|_{2\pi}\le\tau/(20U)$. Use
$$
D(l)=\max\left(A(H)tl,\ \left(\sum_i e^{2Ht_i}|l\theta_i|_{2\pi}^2/H^2\right)^{1/2}\right).
$$
The first crossing along multiples of $b$ gives $\tau/(2\sqrt K)\le D(l)\le\tau/\sqrt K$ by subadditivity. As in [Section 3 of the progression argument](geometry/progression.md), $c_i=e^{Hz_i}(e^{lz_i}-1)/H$ satisfies the norm requirements above and $tl\le\tau/U$. The difference $F_{H+j+l}-F_{H+j}$ equals $H S_j(c)/(H+j)$ plus a term of weighted second moment $O((l A(H)/H)^2)=O(\tau^2/(K Z^2))$ from changing the denominator. This follows by the same upper block bound with coefficients $e^{(H+l)z_i}/H$. The distance function is 1-Lipschitz. Thus (4) holds for the differences at each center.

Enlarge the chosen range of centers by $2/t$ at each end and call the resulting integer interval $I$, of cardinality $M$ and last index $N$. In (1) we have $M\asymp1/t$ and (4) gives $\sum_{n\in I}\operatorname{dist}(F_n,\mathbb Z)^2\gg M/K$. In (3) the same lower bound follows by the triangle inequality for distances modulo one, summing over the $\asymp M$ centers, since each index occurs at most twice per center and for $O(1/t)$ centers in total. Here $M\asymp Z/(st)$.

## 3. Transfer to the real logarithm

We have $\min I>N/2$, $N\ll W/t$ and $A(N)\ll h^{-1/40}/\sqrt K$. With $a_n$ the signed exponential sum of [Section 1 of the progression argument](geometry/progression.md), the upper second-moment estimates of Section 4 there give
$$
\sum_{n\in I}|F_n-a_n|^2\ll M r t^2/Z^2=o(M/K).
$$
For the earlier indices use $O(Nt+1)$ intervals of length at most $1/t$ in the same integral representation of $a_n$, so
$$
\sum_{n\le N/2}|a_n|^2\ll N t^2\sum_i e^{Nt_i}
\le (Nt)^2\sqrt r\,A(N)
\ll W^2\sqrt{r/K}\,h^{-1/40}=o(M/K).
$$
For the last equality multiply by $K/M\ll Kt$, use $rt\le4h$ and $W^2\sqrt{K/r}\ll Z^2$ for large $Z$. The finite-group variance argument of Section 5 there now transfers the lower bound $M/K$ to $\sum |G_n|^2=2\int |g|^2$, proving both statements.
