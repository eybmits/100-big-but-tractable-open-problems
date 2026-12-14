[Main notebook](notes.md) · [Session report](README.md) · [PDF](report.pdf)

# A test for repetitions of continued-fraction digits with torus data

*Working argument for #004. No independent proof review or claim of priority.*

This is a sufficient condition for the classical real conjecture. The proof does not give a universal recurrence bound.

Write $\alpha=[a_0;a_1,a_2,\dots]$ and let $q_i$ be the convergent denominators, with $q_0=1$, $q_{-1}=0$. Assume $\alpha$ irrational and $1\le a_i\le A$ for $i>0$. Put

$$
B(a)=\begin{pmatrix}a&1\\1&0\end{pmatrix},\qquad
Q_i=(q_i,q_{i-1})^t,\qquad
t_i=\beta Q_i\bmod\mathbb Z^2\in[-1/2,1/2)^2.
$$

Encode each step $i\to i+1$ by the pair
$(a_{i+1},B(a_{i+1})t_i-t_{i+1})$ in a finite alphabet. For $v\ge u$ let $B[v,u]$ carry $Q_u$ to $Q_v$ by the recurrence. Use $|\cdot|$ for the largest absolute entry.

## Criterion for variable digits

Suppose identical blocks of $k$ steps begin at $i$ and $i+L$, $L>0$. Put $K=|B[i+k,i]|$ and choose $c\in[i,i+k]$ where $|B[c,i]|$ first reaches $\sqrt K$. Define

$$
P=B[c+L,c],\qquad D=|P|,\qquad m=\gcd\{\text{entries of }P-I\}.
$$

For large $K$, some nonzero integer $n$ satisfies

$$
|n|\,\|n\alpha\|\,\|n\beta\|\ll_A\frac{D}{m^{3/2}\sqrt K}.
$$

In particular, $K m^3/D^2\to\infty$ along repetitions suffices. Here $m\ll_A\sqrt D$, so the hypothesis forces $K\to\infty$. A sequence of nonzero products tending to zero forces unbounded denominators when both numbers are irrational. Rational parameters are immediate.

**Proof.** Products of the $B(a)$ have nonnegative entries and largest entry in the upper left, including the identity as a tie. Hence
$|V||U|\le|VU|\le 2|V||U|$. One step increases the norm by at most $A+1$. Thus each half of a product cut at its first square-root crossing has norm comparable to the square root of the total norm, with constants depending on $A$.

Let $R=B[c,i]$, $S=B[i+k,c]$, $e=t_{c+L}-t_c$. Equality of the encoded blocks gives $R^{-1}e=t_{i+L}-t_i$ and $Se=t_{i+L+k}-t_{i+k}$. Both have norm at most one. The second row of $R^{-1}$ and first row of $S$ have determinant of absolute value $R_{11}S_{11}+R_{21}S_{12}\ge|R||S|$. Their entries are $O_A(\sqrt K)$, giving $|e|\ll_A K^{-1/2}$ by inversion.

Now cut $P=VU$ at the first square-root crossing, with $U=B[h,c]$. Then

$$
H=(P-I)U^{-1}/m=(V-U^{-1})/m
$$

is integral and $|H|\ll_A \sqrt D/m$. Its determinant is nonzero. An odd-length product $P$ has determinant $-1$ and positive trace, and an even-length positive-length product has determinant $1$ and trace at least three. Neither can have eigenvalue one. This also gives $m\ll_A\sqrt D$.

We have $mH t_h=z+e$ for some $z\in\mathbb Z^2$. Among the $(\lfloor\sqrt m\rfloor+1)^2>m$ vectors in the integer square $[0,\lfloor\sqrt m\rfloor]^2$, two have equal dot products with $z$ modulo $m$. Their difference $b\ne0$ has $|b|\le\sqrt m$. Set $w=H^t b$, $n=w^t Q_h$. Then $w\ne0$, $|w|\ll_A\sqrt{D/m}$ and

$$
\|n\beta\|\le |b^t e|/m\ll_A (mK)^{-1/2}.
$$

Since $q_h\ge |U| q_c\gg_A\sqrt{DK}$, and the two entries of $Q_h$ are coprime, $n\ne0$ for large $K$. Finally, $|n|\le2|w|q_h$ and $\|n\alpha\|\le 2|w|/q_h$ by the convergent estimates. Multiplication gives the claim.

## Periodic denominator updates

Suppose that from index $j$ the digits of $\alpha$ repeat with even period $d$, so $M=B[j+d,j]\in\mathrm{SL}_2(\mathbb Z)$ has eigenvalues $\lambda>1,\lambda^{-1}$. Sample $T_i=t_{j+id}$, encode $d_i=M T_i-T_{i+1}$. If equal blocks of $k$ symbols in this alphabet begin $L$ steps apart, the same argument gives

$$
|n|\,\|n\alpha\|\,\|n\beta\|\ll_M \lambda^{L/4-k/2}.
$$

Indeed, $K\asymp_M\lambda^k$, $D\asymp_M\lambda^L$. For $r=\lfloor L/2\rfloor$ there is an exact factorization $M^L-I=m_L M^r H_L$. For $L=2r$, take $H_L=M-M^{-1}$ and $m_L=(\lambda^r-\lambda^{-r})/(\lambda-\lambda^{-1})$. For $L=2r+1$, take $H_L=M-I$ and $m_L=1+\sum_{s=1}^r\mathrm{tr}(M^s)$. These identities follow by diagonalizing $M$. The even formula gives integers by the recurrence with characteristic polynomial $X^2-\mathrm{tr}(M)X+1$. In both cases $m_L\asymp_M\lambda^r$ divides every entry of $M^L-I$. This proves the estimate.

In particular $k-L/2\to+\infty$ suffices for Littlewood in this periodic case. This condition concerns the integer correction symbols for the orbit of $\beta$ under the denominator matrices. Periodicity of the digits of $\alpha$ by itself does not give repetitions of those symbols.

## Missing implication

There is no argument here giving the required block length relative to the gap for every sequence. Even subexponential block complexity gives only a pair with gap bounded by the number of blocks of that length, which could exceed every fixed multiple of the length. For variable digits there is a second loss when $m$ is small.
