# Uniform specialization for a bounded degree in the second variable

[Technical notebook](../notes.md)

Use logarithmic Mahler measure $m$ and probability Haar measure on each circle. Fix an integer $k\ge1$ and let
$$
F(X,Y)=\sum_{j=0}^k A_j(X)Y^j,\qquad A_j\in\mathbb Z[X],
\qquad d=\max_j\deg A_j\ge1.
$$
Zero coefficients are allowed. Assume $\gcd(A_0,\ldots,A_k)=1$ in $\mathbb Q[X]$. Write $P_N(X)=F(X,X^N)$ for $N>d$.

**Claim.** For every $\eta>0$ there is $C_{k,\eta}>0$ such that
$$
|m(P_N)-m(F)|\le \eta+C_{k,\eta}\frac dN (1+m(F))
\qquad (N\ge C_{k,\eta}d).
\tag{1}
$$
In particular $|m(P_N)-m(F)|/(1+m(F))\to0$ uniformly as $N/d\to\infty$ with $k$ fixed. The number of terms within each block and the coefficient sizes are unrestricted. A common factor may be divided out and its measure added equally to both sides of the comparison.

The proof uses compactness for one estimate, so the resulting threshold is qualitative. Section 5 gives the corresponding positive gap for $N\ge C_k d$.

## 1. Normalizing the coefficient vector

Take the polynomial $H$ with no zeros on the closed disk, $H(0)>0$, and boundary modulus
$$
|H|^2=\sum_j|A_j|^2.
$$
It exists by pairing the zeros of $\sum_j A_j(X)A_j(1/X)$ under inversion followed by conjugation and selecting the outside ones, then scaling. There are no circle zeros by coprimality. Its degree is at most $d$. Define
$$
f_j=A_j/H,\qquad B(z)=z^d\overline{H(1/\bar z)}/H(z).
$$
Then $f=(f_j)$ has Euclidean norm one on the circle, at most one on the disk by the maximum principle, and at most $|B|$ outside the disk away from poles since $f/B$ is analytic there and at infinity.

For any polynomial of degree at most $k$, the Euclidean norm of its coefficients lies between its Mahler measure and $2^k$ times that measure. This follows by Jensen and Parseval for the lower bound and multiplication of linear factors for the upper bound. Hence
$$
0\le m(H)-m(F)\le k\log 2 .
\tag{2}
$$

Let $w_i$ be the $d$ zeros of the finite Blaschke product $B$, including zeros at zero. Put
$$
S(\theta)=\sum_i \frac{1-|w_i|^2}{|e^{i\theta}-w_i|^2},\qquad
E=\sum_{n\ge1}\frac{|\widehat S(n)|^2}{n}
=\sum_{n\ge1}\frac{|\sum_i w_i^n|^2}{n}.
$$
In particular $\int S=d$.

## 2. A resultant estimate for a vector of polynomials

We prove
$$
E\le2d\,m(H).
\tag{3}
$$
Take independent standard circular complex Gaussians $u_j,v_j$. Set $D_u=\sum_j u_j A_j$ and similarly $D_v$. Write $c=\mathbb E\log|u_0|$, which is finite by integration in polar coordinates. For every $|z|=1$ the linear combination $D_u(z)$ is a circular Gaussian scaled by $|H(z)|$, so
$$
\mathbb E\log|D_u(z)|=\log|H(z)|+c .
$$
Fubini is applicable since the expected absolute logarithm is bounded by $|\log|H(z)||+\mathbb E|\log|u_0||$. In particular $\mathbb E m(D_u)=m(H)+c$.

The resultant $\operatorname{Res}(D_u,D_v)$ is a nonzero polynomial in the $u_j,v_j$ with integer coefficients, homogeneous of degree $d$ in each group. To see it is nonzero, choose a degree-$d$ member $D_u$ and then choose a degree-$d$ member $D_v$ avoiding its finitely many roots. Each avoidance excludes a proper hyperplane by coprimality. The generic degrees are $d$, and
$$
\mathbb E\log|\operatorname{Res}(D_u,D_v)|\ge 2dc.
$$
Indeed, fixing the radii of the Gaussians, integrate in their independent phases and retain the leading coefficient in each successive variable by Jensen. The surviving monomial has integer coefficient of modulus at least one and total degree $2d$. Taking expected logarithms of the radii gives the bound. The positive part is integrable by polynomial growth, so this lower bound also gives integrability.

For each root $\alpha$ of $D_u$ put $a=\alpha/\max(1,|\alpha|)^2$, and use $b$ for the analogous folded roots of $D_v$. Taking Fourier coefficients of the expected logarithm above gives $\mathbb E\sum_a a^n=\sum_i w_i^n$ for $n\ge1$. This uses the expansion of each linear factor, including the $L^2$ boundary series in the circle case. For $0<t<1$, independence gives
$$
\sum_{n\ge1}\frac{t^n}n\left|\sum_i w_i^n\right|^2
=\mathbb E\sum_{a,b}-\log|1-ta\bar b|.
$$
For roots $\alpha,\beta$ folding to $a,b$,
$$
|1-ta\bar b|\ge\sqrt t\, |1-a\bar b|
\ge\sqrt t\,\frac{|\alpha-\beta|}{\max(1,|\alpha|)\max(1,|\beta|)} .
$$
The second inequality follows by squaring for roots on the same side of the circle, and is equality for roots on opposite sides. Thus the last expectation is at most
$$
2d(m(H)+c)-\mathbb E\log|\operatorname{Res}(D_u,D_v)|+\frac{d^2}{2}\log(1/t).
$$
Letting $t\uparrow1$ proves (3). No squarefreeness of individual polynomials is required.

## 3. Good cells

Split the angles into $N$ cells of length $a=2\pi/N$, with endpoints at integer multiples of $a$. A cell is good if $S\le\varepsilon N$ on that cell and both adjacent cells, and bad otherwise, where $0<\varepsilon<1$.

For a good cell starting at $\theta_0$, the analytic vector
$$
b(\xi)=f(e^{i(\theta_0+\xi/N)})
$$
is defined on the fixed rectangle
$$
-1<\Re\xi<2\pi+1,\qquad -1/10<\Im\xi<2.
$$
There $\|b\|_2\le\exp(C\varepsilon)$ for an absolute $C$, provided $N\ge 10$. To check the outside part, write $\theta=\theta_0+\Re\xi/N$. Each $D_i=|e^{i\theta}-w_i|$ is at least $1/N$. Indeed, if the argument of a nonzero $w_i$ is in the three cells, its own Poisson kernel at that angle gives $(1+|w_i|)/(1-|w_i|)\le\varepsilon N$. Otherwise its angular distance from $\theta$ is at least $(2\pi-1)/N$, which gives the claimed lower bound by elementary geometry. A zero $w_i=0$ gives $D_i=1$. For $z=re^{i\theta}$, $1\le r\le e^{1/(10N)}$, we have $|1-\bar w_i z|\ge D_i/2$. Therefore
$$
\log |B(z)|^2
=\sum_i\log\left(1+\frac{(r^2-1)(1-|w_i|^2)}{|1-\bar w_i z|^2}\right)
\le 4(r^2-1)S(\theta)\ll\varepsilon.
$$
This proves the assertion using Section 1.

As $\varepsilon\to0$ every sequence of such vectors has a subsequence converging locally uniformly on the rectangle to a constant unit vector. Indeed, compactness follows from the uniform analytic bound by Montel's theorem. The limit has norm at most one and attains one at interior real points. Its scalar product with one of these unit values is constant by the maximum principle, forcing the vector itself to be constant.

It follows that, for $\varepsilon$ sufficiently small depending only on $k,\eta$, the following two properties hold simultaneously on every good cell.

* The cell mean of $\log|P_N/H|$ differs from the cell mean of $m_Y(\sum_j f_j(e^{i\theta})Y^j)$ by at most $\eta$.
* There is a point $z$ of modulus $e^{-1/N}$ with argument in the cell such that $|P_N(z)/H(z)|\ge e^{-k}/2$.

For the first property, the normalized function on a cell is $\sum_j b_j(\xi)e^{ij\xi}$ for $0\le\xi\le2\pi$, since $N\theta_0$ is a multiple of $2\pi$. Along a convergent subsequence its limit is $\sum_j c_j e^{ij\xi}$ for a unit vector $c$, a nonzero analytic function. Logarithms of moduli then converge in $L^1$ on this interval. To see this, isolate the finitely many zeros of the limit in disjoint small disks, use Rouché's theorem to extract the corresponding linear factors from the approximants, and note the remaining zero-free factors converge uniformly on smaller disks. For each linear factor the logarithms converge in $L^1$ because $\log^-|x-\alpha|$ on a real interval is bounded by $\log^-|x-\Re\alpha|$, with uniformly integrable translates there. The same argument gives continuity of the circle logarithmic measure in a nonzero coefficient vector of bounded degree. Both cell means therefore tend to the same value. For the second property use the line $\Im\xi=1$. The limiting trigonometric polynomial there has mean square $\sum_j |c_j|^2e^{-2j}\ge e^{-2k}$. Both assertions follow by contradiction and compactness.

## 4. Bad runs

Assume $N\ge 640d/\varepsilon$. Each bad cell together with the two neighbors on either side has $S$-mass at least $\varepsilon/4$. In fact, some $\theta_*$ in the cell or its immediate neighbors has $S(\theta_*)>\varepsilon N$. Consider first a kernel with center within $a/2$ of $\theta_*$ and depth $t_i=-\log|w_i|\le a/2$. Its mass within distance $a$ of $\theta_*$ is at least $1/2$, by integrating the lower bound $2t_i/(t_i^2+x^2)$ over $|x|\le t_i$ around its center. If no such kernel exists, then within distance $a/2$ of $\theta_*$ each kernel is at least one quarter of its value there. For centers at distance at least $a/2$ use chord lengths as in [Section 3 of the two-block estimate](salem-boyd.md). For $t_i\ge a/2$ use $\sin^2((x+y)/2)\le2\sin^2(x/2)+2\sinh^2(t_i/2)$ when $|y|\le a/2$. A zero $w_i=0$ gives a constant kernel. Integrating gives the stated mass.

The enlarged cells overlap at most five times almost everywhere, so there are at most $20d/\varepsilon$ bad cells. At least one cell is good. Let $J$ range over the maximal runs of consecutive bad cells on the circle, with $p_J$ the number of cells in the run. We claim
$$
\sum_J p_J^2\ll \varepsilon^{-2}(d+E).
\tag{4}
$$
For $p_J<16$ this follows from the count. Otherwise put $\ell_J=ap_J$, $\phi_J=\operatorname{dist}(\theta,J^c)/\ell_J$ on the arc and zero elsewhere, and $a_J=\int \phi_J S$. The middle half of the run contains at least $p_J/4$ full cells, and their enlargements stay in $\{\phi_J\ge1/8\}$. By the mass estimate and overlap bound,
$$
a_J\ge\varepsilon p_J/640,\qquad
\int \phi_J(S-d)=a_J-dp_J/(4N)\ge a_J/2.
$$
For $f_0=\sum_{p_J\ge16}a_J\phi_J$, the Fourier estimate proved in [Section 3 of the two-block estimate](salem-boyd.md) gives
$$
\frac12\sum_{p_J\ge16}a_J^2\le\int f_0(S-d)
\le\sqrt{2E}\left(\frac1{4\pi\sqrt3}\sum_{p_J\ge16}a_J^2\right)^{1/2}.
$$
This proves (4).

For each bad run choose the point $z$ of Section 3 in a neighboring good cell. On the entire run its Poisson kernel is at least
$$
\frac{2/N}{N^{-2}+(2\pi(p_J+1)/N)^2}\ge\frac{N}{100p_J^2}.
$$
The function $P_N/H$ is analytic through the closed disk and has boundary modulus at most $\sqrt{k+1}$. The Poisson majorization of its log modulus therefore yields
$$
\int_J \log\frac{\sqrt{k+1}}{|P_N/H|}
\le\frac{100 p_J^2}N\left(k+\log(2\sqrt{k+1})\right).
$$
Here the integral uses the original probability Haar measure restricted to $J$. The integrand is nonnegative, so discarding the other arcs is allowed. The $Y$-mean for the normalized coefficient vector lies between $-k\log2$ and $0$ by Section 1. Thus the total absolute contribution of all bad runs to the difference of the two means in (1) is $\ll_k (d+E)/(\varepsilon^2 N)$ by (4). On all good cells together the absolute difference of integrals is at most $\eta$. Equations (2) and (3) give (1).

## 5. A gap for separated blocks

Take $k$ fixed. The [small two-variable measure argument](../salem/separated-blocks.md) gives $b_k>0$ and $s_k<\infty$ such that $m(F)<b_k$ forces at most $s_k$ terms in $F$. This uses the gcd hypothesis. For (1) with $\eta=b_k/4$, take $N/d$ sufficiently large depending only on $k$ that $C_{k,\eta} d/N\le b_k/(4(1+b_k))$. Then $m(F)\ge b_k$ implies $m(P_N)\ge b_k/2$. In the other case $P_N$ has at most $s_k$ terms, so [Dobrowolski and Smyth, Theorem 2](https://arxiv.org/pdf/1606.04376) gives a positive gap depending only on $k$. Consequently there are constants $c_k>0$ and $C_k>0$ such that
$$
N\ge C_kd\quad\Longrightarrow\quad m(P_N)=0\ \ \text{or}\ \ m(P_N)\ge c_k .
$$
If only one coefficient $A_j$ is nonzero then it is constant by coprimality, and the same conclusion is immediate. The proof does not provide constants uniform in $k$.
