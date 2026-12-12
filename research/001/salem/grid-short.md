# A gap from boundedly many wrong signs on the degree grid

[Technical notebook](../notes.md)

**Theorem.** For every integer $K\ge0$ there is a constant $c_K>0$ with the following property. Let $P\in\mathbb Z[X]$ be reciprocal of degree $N\ge1$, so $P(X)=X^N P(1/X)$. If at most $K$ of the real values $P(\zeta)$ at $\zeta^N=1$ are negative, then $M(P)=1$ or $M(P)\ge 1+c_K$. Grid zeros are allowed, and no coefficient bound is assumed.

**Proof.** Write $dm$ for probability Haar measure on the circle. By the [first-moment gap](../bounds/sparse-ratio.md), it suffices to bound $\int \log^+ |P|\,dm$ in terms of $K$ when $1<M(P)<2$. Indeed, with $h=\log M(P)>0$, the mean-zero function $g=\log|P|-h$ then satisfies $\int |g|\,dm=2\int g^+\,dm\le 2\int\log^+|P|\,dm$.

The leading and constant coefficients are equal and have absolute value one. All roots have modulus less than two. We may assume $N>2K$, since for $N\le 2K$ the bound $|P(z)|\le 3^N$ on the circle suffices.

First bound the coefficients within $K$ places of each end. For $\epsilon>0$, the real function
$$
 e^{-iN\theta/2}\bigl(P(e^{i\theta})+\epsilon(1+e^{iN\theta})\bigr)
$$
has opposite strict signs at successive grid angles $2\pi j/N,2\pi(j+1)/N$ where both values of $P$ are nonnegative. At least $N-2K$ intervals qualify, counting the wrap interval. Their interiors give distinct roots of the perturbed polynomial. Sending $\epsilon\downarrow0$ and using continuity of the multiset of roots assigns roots of $P$, counted with multiplicity, to these closed intervals. For $1\le r\le K$, compare the sum of the $r$th powers of the roots of $P$ with the grid power sum zero. Matching each assigned root to the left endpoint costs at most $2\pi r/N$. Each remaining pair costs at most $2^r+1$. This bounds the power sum by $2\pi r+2K(2^r+1)$. Newton's identities and reciprocity give the claimed coefficient bounds.

Let $S$ be the set of negative grid points, $k=|S|$, and take the Laurent polynomial
$$
 W(z)=\prod_{\xi\in S}(1-\bar\xi z)(1-\xi z^{-1}),\qquad Q=WP .
$$
On the circle $W$ is nonnegative, vanishes at every point of $S$, and is bounded above by $4^k$. Its coefficients have absolute sum at most $4^k$. The measure
$$
 \nu=\frac1N\sum_{\zeta^N=1}Q(\zeta)\delta_\zeta
$$
is positive and has bounded mass, since its mass is $Q_0+Q_N$, using $Q_j=[z^j]Q$ and $\operatorname{supp}Q\subset[-k,N+k]$. Both coefficients involve only the bounded end coefficients of $P$.

Define $F(z)=\int (1-z/\zeta)^{-1}\,d\nu(\zeta)$ in the disk. Its real part is nonnegative. The finite geometric sum gives
$$
 (1-z^N)F(z)=\sum_{j=0}^{N-1}\left(\sum_{a\equiv j\bmod N} Q_a\right)z^j .
$$
Consequently
$$
 Q(z)=(1-z^N)(F(z)-T(z)),\qquad
 T(z)=\sum_{j=0}^{k}Q_{N+j}z^j-\sum_{j=-k}^{-1}Q_jz^j.
$$
The end coefficient bounds give $\max_{|z|=1}|T(z)|\le B_K$ for some $B_K$ depending only on $K$. On the circle away from the finite grid,
$$
 |Q|\le2(1+B_K)|1+F|.
$$
Indeed $\Re F\ge0$ gives $|1+F|\ge\max(1,|F|)$. The function $\log|1+F|$ is nonnegative and harmonic inside the disk. Applying the mean value property on smaller circles and Fatou's lemma at the boundary yields
$$
 \int \log^+|Q|\,dm\le \log(2(1+B_K))+\log(1+\nu(\mathbb T)).
$$
Finally $\int\log W\,dm=0$ since all factors come from unit roots. Hence $\int\log^- W\,dm=\int\log^+W\,dm\le k\log4$. Combining these bounds gives the required estimate on $\int\log^+|P|\,dm$ and proves the theorem.

The restriction concerns signs on a specific grid. Having few roots off the circle does not enforce it. For instance, $P=(1+X+\cdots+X^d)^2$ has all roots on the circle, while at grid angles $\theta=\pi j/d$ with odd $j$ its value is $-\cot^2(\theta/2)$. The number of negative values therefore grows with $d$.
