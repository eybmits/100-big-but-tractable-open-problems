# Short integer coefficients and a stronger compression bound

[Technical notebook](../notes.md)

We combine the [box argument](../cover.md), the [Sylvester minor lemma](../bounds/sylvester.md), the [geometric argument for compression](../compression.md) and the [resultant bound on restriction](transfer.md). The improved comparison removes the separate term count in the degree estimate. A lattice argument keeps the coefficient length small enough for this improvement to apply.

Let $F=A/B\in\mathbb Z[[z]]$ be nonzero with $A,B$ analytic on the disk of coefficient $\ell^2$ norms at most one, and $|B(0)|\ge\delta>0$. By the box argument $F$ is rational. Write $h$ for the logarithmic Mahler measure of **either** its reduced numerator or its reduced denominator in the integer Laurent ring. We show
$$
0<h<1/4\quad\Longrightarrow\quad h\gg \delta^{24}.
\tag{1}
$$
In the notation of [the compression argument](../compression.md), this implies
$$
\log(1/h)\le12K+O(1)
$$
for the centered first norm $K$ on the circle, uniformly after cyclotomic products and quotients. It also gives $\int\log^+|Q/P|\ge\log(1/h)/24-O(1)$ in the final application there, for every integer polynomial $Q$ not divisible by the stated irreducible $P$.

## 1. Keeping the coefficients short

Retain $J,D$ and the box notation $C(R)$ from [the box construction](../cover.md). It gives $F=V/U$ with supports in a translate of $C(R)$ for $k\le J$ generators and a radius $R\le D^J$. Use the growth estimate there once more to choose $1\le l<D$ with
$$
|C((l+1)R)|\le2|C(lR)|.
$$
Translate $C((l+1)R)$ sufficiently far to the right, calling the translate $S$ and its size $M$. The coefficient matrix of the $2M$ formal series $z^jF,z^j$, $j\in S$, has nullity at least $|C(lR)|\ge M/2$. Indeed shift the known dependence $FU=V$ by the translation difference and then by each element of $C(lR)$. These shifts can all be made nonnegative, and the dependencies are independent because no nonzero polynomial times $U$ is zero.

Write $r$ for the rank, so $r\le3M/2$. Take the first $r$ rank-increasing rows as in [the quotient lemma](../bounds/sparse-ratio.md), giving an integer matrix $T$ of full row rank. Every $r$-rowed square minor has modulus at most $\delta^{-r}$. In fact multiplying all series by $B$ multiplies each minor by $B(0)^r$, and the transformed columns have norm at most one. Let $\Lambda=\ker(T)\cap\mathbb Z^{2M}$. Its covolume satisfies
$$
H(\Lambda)\le\sqrt{\det(TT^t)}\le2^M\delta^{-r}.
$$
For the first inequality project the ambient integer lattice onto the orthogonal complement of the kernel. Its projected covolume is $1/H(\Lambda)$ by completing a primitive basis. The determinant of $T$ between that complement and $\mathbb R^r$ has modulus $\sqrt{\det(TT^t)}$, and $T\mathbb Z^{2M}$ has covolume at least one. The second inequality follows from Cauchy–Binet.

By packing a ball of half the shortest length and taking an inscribed cube in dimension $2M-r$, there is a nonzero vector of $\Lambda$ of Euclidean length at most
$$
\sqrt{2M}\left(2^M\delta^{-r}\right)^{1/(2M-r)}
\le 4\sqrt{2M}\,\delta^{-3}.
$$
This vector gives another identity $F=V/U$ because the selected rows span all the rows. Both inputs are nonzero and the **sum** of their coefficient lengths is at most $8M\delta^{-3}$. They are supported in the same translate of the box of radius at most $D^{J+1}$. In particular $M\le(2D^{J+1}+1)^J$.

## 2. A reduction with no separate term count

Assume the setup of [Section 1 of the compression argument](../compression.md). The nonzero Laurent polynomials $U,V$ have integral coefficients, exponent vectors of Euclidean length at most $R\ge1$ in $k$ variables and coefficient lengths at most $L\ge1$. On a given connected one-dimensional subtorus both restrictions are nonzero and the reduced denominator of $V/U$ has logarithmic measure $0<h<1/4$. We prove existence of an integer polynomial of degree $d$ and logarithmic measure in $[h/2,2h]$, with
$$
\log(2+d)\ll k\big(\log(2kR)+\log(1+\log L)+\log(1/h)\big).
\tag{2}
$$

Take
$$
\eta=\frac h{100(k+1)},\qquad
B_0=\frac{2kR(1+\log L)}\eta,\qquad
\epsilon=B_0^{-C_0},\qquad
\rho=\epsilon/(4R)
$$
for a sufficiently large absolute $C_0$. We verify the two comparisons needed by the compression argument with these parameters.

**Enlarging the subtorus.** At the current tangent space $E$, use the projected shortest vector $p$ of length $t$ as in [Section 6 of the restriction estimate](transfer.md). Enlarge by one dimension only when $t\le\rho$. Its proof of the single-step bound gives
$$
|m(U|_{E'})-m(U|_E)|\ll kRt(1+\log L)\log(2kR/t)
\ll k\epsilon(1+\log L)\log(8kR^2/\epsilon)\le\eta.
$$
Here $m(U|_E)$ denotes restriction to the torus of $E$. No global lower bound on the shortest relation is needed for this step. After collecting equal terms on $E'$, there are at most $(2R+1)^k$ of them. They remain distinct on $E$ because the ratio of the first-coordinate width to the relation order is at most $2Rt<1$. Thus the separating vector used in that estimate exists. The last inequality follows by taking $C_0$ large, since $B_0\ge100$ and $k(1+\log L)/\eta\le B_0$.

For any factor of either input its upward change on restricting from $E'$ to $E$ is at most $\epsilon\log2\le\eta$ by the grid bound. The extra gcd on restriction has log measure at most $2\epsilon\log L\le\eta$ by the Sylvester lemma. Thus the log measure of the reduced denominator increases by at most $3\eta$ and decreases by at most $\eta$ at each enlargement, by the gcd identity in [Section 1 of the compression argument](../compression.md).

**Returning to a line.** Use the final space $E$, its dimension $r$, the greedy lattice vectors and the successive powers $B_i$ of [Section 3 there](../compression.md). Their bound is
$$
\log(2+B_{r+1})\ll k\log(2kR/\epsilon).
$$
Just before each restriction $X_{j+1}=X^{B_{j+1}}$ the ratio of the $X$-width to $N=B_{j+1}$ is at most $\epsilon/2$. Just after it the exponents in all remaining coordinates are bounded in modulus by $B_{r+1}$. Choose a separating integer direction there with each coordinate in $[0,(2R+1)^{2k}]$, as in Section 6 of the restriction estimate. Lift it to the graph by setting its coordinate at $X_{j+1}$ equal to $N$ times its coordinate at $X$. Since the scalar products are unchanged, the width $W$ in this lifted direction is at most $2k B_{r+1}(2R+1)^{2k}$. Hence $\log(2NW)\ll k\log(2kR/\epsilon)$ whenever there is nonzero width in $X$. The loss for $U$ at each restriction is thus at most
$$
C k\epsilon(1+\log L)\log(2kR/\epsilon)\le\eta
$$
by (1) of [the restriction estimate](transfer.md), with an absolute $C$ absorbed by the same choice of $C_0$. The upward change of each factor is again at most $\eta$.

Let $W_*$ be the gcd on the final torus before returning to a line. Specialize its reduced denominator $U/W_*$ along this line, without further cancellation. Its log measure increases by at most $k\eta$ by the factor bound. It decreases by at most $2k\eta$ by subtracting the upper bound for $W_*$ from the lower bound for $U$. These bounds include the initial finite covering of the final torus, which preserves all Haar means. Combining with the enlargements puts the specialized log measure in $[h/2,2h]$. The degree after shifting by a monomial is at most $B_{r+1}$, giving (2). The numerator case follows by interchanging $U,V$.

## 3. Combining the estimates

Put $Y=\log(1/\delta)$ and $x=\log(1/h)$. Apply Section 1 to $F$ and use the torus substitution from [Section 4 of the compression argument](../compression.md), cancelling the common translation. The line can be parameterized by dividing the generator vector by its gcd, since simultaneous power substitution preserves coprimeness after removal of monomials, including integer content. The constant case cannot have $0<h<1/4$. The parameters of Section 2 satisfy
$$
k\le J\ll e^{4Y},\quad R\le \sqrt k D^{J+1},\quad
L\le 8(2D^{J+1}+1)^J\delta^{-3}.
$$
In particular $\log(2kR)\ll(1+Y)e^{4Y}$ and $\log(1+\log L)\ll1+Y$. Thus (2) gives $1+\log(2+d)\ll e^{8Y}(1+Y+x)$.

The weak Dobrowolski bound used in [Section 4 there](../compression.md) first gives $x\le24Y+3\log(1+Y+x)+O(1)$ and hence $x\ll1+Y$. Now $1+\log(2+d)\le T=C e^{8Y}(1+Y)$ for an absolute $C\ge e^2$. The full [Voutier bound](https://arxiv.org/abs/1211.3110) applied to any positive-measure irreducible factor of the specialized polynomial gives $2h\gg (\log T/T)^3\gg e^{-24Y}$, treating bounded degrees separately as there. This proves (1). For the boundary application take $Y=1+K/2$ by the outer-function argument. For $Q/P$ take $Y=h+\int\log^+|Q/P|$ by first cancelling the poles in the disk as in the final section there.
