# A restriction bound using the logarithm of coefficient length

[Technical notebook](../notes.md)

This note gives a second way to control the specialization error in [the compression argument](../compression.md). The bound depends on the logarithm of the sum of coefficient moduli. It does not contain a separate term counting monomials. We use $m$ for logarithmic Mahler measure on a torus, with probability Haar measure. All implied constants are absolute. No priority claim is intended.

## 1. The estimate for one relation

Let $A$ be a nonzero integer Laurent polynomial in $X,Z_1,\ldots,Z_l$, $l\ge1$, of coefficient length $L=\sum|c_v|$ and width $D$ in $X$. Let $S$ be the connected subtorus
$$
X^N=Z^\gamma,\qquad N>D,\qquad \gcd(N,\gamma_1,\ldots,\gamma_l)=1 .
$$
No two terms become equal characters on restriction, because the difference of the corresponding exponents would be a nonzero multiple of $(N,-\gamma)$. If $D=0$, the measure is unchanged. For $D\ge1$ choose an integral vector $a$ tangent to $S$ that separates the terms of $A$, which means that all scalar products $a\cdot v$ on the support are distinct. Such a vector exists by avoiding finitely many proper hyperplanes. Put $W=\max a\cdot v-\min a\cdot v\ge1$. We prove
$$
|m(A)-m(A|_S)|\ll \frac DN(1+\log L)\log(2NW).
\tag{1}
$$
In the upward direction $m(A|_S)-m(A)\le(D/N)\log2$ by Jensen on the grid of $N$ roots as in [the one-relation argument](../bounds/sylvester.md). The work is to bound the loss.

## 2. A multiplicity estimate

For almost every $Z$ on its torus, clear the fixed minimum power of $X$ and write $P(X)=A(X,Z)$ as a degree $D$ polynomial with nonzero constant coefficient. Write $e_\beta$ for the multiplicity at a distinct root $\beta$. We have
$$
\int\sum_{\beta} e_\beta^2\,dZ\ll D\log L.
\tag{2}
$$

For roots with $|\log|\beta||> e_\beta/(100D)$ use $e_\beta^2\le100D e_\beta|\log|\beta||$. The sum $\sum e_\beta|\log|\beta||$ equals $2m(P)-\log|P(0)|-\log|[X^D]P|$ by Jensen. The last two coefficients are nonzero integer Laurent polynomials in $Z$, so the average of this sum is at most $2\log L$.

For each of the other roots, mark an arc of angular half-length $e_\beta/(100D)$ about its argument. At a given $z$ on the circle let $M$ be the total multiplicity of the roots whose arcs contain $z$. If $M>0$, all those roots lie within $0.021 M/D$ of $z$, since $e^{x}-1\le1.01x$ for $0\le x\le1/100$. On the circle of radius $M/(2D)$ about $z$ the modulus of $P$ is at most $L(1+M/(2D))^D\le L e^{M/2}$. Divide $P$ by the product of those $M$ linear factors. Applying the maximum modulus principle to the quotient on this disk and multiplying back at $z$ yields
$$
|P(z)|\le L e^{M/2}\left(\frac{0.021}{0.5-0.021}\right)^M\le L e^{-M}.
$$
The inequality $\log L-\log|P(z)|\ge M$ holds also at $M=0$. Integrate it in the angle. Each marked root contributes $e_\beta^2/(100\pi D)$ to the average of $M$. The average of $\log L-m(P)$ over $Z$ is at most $\log L$. This proves (2), allowing all overlaps of the arcs.

## 3. Separating a polynomial from its reversal

Let $c=\min v_X$ and $b=\min a\cdot v$ on the support. Form the polynomial in $T,X$ with Laurent coefficients in $Z$
$$
A_T(X,Z)=\sum_v c_v T^{a\cdot v-b}X^{v_X-c}Z^{v_Z},\qquad
B_T(X,Z)=X^D A_T(X^{-1},Z^{-1}).
$$
Use the ordinary resultant
$$
R(T,Z)=\operatorname{Res}_X(A_T,B_T).
$$
We claim it is not identically zero, and its order $m_0$ in $T-1$ over $\mathbb C(Z)$ satisfies
$$
m_0\ll D\log L .
\tag{3}
$$

Here is a justification of the transversality needed for (3). Factor $A_1$ in the complex Laurent ring. For a nonmonomial irreducible factor $F$ depending on $X$ after removal of monomials, put $\partial_a F=\sum_v(a\cdot v)F_v X^{v_X}Z^{v_Z}$. Then $F$ does not divide $\partial_a F$. In fact, if all the terms of $F$ had equal $a$-weight, every nonzero part of $A_1$ of a fixed $a$-weight would be divisible by $F$. This is impossible since each such part is a monomial. Otherwise $\partial_a F$ is nonzero and supported in the support of $F$. A quotient by $F$ could only be a scalar, by additivity of widths in each variable and containment of the supports, which would again force all weights equal. This nondivisibility persists over $\mathbb C(Z)$ by Gauss's lemma after clearing monomials.

Each such irreducible factor is separable in $X$ over $\mathbb C(Z)$. For a root $\beta$ of it in an algebraic closure, under the shift $(X,Z)\mapsto(T^{a_X}X,T^{a_Z}Z)$ its derivative at $T=1$ is
$$
-\partial_a F(\beta,Z)/F_X(\beta,Z)\ne0.
$$
This follows by formal implicit differentiation of the simple root. Monomial scalars do not matter. In $B_T$ the shift on the factors of $B_1$ is the inverse shift, up to monomials. Thus if $\beta$ is a common root of $A_1$ and $B_1$, its two branches move with opposite nonzero derivatives. The factors sharing that root are associates over $\mathbb C(Z)$, and after primitive normalization in the Laurent ring they differ only by a unit. The order of their root difference at $T=1$ is exactly one.

All leading and constant coefficients at $T=1$ are nonzero over $\mathbb C(Z)$. The product formula for the resultant therefore gives
$$
m_0=\sum_\beta e_\beta(A_1)e_\beta(B_1)\le \sum_\beta e_\beta(A_1)^2 .
$$
The sum on the left runs over the union of the root sets, with absent multiplicities zero. The inequality uses Cauchy–Schwarz and the equality of the two sums of squares by reversal and $Z\mapsto Z^{-1}$. These generic multiplicities persist at almost every $Z$, by excluding zeros of the finitely many leading coefficients, discriminants of the distinct factors and their pairwise resultants. Equation (2) proves (3). In particular $R/(T-1)^{m_0}$ at $T=1$ is a **nonzero integer Laurent polynomial** in $Z$.

## 4. An average on a short real interval

We use the elementary fact that if $F$ is analytic on a neighborhood of $|w|\le4$, $F(0)\ne0$ and $\log|F|\le B$ there, then
$$
\int_1^2 (B-\log|F(x)|)\,dx\ll B-\log|F(0)|.
\tag{4}
$$
To prove it choose a radius $3<r<4$ with no zero on the circumference. Removing the finitely many disk Blaschke factors writes $B-\log|F|$ as a nonnegative harmonic function on the disk of radius $r$ plus one Green function
$$
G_r(w,\alpha)=\log\left|\frac{r^2-\bar\alpha w}{r(w-\alpha)}\right|
$$
for each interior zero, with multiplicity. For the harmonic part use Harnack's inequality. For $|\alpha|\ge5/2$ use it in the disk of radius $5/2$ for the Green function as well. If $|\alpha|<5/2$ then $G_r(0,\alpha)\ge\log(6/5)$, while its integral over $[1,2]$ is bounded absolutely by integration of $\log 6+\log^-|x-\Re\alpha|$, where $\log^-u=\max(0,-\log u)$. This proves (4).

Take $\tau=D/(16NW)$. When $|w|\le4$ and $T=1+\tau w$, both inputs to the resultant have coefficient lengths in $X$ at most $eL$ on the $Z$-torus, since $(1+4\tau)^W\le e$. Hadamard on its Sylvester determinant gives $|R|\le(eL)^{2D}$. Apply (4) at almost every $Z$ to
$$
F(w)=R(1+\tau w,Z)/(\tau w)^{m_0}.
$$
One may take $B=2D(1+\log L)+m_0\log(1/\tau)$ by the maximum modulus principle on $|w|=4$. The average of $\log|F(0)|$ over $Z$ is nonnegative by the last assertion of Section 3. Restoring the removed power gives
$$
\int_1^2\int \log|R(1+\tau x,Z)|\,dZ\,dx
\ge -C\big(D(1+\log L)+m_0\log(1/\tau)\big).
\tag{5}
$$
Here and below $C$ denotes an absolute constant. The upper bounds and (4) justify integration even if some individual values vanish.

## 5. From a resultant to the grid average

Fix $T=1+\tau x$, $1\le x\le2$, and a point $Z$ where the leading and constant coefficients and the resultant are nonzero. This holds for almost every pair $(x,Z)$. Write $P=A_T(\cdot,Z)$ with roots $\beta_1,\ldots,\beta_D$ counted with multiplicity, and put $a_i=\max(1,|\beta_i|)$, $w_i=\beta_i/a_i^2$. No root lies on the unit circle. Since $T$ is real and all original coefficients are integers, $B_T$ is exactly the conjugate reversal on this fiber. Hence
$$
\log|R|=2D m(P)+\sum_{i,j}\log\frac{|1-\beta_i\bar\beta_j|}{a_i a_j}.
$$
The last quotient is at most $|1-w_i\bar w_j|$, by squaring, with equality on the diagonal. Its diagonal value is $1-|w_i|^2$. For the off-diagonal terms put $q=e^{-1/D}$. We have
$$
\begin{aligned}
\sum_{i\ne j}\log|1-w_i\bar w_j|
&\le \sum_{i\ne j}\log|1-q w_i\bar w_j|+D/2\\
&\le D\log(1/(1-q))+D/2\le D\log(2D)+D/2 .
\end{aligned}
$$
The first step uses $|1-qu|\ge\sqrt q|1-u|$ for $|u|\le1$. The sum including the diagonal at $q$ is nonpositive by expanding the logarithm as $-\sum_{n\ge1} q^n|\sum_i w_i^n|^2/n$ after summation.

On the grid $X^N=Z^\gamma$, each root satisfies $|Z^\gamma-\beta_i^N|\ge a_i^N(1-|w_i|^N)$. As $N\ge2$, the downward error obeys
$$
\begin{aligned}
N\left(m(P)-\frac1N\sum_{X^N=Z^\gamma}\log|P(X)|\right)
&\le -\sum_i\log(1-|w_i|^2)\\
&\le 2D m(P)+D\log(2D)+D/2-\log|R|.
\end{aligned}
$$
Here $m(P)\le1+\log L$. Integrating and using (3), (5) bounds the average of $m(A_T)-m(A_T|_S)$ by the right side of (1). All fiberwise logarithms are integrable. For instance the positive parts are uniformly bounded, and the negative parts in the full and restricted means are integrable uniformly in $x$ by Jensen along the direction $a$ as follows.

On both tori the shift $T^{a\cdot v-b}$ is radial translation along the integral direction $a$, after shifting the powers to the interval $[0,W]$. Along any translate of the corresponding circle Jensen gives an increase of the mean between zero and $W\log T$ when replacing radius one by $T\ge1$. Averaging over the translates proves the same bounds on both tori. Since $W\log T\le 2W\tau=D/(8N)$, the unshifted downward error has the same bound up to an absolute constant. This proves (1).

## 6. A consequence for higher codimension

Let $A$ be an integer Laurent polynomial in $k$ variables, coefficient length $L$, with exponent vectors of Euclidean length at most $R\ge1$. Let $S$ be a positive-dimensional proper connected subtorus. Write $Q$ for the Euclidean length of its shortest nonzero integral relation. If $Q\ge4kR$, then
$$
|m(A)-m(A|_S)|\ll k^3 R(1+\log L)\frac{\log(2RQ)}{Q}.
\tag{6}
$$

Here are details. Use the torus enlargement of [the compression argument](../compression.md). At a rational tangent space $E$ containing the original one, let $H$ be the covolume of $E\cap\mathbb Z^k$ and $p$ a shortest nonzero vector in the projection of $\mathbb Z^k$ to $E^\perp$. Write $t=|p|$, and let $j$ be the codimension. The projected lattice has covolume $1/H$ and dual $E^\perp\cap\mathbb Z^k$, whose shortest length is at least $Q$. For any lattice of rank $j$ the shortest length is at most $\sqrt j$ times the covolume to the power $1/j$ by packing a ball of half that length and using an inscribed cube. Apply this to both lattices to get
$$
t\le k/Q,\qquad H\le (\sqrt k/t)^k.
$$

Put $E'=E+\mathbb Rp$. The projection along $E$ of its integer lattice is $\mathbb Zp$ by minimality. Thus $u=p/t^2$ cuts out $E$ by a primitive character of $E'$. The vector $H^2p$ is integral, because orthogonal projection away from a lattice basis matrix $C$ uses $I-C(C^t C)^{-1}C^t$ and $\det(C^t C)=H^2$. Take the primitive integer vector $b'$ parallel to $p$, pointing in the same direction. Extend it to a lattice basis of $E'$, making it the first coordinate direction. Then the graph has
$$
N=u\cdot b'=|b'|/t\le H^2,\qquad D\le2R|b'|,\qquad D/N\le2Rt\le1/2.
$$
Here $D$ is the width in that coordinate. A width of zero requires no estimate.

To find the separating direction inside $E$, choose independent lattice vectors spanning it of length at most $\sqrt k H$. Indeed, on the rows forming a maximal absolute minor of $C$, prescribe the coordinate vectors times that determinant. Cramer's rule gives integer vectors with entries bounded by the maximal minor in modulus, hence by $H$ using the Gram determinant identity. If $s$ is the number of terms of $A$, take an integer linear combination with coefficients in $[0,s^2]$ separating their restrictions. The restrictions are distinct as $Q>2R$, and each of the fewer than $s^2$ forbidden hyperplanes contains at most a fraction $1/(s^2+1)$ of this grid. Hence $W\le2R k^{3/2}s^2H$. Since $s\le(2R+1)^k$,
$$
\log(2NW)\ll k\log(2kR/t).
$$
In applying (1), the bound on $W$ uses the scalar products of the original exponents with this vector in $E$. They are the same in the coordinates on $E'$.

One step now costs at most $C k R t(1+\log L)\log(2kR/t)$. The function $t\log(2kR/t)$ is increasing for $0<t\le k/Q$ under the stated hypothesis. Enlarge to the full torus in at most $k$ such steps and sum to obtain (6).

## 7. A simpler estimate for complex coefficients

For a complex Laurent polynomial $A$ with $s\ge1$ terms, the other hypotheses in Section 6 give
$$
|m(A)-m(A|_S)|\ll k^2 R s\frac{\log(2sQ)}{Q}.
\tag{7}
$$
This remains true on an arbitrary fixed translate of $S$ by absorbing the phases into the coefficients. For comparison, [Brunault, Guilloux, Mehrabdollahei and Pengo, Theorem 4.1](https://arxiv.org/pdf/2203.12259), [published version](https://doi.org/10.5802/aif.3611), give a general complex estimate involving the power $1/(s-1)$ of the inverse shortest relation, using the supremum norm there. They also give much faster estimates under extra hypotheses. The result here only uses the geometry of Section 6 and a clipping argument.

Normalize the greatest coefficient modulus to one. No terms are identified under the restrictions, since $Q>2R$. On each graph of Section 6 the ratio $D/N$ is at most $2kR/Q$. For $T=s\log(14sQ)$ clip each logarithm below at $-T$. On any of the positive-dimensional tori, the probability of $|A|<e^{-u}$ is at most $14 e^{-u/(s-1)}$ for $u>0$ and $s\ge2$ by [Nazarov's Turán inequality as stated in Jaming, (3.2)](https://arxiv.org/pdf/math/0612367#page=5). Indeed take integral coordinates and restrict to translates of a circle separating all characters. On each circle the supremum is at least one by the coefficient normalization. Apply the one-dimensional bound and average over translates. A monomial gives probability zero. The cost of this clipping on any such torus is at most $14s e^{-T/s}=1/Q$.

At fixed $Z$, the function $|A(X,Z)|^2$ of the argument of $X$ is a trigonometric polynomial of order at most $D$. Unless constant its derivative has at most $2D$ zeros per period. The clipped logarithm has variation at most $2D(T+\log s)$, with the same bound valid in the constant case. Its average on the $N$-point grid differs from the true circle average by at most $D(T+\log s)/N$. To see this, integrate on centered arcs of length $2\pi/N$ and bound each half-arc error by its length times its variation. Integrate in $Z$, remove the clipping and sum over at most $k$ steps. This proves (7).
