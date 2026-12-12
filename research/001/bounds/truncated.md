# A truncated second moment and uniform bounds for all intermediate powers

[Technical notebook](../notes.md)

Use the notation of [the boundary moment argument](../lp.md). Let $P,Q$ be coprime integer polynomials with $|P(0)|=|Q(0)|=1$, and put
$$
h=\log M(P)+\log M(Q),\qquad
g=\log|P/Q|-\int_{\mathbb T}\log|P/Q|.
$$
All circle norms and integrals use probability Haar measure. For $0<h<1/4$ we prove
$$
\boxed{\displaystyle \int_{\mathbb T}|g|\min(1,h|g|)\gg1.}
\tag{1}
$$
In fact, for every decomposition $g=u+v$,
$$
\|u\|_1+\sqrt h\,\|v\|_2\gg1 .
\tag{2}
$$
All constants here are absolute. Consequently, simultaneously for $1\le p\le2$,
$$
\int_{\mathbb T}|g|^p\gg h^{1-p}.
\tag{3}
$$
This removes the dependence of the constant on $p$ in the preceding moment estimates. For $p=1$ the result (1) gives information on the distribution of the boundary logarithm. The [compression argument](../geometry/short.md) gives a stronger bound on its first norm in the polynomial case.

Indeed (2) implies (1) by taking $u=g\mathbf1_{\{|g|>1/h\}}$ and $v=g-u$, and (1) implies (3) by $\min(1,t)\le t^{p-1}$ for $t>0$. For instance (1) precludes uniform integrability of $g$ along a sequence with $h\to0^+$. Below any fixed amplitude $K$ the contribution to (1) is at most $hK^2$.

## 1. The finite prefix

Normalize signs to give constant terms one and use the analytic functions $B_+,B_-,B=B_+B_-$ of [Section 1 of the boundary moment argument](../lp.md). Recall that $\|B\|_\infty=e^h$ and $\|B-1\|_2^2=e^{2h}-1$, and that the primitive $S_B H$ of $BH'$ vanishing at zero satisfies
$$
\|S_B H\|_2\ll\|H\|_2
$$
by the Laplacian argument there. The same holds for $S_{B_\pm}$ and $S_{B-1}$. Write $G_n=2\widehat g(n)$ for $n\ge1$ and $G_0=0$. For the formal series $L=\log(P/Q)$ one has
$$
L=S_B G + D - S_{B-1}L,\qquad
D=S_{B_-} B_+-S_{B_+} B_- .
\tag{4}
$$
In particular $\|D\|_2\ll\sqrt h$, since constants can be removed from the inputs.

Set $L^{[N]}(z)=\sum_{n=1}^N L_n z^n$ and $M=\|L^{[N]}\|_2$. For sufficiently small $h$ take the first $N$ with $M\ge c_0 h^{-1/2}$ for a sufficiently small fixed $c_0>0$. Such $N$ exists as explained in [Section 1 there](../lp.md). With this choice the arithmetic estimate in Sections 2–3 there gives
$$
|\langle S_B G,L^{[N]}\rangle|\ge M^2/2.
\tag{5}
$$
More explicitly, (3) of [the variance argument](../variance.md) and (3) of [the boundary moment argument](../lp.md) bound the pairing of the last two terms of (4) with $L^{[N]}$ by $C M^2\sqrt h(1+\|L^{[N-1]}\|_2)\le M^2/2$. We use circle pairings linear in the first entry.

We also have
$$
\|(S_B G)^{[N]}\|_2\ll M .
\tag{6}
$$
In fact (4) gives this by the $L^2$ operator estimates, since the prefix of $S_{B-1}L$ depends only on the prefix of $L$, and $M\ge1$ once $h$ is sufficiently small. Two further bounds are
$$
\|L^{[N]}\|_4\ll M^{3/2},\qquad
\sum_{N/2<n\le N}|L_n|\ll M^2 .
\tag{7}
$$
The first is [the finite Fourier lemma, (1) for $m=2$](hardy.md). The second follows from its coefficient inequality (3) by summing $1/d$ over $N/(2i)<d\le N/i$ for each $i\le N$, a sum bounded by an absolute constant.

## 2. A smoothed operator of weak type $(1,1)$

Fix a real smooth function $\chi$ with $0\le\chi\le1$, equal to one on $[-1/2,1/2]$ and zero outside $(-1,1)$. For any integrable circle function $f$ put
$$
G_f(z)=2\sum_{j\ge1}\widehat f(j)z^j,\qquad
T_N f(z)=\sum_{n=1}^N\chi(n/N)[z^n]\,(S_B G_f)\, z^n .
$$
In particular $G_g=G$. Uniformly in $B,N$ we claim
$$
\|T_N f\|_2\ll\|f\|_2,\qquad
\Pr\{|T_N f|>\lambda\}\ll\lambda^{-1}\|f\|_1\quad(\lambda>0).
\tag{8}
$$
The first inequality is immediate from the $L^2$ bound for $S_B$. For the second we give the kernel argument.

Use coordinates $z=e^{2\pi i x}$ in turns. The kernel $K_N(x,y)$ integrating against $f(e^{2\pi i y})$ is
$$
2\sum_{j\ge1}e^{2\pi i j(x-y)}j
\sum_{l\ge0}B_l z^l\frac{\chi((j+l)/N)}{j+l}.
$$
Here $B_l=[z^l]B$. For circular distance $t=\operatorname{dist}(x,y)>0$ we show
$$
|\partial_y K_N(x,y)|\ll t^{-2}.
\tag{9}
$$
Apart from an absolute factor, this derivative is the exponential sum with weights
$$
a(s)=s^2\sum_{l\ge0}B_l z^l\frac{\chi((s+l)/N)}{s+l}
$$
at $s=j$. For real $s>0$ and $0\le k\le3$,
$$
|a^{(k)}(s)|\ll_k s^{1-k}.
$$
Indeed only $s\le N$ matters. Differentiating the inner sum produces terms with weights $N^{-b}\chi^{(b)}((s+l)/N)(s+l)^{-1-c}$ for $b+c$ the number of derivatives on that sum, times fixed constants. Insert
$$
(s+l)^{-1-c}=\frac1{c!}\int_0^1 r^{s+l-1}(\log(1/r))^c\,dr .
$$
For $0<r<1$, Fourier inversion of $\chi^{(b)}$ bounds
$$
\left|\sum_{l\ge0} B_l (rz)^l\chi^{(b)}((s+l)/N)\right|
\le \|B\|_\infty\|\widehat{\chi^{(b)}}\|_{L^1(\mathbb R)}\ll_b1,
$$
since the inner power series in the inversion integral is $B$ at a rotation of $rz$. The resulting bound is $O_k(N^{-b}s^{-1-c})$, which gives the claimed derivative estimates after including $s^2$.

Decompose the positive integers smoothly at dyadic scales $J=1,2,4,\dots$, using the weights $\chi(j/(2J))-\chi(j/J)$, which sum to one for $j\ge1$. On each block $J/2\le j\le2J$ the exponential sum is $O(J^2)$. Three finite differences of the weights including $a(j)$ have total absolute sum $O(J^{-1})$ by the derivative bounds and the fundamental theorem of calculus. Thus multiplying the sum by $(1-e^{2\pi i(x-y)})^3$ gives a bound $O(J^{-1})$. Summing $\min(J^2,J^{-1}t^{-3})$ over the scales proves (9).

For completeness, assume $\lambda>\|f\|_1$, the other case being immediate. Select maximal dyadic intervals $I$ where the average of $|f|$ exceeds $\lambda$. Their total length is at most $\|f\|_1/\lambda$, and their averages are at most $2\lambda$. Replace $f$ by its average on each such interval to get $f_0$, and write $f=f_0+\sum_I b_I$, where $b_I$ is supported on $I$ with mean zero. We have $\|f_0\|_2^2\le2\lambda\|f\|_1$ by differentiation of integrals, and $\sum_I\|b_I\|_1\le2\|f\|_1$. The first bound in (8) and Chebyshev handle $f_0$. Outside the concentric triple interval $3I$, subtracting the kernel at the center $y_I$ and applying (9) gives
$$
|T_N b_I(x)|\ll \|b_I\|_1\, |I|\operatorname{dist}(x,y_I)^{-2}.
$$
Its integral off $3I$ is $O(\|b_I\|_1)$. Summing, using Markov's inequality and adding the measure of the triple intervals proves (8).

## 3. Testing the decomposition

Write $g=u+v$, $a=\|u\|_1$, $b=\|v\|_2$. It suffices to show $a+b/M\gg1$. Suppose $b\le M$, since otherwise this is immediate. The smoothed part of the pairing (5) with $v$ costs at most $C b M$ by (8). For the part with $u$ use (6) to obtain
$$
\|T_N u\|_2\le\|T_N g\|_2+\|T_N v\|_2\ll M .
$$
Its distribution function is therefore bounded by $C\min(a/\lambda,M^2/\lambda^2)$ by (8). Integrating this bound against $(4/3)\lambda^{1/3}\,d\lambda$ and splitting at $\lambda=M^2/a$ gives $\|T_N u\|_{4/3}\ll a^{1/2}M^{1/2}$, also immediate for $a=0$. By (7),
$$
|\langle T_N g,L^{[N]}\rangle|\ll bM+a^{1/2}M^2.
\tag{10}
$$

For the remaining part put $R(z)=\sum_{n=1}^N(1-\chi(n/N))L_n z^n$ and $A=S_B^*R$ in the analytic $L^2$ pairing. Thus $\|A\|_2\ll M$, and the adjoint is the explicit polynomial
$$
A(z)=\sum_{n=1}^N (1-\chi(n/N)) L_n z^n
\overline{\sum_{l=0}^{n-1}(1-l/n) B_l z^l}
\qquad (|z|=1).
$$
This follows by comparing coefficients of $S_B H$. The conjugated sums are Fejér means, bounded by $\|B\|_\infty$. Only $n>N/2$ occurs. The second bound in (7) now gives $\|A\|_\infty\ll M^2$. Since $A$ has zero constant term,
$$
|\langle S_B G,R\rangle|=2|\langle g,A\rangle|\ll a M^2+b M.
\tag{11}
$$
Adding (10) and (11) and using (5) yields $1\ll a+\sqrt a+b/M$. This proves (2) in the small $h$ range, since $M\ge c_0 h^{-1/2}$.

Finally suppose $h$ is bounded below by the fixed small positive constant just used. At the first nonzero coefficient $L_n$ the argument in [Section 3 of the boundary moment estimate](../lp.md) gives $|[z^n]S_B G|\ge0.16$. The single-coefficient adjoint formula above with $R=z^n$ gives $|[z^n]S_B G|\le2e^h\|g\|_1$. Thus $\|g\|_1\gg1$, which implies (2) also in this range by the triangle inequality.
