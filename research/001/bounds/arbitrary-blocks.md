# A gap for blocks with arbitrary starting positions

[Technical notebook](../notes.md)

Use logarithmic Mahler measure $m$ and probability Haar measure. This extends [the bounded second-degree specialization argument](specialization.md) to arbitrary second exponents and arbitrary block starts.

**Claim.** Fix $t\ge2$. There are constants $C_t>1$ and $c_t>0$ with the following property. Let $A_1,\ldots,A_t$ be nonzero integer polynomials of degrees at most $d\ge1$ with gcd one in $\mathbb Q[X]$. Let $0\le b_1<\cdots<b_t$ be arbitrary integers with $b_{j+1}-b_j\ge C_t d$ for all $j$. For
$$
P(X)=\sum_{j=1}^t X^{b_j}A_j(X)
$$
we have $m(P)=0$ or $m(P)\ge c_t$. In fact, for sufficiently small $m(P)$ the total number of terms is bounded in terms of $t$ alone. No degree or coefficient bound is needed within the blocks beyond the separation hypothesis.

The key specialization estimate is also uniform. For $0\le e_1<\cdots<e_t$ arbitrary and
$$
F(X,Y)=\sum_{j=1}^t A_j(X)Y^{e_j}
$$
we have
$$
\frac{|m(F(X,X^N))-m(F)|}{1+m(F)}\longrightarrow0
\quad\text{as }N/d\to\infty
\tag{1}
$$
uniformly in the integer coefficients and all the exponents. The gcd condition is unnecessary for (1).

## 1. Normalized logarithms with arbitrary positions

Write
$$
R=\left(\sum_j |A_j|^2\right)^{1/2},\qquad h_R=\int\log R\ge0
$$
on the circle. The inequality follows from $R\ge|A_1|$. We work along sequences of polynomials as above with $\min_j(b_{j+1}-b_j)/d\to\infty$, without any gcd condition. All limits ignore finitely many initial indices, so the blocks are disjoint and $P$ is nonzero. Put
$$
W=\log^-\frac{|P|}{R},\qquad \log^-u=\max(0,-\log u).
$$
All quotients on the circle may ignore finite sets of zeros.

We prove two facts by induction on $t$.

1. The variables $W$ are bounded in probability, meaning the supremum of $\Pr(W>M)$ tends to zero as $M\to\infty$.
2. The variables $W/(1+h_R)$ are uniformly integrable. Equivalently here, their integrals on sets of measure tending to zero tend uniformly to zero.

The case of one block is immediate since $W=0$. We first give a special case for several blocks. In the proof it suffices to obtain both facts on a further subsequence of every subsequence. Indeed, failure gives a sequence of thresholds tending to infinity with probabilities bounded below, or sets of shrinking measure with scaled integrals bounded below, and no further subsequence can satisfy the respective conclusion.

### Distinct limits of normalized frequencies

Remove the initial monomial to take $b_1=0$. Put $L=b_t$ and suppose that $b_j/L\to\lambda_j$ with all limits distinct. Then $d=o(L)$. Divide out the polynomial gcd of the blocks, chosen primitive over $\mathbb Z$. The resulting blocks still have integer coefficients, $W$ is unchanged and $h_R$ can only decrease since the gcd has nonnegative log measure. Thus it suffices to treat the coprime case. Use the actual maximum degree of the reduced blocks in the argument below.

Normalize by the outer polynomial $H$ with $|H|=R$ as in [Sections 1 and 2 of the specialization proof](specialization.md), putting $f_j=A_j/H$. There we proved that $S$, the sum of the Poisson kernels associated to $H$, has mass $d$, and its energy satisfies
$$
E=\sum_{n\ge1}\frac{|\widehat S(n)|^2}{n}\le2d h_R.
$$
If $d=0$ we take $S=0$, $E=0$.

Use $L$ cells of length $2\pi/L$ and the good-cell condition of [Section 3](specialization.md), namely $S\le\varepsilon L$ throughout the cell and both neighbors. In the scaled variable $0\le\xi\le2\pi$ on a cell starting at $\theta_0$ the function $P/H$ is
$$
\sum_{j=1}^t f_j(e^{i(\theta_0+\xi/L)})\,e^{ib_j\theta_0}\,e^{i(b_j/L)\xi}.
$$
As $\varepsilon\to0$, along subsequences on good cells this converges locally uniformly on the rectangle of Section 3 to $\sum_j c_j e^{i\lambda_j\xi}$ with $\sum|c_j|^2=1$. The argument of Section 3 applies directly to the vector $f$, absorbing the constant phases into the entries. Distinct real frequencies are linearly independent by the Vandermonde determinant on derivatives at zero. Thus every such limit is a nonzero analytic function.

For some fixed sufficiently small $\varepsilon>0$ and all sufficiently late indices the following two bounds hold on every good cell, with constants allowed to depend on the limiting frequencies.

* The cell mean of $W^2$ is bounded.
* There is a point in the cell at radius $e^{-1/L}$ where $|P/H|$ is bounded below by a positive constant.

Indeed, if such bounds failed, take $\varepsilon$ tending to zero and indices tending to infinity with the corresponding failing cells. The nonzero analytic limit gives a contradiction to either failure. For the first bound use the local factorization argument from Section 3 for squared logarithms. The kernel $\log^-|x-\Re\alpha|$ has uniformly bounded second moment on a fixed interval under translations. For the second bound the limiting function is nonzero somewhere on $\Im\xi=1$.

The bad cells have total measure $O_\varepsilon(d/L)$, and their runs $J$ have lengths $p_J$ in cells satisfying $\sum_J p_J^2\ll_\varepsilon d+E$ by [Section 4](specialization.md). The good neighboring point and Poisson argument there use only the preceding lower bound at radius $e^{-1/L}$ and $|P/H|\le\sqrt t$ on the circle. They give
$$
\int_{\text{bad cells}} W\ll \frac{d+E}{L}\ll\frac dL(1+h_R).
$$
This proves both facts. The good cells have a uniform second moment, and the bad cells have vanishing measure and vanishing scaled first moment.

### Clustering when some limits agree

For the general induction step pass to a subsequence on which all $b_j/L$ converge. There are at least two distinct limits since $b_1=0$ and $b_t=L$. Partition the indices into clusters $C$ of equal limits. Writing $b_C=\min_{j\in C} b_j$, set
$$
P_C=\sum_{j\in C}X^{b_j-b_C}A_j,\qquad
R_C=\left(\sum_{j\in C}|A_j|^2\right)^{1/2},\qquad
R'=\left(\sum_C |P_C|^2\right)^{1/2}.
$$
The degrees of the $P_C$ are $o(L)$, and the starts $b_C$ have distinct normalized limits. The special case gives both facts for $\log^-(|P|/R')$. Its scale $1+\int\log R'$ is at most $1+h_R+(\log t)/2$ since $R'\le\sqrt t R$. For each cluster the induction hypothesis gives both facts for $\log^-(|P_C|/R_C)$, where the scale is at most $1+h_R$. Finally $R'/R\ge\min_C |P_C|/R_C$ by the definitions, so
$$
W\le\log^-\frac{|P|}{R'}+\sum_C\log^-\frac{|P_C|}{R_C}.
$$
The number of terms is fixed. This proves both facts in full generality.

## 2. Clipping and freezing the first variable

For (1) divide out any polynomial gcd first. Adding its measure back can only increase the denominator of (1). Thus use the coprime normalization $f_j=A_j/H$ of Section 1. The two-variable logarithm after removing $\log|H|$ is
$$
\log\left|\sum_j f_j(e^{i\theta})e^{ie_j u}\right|.
$$
Its upper bound is $(\log t)/2$. For the lower tail at fixed $\theta$, the coefficient vector has Euclidean norm one. The largest coefficient is at least $1/\sqrt t$. [Dobrowolski's version of Lawton's theorem, Theorem 1.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D75136DCD0531A0DFC6CF88FA8DB9A18/S0008439500023067a.pdf/note_on_lawtons_theorem.pdf) therefore bounds the probability in $u$ that the expression is less than $-s$ by $C_t' e^{-s/(t-1)}$ for $s>0$. This also covers a monomial, where the logarithm is zero. In particular $0\le h_R-m(F)\ll_t1$.

Along the specialization $u=N\theta$ the negative part is precisely $W$ of Section 1 with $b_j=Ne_j$. Both facts there imply
$$
\sup\frac1{1+h_R}\int_{\{W>M\}} W\longrightarrow0\qquad(M\to\infty)
$$
along each sequence $N/d\to\infty$. Indeed those sets have uniformly vanishing measure by the first fact and the scaled integrals vanish by the second.

Now clip each normalized logarithm below at $-M$. The clipped function of its complex argument is Lipschitz with constant $e^M$. Each $f_j$ has variation $O(d)$ in $\theta$. To see this, its real and imaginary parts are quotients of trigonometric polynomials of order at most $d$ with positive denominator $|H|^2$, bounded in modulus by one. Differentiating gives numerator of order at most $2d$ with at most $4d$ zeros unless identically zero. Sum the variations on monotone intervals. In each of $N$ cells of length $2\pi/N$ replace the vector by its value at the first endpoint. This costs $O_t(e^M d/N)$ after averaging, both on the specialized curve and on the two-torus. The frozen means agree exactly since $N\theta$ covers the circle once per cell. First take $N/d\to\infty$ at fixed $M$, then $M\to\infty$. The two tail estimates give (1).

## 3. Returning to arbitrary starts

For fixed $t$, [the small two-variable measure argument](../salem/separated-blocks.md) provides $b_t'>0$ and $s_t<\infty$ such that $m(F)<b_t'$ forces at most $s_t$ total terms under the coprimality hypothesis. This result allows arbitrary second exponents. By (1), there is a constant $K_t>1$ such that for $N\ge K_t d$,
$$
m(F(X,X^N))<b_t'/2\quad\Longrightarrow\quad m(F)<b_t'.
$$

Let $g=\min_j(b_{j+1}-b_j)$. Choose an integer $Q>4K_t$. Simultaneous Dirichlet approximation, by putting $Q^t+1$ multiples of $(b_j/g)_j$ into $Q^t$ equal cubes modulo one, gives $1\le q\le Q^t$ and integers $e_j$ with
$$
|q b_j-g e_j|\le g/Q .
$$
The $e_j$ are nonnegative and strictly increasing since $q\ge1$ and $Q>2$. Put $r_j=q b_j-g e_j$ and $r=\min_j r_j$. Then
$$
X^{-r}P(X^q)=F(X,X^g),\qquad
F(X,Y)=\sum_j X^{r_j-r}A_j(X^q)Y^{e_j}.
$$
The shift and substitution preserve Mahler measure. The new block degrees are at most $Q^t d+2g/Q\le g/K_t$ once $g\ge 2 K_t Q^t d$.

For this last reduction first strip the initial powers of $X$ in all $A_j$ and add them to the starts. This decreases the smallest gap by at most $d$, which is absorbed by increasing $C_t$ by one. Then every original block is nonzero at zero, ensuring that the shifted blocks in $F$ have no common power of $X$. They have no other common roots since the original blocks have gcd one. Thus $m(P)< b_t'/2$ forces at most $s_t$ terms in $F$, and hence in $P$. The desired positive gap now follows from [Dobrowolski and Smyth, Theorem 2](https://arxiv.org/pdf/1606.04376).

The constants depend on the number of blocks. This leaves unrestricted supports outside the stated separation regime.
