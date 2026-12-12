# Circle norms of a finite logarithmic series

[Technical notebook](../notes.md)

Let $c_1,\ldots,c_N$ be integers and put
$$
L_j=\sum_{a\mid j}\frac aj c_a,\qquad
L(z)=\sum_{j=1}^N L_j z^j .
$$
Write $\|L\|_q$ for the $L^q$ norm on the circle with normalized Haar measure. For each integer $m\ge1$ we have
$$
\|L\|_{2m}^m\le 2^{m-1}m!\,\|L\|_2^{2m-1}.
\tag{1}
$$
Consequently, for every real $2\le q<\infty$,
$$
\|L\|_q\le (q+2)\|L\|_2^{2-2/q}.
\tag{2}
$$

## 1. The coefficient inequality

On the cyclic group of order $j$ the integer-valued function
$$
Q_j(t)=\sum_{\substack{a\mid j\\j/a\mid t}}c_a
$$
has mean $L_j$ and normalized Fourier coefficient at $u$ equal to $\sum_{a\mid\gcd(u,j)}(a/j)c_a$. This follows by summing a character on the subgroup of order $a$. Writing $i=\gcd(u,j)$, the coefficient is $(i/j)L_i$. By $|Q_j|\le |Q_j|^2$ and Parseval,
$$
|L_j|\le \sum_{i\mid j}\varphi(j/i)\frac{i^2}{j^2}|L_i|^2
\le\sum_{i\mid j}\frac ij |L_i|^2 .
\tag{3}
$$

## 2. A discrete averaging estimate

For any finitely supported nonnegative sequence $(a_t)_{t\ge0}$ and integer $i\ge1$,
$$
\sum_{n\ge1}\left(\frac in\sum_{d=1}^{\lfloor n/i\rfloor}a_{n-id}\right)^2
\le4\sum_{t\ge0}a_t^2 .
\tag{4}
$$
Indeed, for each residue $0\le r<i$ set $b_k=a_{r+i(k-1)}$ for $k\ge1$. At $n=r+li$ the expression inside parentheses is zero for $l=0$, and otherwise bounded by $(b_1+\cdots+b_l)/l$. Apply Hardy's inequality separately to each residue.

Here is an elementary verification of the constant in Hardy's inequality. Define $w_1=1$ and $w_{k+1}=(1-1/(2k))w_k$ for $k\ge1$. Then $\sum_{j=1}^k w_j=2k w_{k+1}$ by telescoping. By Cauchy–Schwarz and another telescoping sum,
$$
\begin{aligned}
\sum_{k\ge1}\left(\frac1k\sum_{j\le k} b_j\right)^2
&\le\sum_{j\ge1}\frac{b_j^2}{w_j}\sum_{k\ge j}\frac{2w_{k+1}}k\\
&\le \sum_{j\ge1}\frac{b_j^2}{w_j}\sum_{k\ge j}4(w_k-w_{k+1})
\le 4\sum_{j\ge1} b_j^2.
\end{aligned}
$$

## 3. Convolution on the circle

Assume $m\ge2$ and write $a_t=|[z^t]L^{m-1}|$. Differentiate $L^m$ and use (3). For $n\ge1$,
$$
\begin{aligned}
|[z^n]L^m|
&\le m\sum_{j\le\min(n,N)}\frac jn |L_j|a_{n-j}\\
&\le m\sum_{i=1}^N |L_i|^2\frac in\sum_{d=1}^{\lfloor n/i\rfloor}a_{n-id}.
\end{aligned}
$$
The factor $j/n$ from differentiation cancels the $1/j$ in (3). The triangle inequality in sequence $\ell^2$, (4) and Parseval give
$$
\|L^m\|_2\le 2m\|L\|_2^2\|L^{m-1}\|_2.
$$
Induction from $m=1$ proves (1). For $q$ between $2m$ and $2m+2$ interpolate by Hölder, with weights interpolating the reciprocals of the exponents. The power $2-2/q$ is affine in $1/q$, and both endpoint constants are at most $2m+2\le q+2$. This gives (2).

## 4. A bound for the adjoint

We strengthen the real-part estimate in [the boundary moment argument](../lp.md). Use its notation $B=B_+B_-$ and $S_B H(z)=\int_0^z B(w)H'(w)\,dw$. We need only that $B$ is analytic on a neighborhood of the closed disk and $\|B\|_\infty\le e^{1/4}$. Set $M=\|L\|_2$ for the finite polynomial of Section 1. Let $A=S_B^*L$ be the analytic polynomial characterized by
$$
\langle H,A\rangle=\langle S_B H,L\rangle
$$
for every analytic polynomial $H$, with circle pairing linear in the first entry. This polynomial exists because only the terms through degree $N$ of $H$ can contribute. Its constant coefficient is zero. We prove, uniformly for $2\le q<\infty$,
$$
\|A\|_q\ll q M^{2-2/q}.
\tag{5}
$$
All constants below are absolute. We take $M>0$.

The Laplacian argument of [Section 2 there](../lp.md) works at both $p=1$ and $p=2$, giving
$$
\|S_B H\|_p\ll \|H\|_p.
$$
Indeed one first subtracts $H(0)$ at a cost of at most a factor two. The case $p=2$ gives $\|A\|_2\ll M$. For $T=S_B H$ and every $i\ge1$ we also have
$$
\sum_{d\ge1}\frac{|[z^{id}]T|}{d}\le\pi\|T\|_1 .
$$
To see this assume $T\ne0$ and write $T=zUV$ with $\|U\|_2\|V\|_2=\|T\|_1$. Such a factorization follows by removing the finite Blaschke product of interior zeros from $T/z$, taking an analytic square root of the zero-free remainder on the open disk, and putting the Blaschke product into one of the two factors. The squared modulus of that square root is bounded and tends to $|T|$ on the circle. For a convolution index $id=1+x+y$ write $x=ki+a,\ y=li+b$ with $0\le a,b<i$. Then $a+b=i-1$ and $d=k+l+1$. The [Hilbert matrix bound](../variance.md) on each pair of residue classes and Cauchy–Schwarz over the pairs prove the assertion.

From (3) and the $p=1$ operator bound,
$$
|\langle H,A\rangle|
\le \sum_{i\le N}|L_i|^2\sum_{d\ge1}\frac{|[z^{id}]T|}{d}
\ll M^2\|H\|_1 .
$$
By Hahn–Banach and $L^1$ duality there is a function $f$ on the circle with $\|f\|_\infty\ll M^2$ whose projection onto the nonnegative Fourier frequencies equals $A$.

Here are details converting these two bounds to (5). For every arc $I$, writing $A_I$ for its average, we have
$$
\frac1{|I|}\int_I |A-A_I|\ll\|f\|_\infty .
\tag{6}
$$
Use normalized arc lengths. Split $f$ over the doubled concentric arc $2I$ and its complement, taking the full circle if $2|I|\ge1$. The projection of the first part has $L^2$ norm at most $\sqrt{2|I|}\|f\|_\infty$. On $I$ the projection of the second part is given by the kernel $(1-z\bar w)^{-1}$ integrated against $f(w)$ off $2I$, by radial limits of the geometric series. Subtract the value for $z$ equal to the center of $I$. If $w$ has circular distance $t\ge |I|$ from the center, the kernel changes by at most $C|I|/t^2$, by the chord inequality and the identity for a difference of reciprocals. Integration gives oscillation $O(\|f\|_\infty)$. This proves (6) by first subtracting that constant, then the average.

Choose $K=C M^2$ large enough to dominate (6) and the average of $|A|$ on the full circle, using $A_{\mathbb T}=0$. In the dyadic subdivision of the circle select maximal intervals where the average of $|A|$ exceeds $2K$. Their total length is at most $\|A\|_2^2/(4K^2)$ and on each the average is at most $4K$ by its parent. Outside them $|A|\le2K$ almost everywhere. In each selected interval $I$ repeat with $|A-A_I|$ in place of $|A|$. The total length of selected children is at most $|I|/2$ by (6), and each child $J$ satisfies $|A_J-A_I|\le 4K$. Iteration yields
$$
\Pr\{|A|>(4j+2)K\}\le 2^{-j}\|A\|_2^2/(4K^2),\qquad j=0,1,\ldots .
$$
Integrating this tail above $2K$ and using $|A|^q\le (2K)^{q-2}|A|^2$ below that threshold gives
$$
\|A\|_q^q\le(Cq)^q K^{q-2}\|A\|_2^2 .
$$
For instance the tail is bounded by an absolute multiple of $(\|A\|_2/K)^2e^{-ct/K}$ at height $t\ge2K$, and $\int_0^\infty q t^{q-1}e^{-ct/K}\,dt\le(CqK)^q$. Together with the $L^2$ estimate this proves (5).

## 5. Real boundary moments

For the coprime integer polynomials $P,Q$ and centered real boundary logarithm $g$ of [the boundary moment argument](../lp.md), let $0<h=\log M(P)+\log M(Q)<1/4$ and $1<p\le2$, $q=p/(p-1)$. Then
$$
\boxed{\displaystyle \|g\|_p\gg \frac1q h^{-1/q}.}
\tag{7}
$$
To verify this use $L=L^{[N]}$ in the notation of that argument. In its pairing (4) the first term can be estimated directly using the real boundary function. In fact $G_n=2\widehat g(n)$ for $n>0$, so that
$$
|\langle S_B G,L^{[N]}\rangle|
=|\langle G,A\rangle|
=2|\langle g,A\rangle|
\ll q\|g\|_p M^{2-2/q}.
$$
Only the first $N$ coefficients enter. At the same first crossing $M\ge c_0 h^{-1/2}$ the remaining error in that pairing is at most $M^2/2$. This proves (7) for sufficiently small $h$. In the remaining range the lower bound $\|S_B G\|_{H^p}\ge0.16$ from Section 3 there, together with $\|S_B G\|_{H^p}\ll q\|g\|_p$, gives (7) as well.
