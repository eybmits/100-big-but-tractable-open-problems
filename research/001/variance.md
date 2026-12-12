# A degree-free inequality for the variance

[Technical notebook](notes.md) · [Logarithm and Euler coefficients](moments.md) · [First absolute moment](compression.md)

For a nonzero integer polynomial $P$ of logarithmic Mahler measure $h>0$, set
$$
V=\int_{\mathbb T}(\log|P|-h)^2
$$
with probability Haar measure. This note allows arbitrary multiplication and division by cyclotomic polynomials, with the same letter $P$ for the resulting rational function. There are no restrictions on the number, locations or multiplicities of its zeros.

**Claim.** One has
$$
\pi\sqrt{e^{2h}-1}\left(\frac1{\sqrt6}+\sqrt{2V}\right)\ge\frac12 .
\tag{1}
$$
In particular $h\gg 1/(1+V)$. This removes all logarithmic losses in the earlier [moment bound](moments.md). It says that a hypothetical sequence approaching measure one from above must have variance growing at least as fast as $1/h$, even after individually chosen cyclotomic corrections. It gives no general upper bound on that variance.

## 1. Integer data on a finite cyclic group

We may assume $h<1/4$, since otherwise the first term alone suffices. Normalize the polynomial at zero after removing monomials as in [Section 1 of the moment argument](moments.md). We have $P(0)=1$ and integer Taylor coefficients. Write
$$
L_n=[z^n]\log P=\frac1n\sum_{a\mid n}a c_a,\qquad c_a\in\mathbb Z .
$$
Here and below logarithms at the origin are formal series with zero constant term. On the finite group $\mathbb Z/n\mathbb Z$ put
$$
Q_n(t)=\sum_{\substack{a\mid n\\n/a\mid t}}c_a.
$$
Its mean is $L_n$. Its Fourier coefficient at $j$ is $(g/n)L_g$ for $g=\gcd(n,j)$, since the indicator for a given $a$ contributes $a/n$ exactly when $a$ divides $j$ and zero otherwise. The integer inequality $|Q_n|\le Q_n^2$ and Parseval give the pointwise estimate
$$
|L_n|\le\sum_{d\mid n}\frac{\varphi(d)}{d^2}|L_{n/d}|^2 ,
\tag{2}
$$
where $\varphi$ is Euler's totient. In particular for any complex numbers $u_1,\dots,u_N$,
$$
\sum_{n\le N}|L_n u_n|
\le\sum_{i\le N}|L_i|^2\sum_{d\le N/i}\frac{|u_{id}|}d .
\tag{3}
$$

## 2. A uniform estimate along multiples

As in [the moment argument](moments.md), write $L=G+E$ where $G_n$ is twice the positive Fourier coefficient of $\log|P|-h$ and $E_n=[z^n]\log B$ for the Blaschke product of interior zeros normalized by $B(0)=1$. Thus
$$
\|G\|_2=\sqrt{2V},\qquad
\|B-1\|_2=\sqrt{e^{2h}-1}=b,\qquad
E_n=B_n-\sum_{j=1}^{n-1}\frac jn E_j B_{n-j}.
$$
The second norm is the coefficient norm and $B_n=[z^n]B$. Let $A^2=\sum_{j<N}|E_j|^2$. Uniformly for every positive integer $i$ we claim
$$
\sum_{d\le N/i}\frac{|E_{id}|}d\le \pi b(1/\sqrt6 + A).
\tag{4}
$$
The direct $B_{id}$ terms give at most $\pi b/\sqrt6$ by Cauchy–Schwarz. In the convolution drop $j/n\le1$. Write the two positive summation indices as $ki+a$ and $li+a'$ with $k,l\ge0$, $1\le a,a'\le i$. For each $a$ there is exactly one $a'$ making $a+a'$ divisible by $i$. Then $d=k+l+(a+a')/i\ge k+l+1$. The sum for that residue pair is bounded by
$$
\pi\left(\sum_{ki+a<N}|E_{ki+a}|^2\right)^{1/2}
\left(\sum_{li+a'<N}|B_{li+a'}|^2\right)^{1/2}
$$
by Hilbert's inequality. Summing over the pairs by Cauchy–Schwarz proves (4). The use of $j<N$ here is essential.

For completeness the matrix $(1/(k+l+1))_{k,l\ge0}$ has operator norm at most $\pi$. With weights $w_l=(l+1/2)^{-1/2}$ its weighted row sums are at most
$$
\int_0^\infty\frac{x^{-1/2}}{k+1/2+x}\,dx=\pi w_k .
$$
The midpoint sums are lower by convexity, and symmetry gives the same column bound. Apply Cauchy–Schwarz to the bilinear form with reciprocal weights $w_l/w_k$ and $w_k/w_l$ inside the two squared sums.

## 3. Crossing the variance

Take the first $N$ for which $\sum_{n\le N}|E_n|^2>\|G\|_2^2$. It exists because $B$ has an interior zero, whereas a square-summable logarithm would define an analytic logarithm throughout the disk. In particular $A\le\sqrt{2V}$. On this prefix $L$ is nonzero and
$$
2\Re\langle L,E\rangle=\|L\|_2^2+\|E\|_2^2-\|G\|_2^2>\|L\|_2^2 ,
$$
where the norms in this display are restricted to the prefix. Apply (3) and (4) and cancel the positive factor $\|L\|_2^2$ to obtain (1).

## 4. A consequence for sparse presentations

If $P$ after correction is a quotient of two polynomials with $s,t$ nonzero terms respectively, then
$$
h\ge\frac12\log\left(1+\frac{1}{4\pi^2(1/\sqrt6+\sqrt{12}(s+t-2))^2}\right).
\tag{5}
$$
In particular $h\gg s^{-2}$ for an integer polynomial of $s$ terms. For any trigonometric polynomial $R$ with $s\ge2$ nonzero terms, [Nazarov's Turán lemma as stated in Jaming, (3.2)](https://arxiv.org/pdf/math/0612367#page=5) gives
$$
\Pr\{\log\|R\|_\infty-\log|R|>u\}\le14\exp(-u/(s-1)),\quad u>0.
$$
Let $X=(\log\|R\|_\infty-\log|R|)/(s-1)$. Since $X\ge0$, we have
$$
\operatorname{Var}(X)\le \mathbb E(X-2)^2
\le4+\int_4^\infty 2(u-2)\Pr(X>u)\,du
\le4+84e^{-4}<6 .
$$
A monomial has zero variance. The triangle inequality for the standard deviations of the two log moduli gives (5) from (1). For comparison, a positive gap depending on the number of terms is classical. See [Dobrowolski's early work](https://www.numdam.org/item/10.24033/msmf.277.pdf) and the [later term-count bound](https://www.impan.pl/shop/publication/transaction/download/product/83526). No claim of priority is made here.

## 5. A local form and bounded coefficients

Write $K=\|g\|_1$ for the first absolute moment of $g=\log|P|-h$ after the same corrections. Suppose the resulting presentation uses $s,t$ terms as in Section 4. We also obtain
$$
V\ll (s+t-2)K,\qquad
h\gg \frac1{1+(s+t-2)K}.
\tag{6}
$$
This improves the order of the estimate when the first norm is small compared with the support sizes.

For any interval $I$ in the circle and trigonometric polynomial $R$ of $s\ge2$ terms, the [local Turán–Nazarov inequality, Theorem 2.1 here](https://arxiv.org/pdf/1206.1657#page=3) gives
$$
|I|^{-1}\left|\{x\in I:\log\sup_I |R|-\log|R(x)|>u\}\right|
\le C e^{-u/(s-1)}\qquad (u>0).
$$
All exponents are imaginary. Integrate in $u$ to bound the mean difference by $C(s-1)$, with difference zero for monomials. Subtract the interval mean instead of the log supremum at cost at most a factor two. Summing the estimates for the two polynomials shows that on every interval the average of $|g-g_I|$ is at most $D=C'(s+t-2)$, where $g_I$ denotes the average of $g$ on $I$.

Here are details turning this oscillation into (6). For $D=0$ the function is constant. Otherwise the whole circle has average $K\le D$ of $|g|$. Split the circle into dyadic intervals and keep the first intervals $I$ along each branch on which the average of $|g|$ exceeds $2D$. Their total length is at most $K/(2D)$, and each average is at most $4D$ by comparison with the parent. Off their union one has $|g|\le2D$ almost everywhere, giving a contribution at most $2DK$ to the second moment. Within each $I$ repeat with $|g-g_I|$ and threshold $2D$. Each generation covers at most half the preceding length and changes the interval mean by at most $4D$. By differentiation of dyadic averages, on the part leaving the process after $j$ such further selections one has $|g|\le(6+4j)D$ almost everywhere. The sum of the contributions inside the initially selected intervals is at most
$$
\frac{K}{2D}\sum_{j\ge0}2^{-j}(6+4j)^2D^2\ll KD.
$$
This proves the first assertion. The second follows from (1), treating $h\ge1/4$ separately.

For an unmodified integer polynomial with $s$ terms and coefficient height $H$, one has $K\le2\log(sH)$ by integrating the positive part of the centered logarithm. In particular for height one the result is
$$
h\gg\frac1{s\log(2s)}.
$$
The argument concerns the measure of the whole polynomial or of its cyclotomic corrections. It does not imply the same bound for every factor of a sparse polynomial.
