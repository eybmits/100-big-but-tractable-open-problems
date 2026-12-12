# A two-point obstruction for square roots

[Technical notebook](../notes.md)

This note gives the arithmetic obstruction needed to test rational changes of variable in a hedgehog argument. It does not derive the general Lehmer gap.

Let $Q(z)$ be a nonzero complex Laurent polynomial which is not the square of a rational function. Suppose $f^2=Q$ has Laurent expansions with integer coefficients, with at most finitely many polar terms, at both $0$ and $\infty$. The signs of the expansions may be prescribed separately. Write $Y$ for the compact connected Riemann surface of the normalized double cover, $\pi:Y\to\mathbb P^1$ for its projection and $\iota$ for the nontrivial involution. Label the points $0^+,\infty^+$ according to the chosen germs and label their partners by minus signs. Neither base point is a branch point.

For $P=0,\infty$, let $U_P$ be the real harmonic function on $Y$ away from $P^\pm$, antisymmetric under $\iota$, with
$$
U_P=-\log|t_P|-b_P+o(1)\quad\text{at }P^+,
\qquad t_0=z,\quad t_\infty=1/z .
$$
Existence is the standard dipole construction. Cut off the two opposite logarithmic singularities on disjoint coordinate disks, solve the smooth Poisson equation for the remaining mean-zero source on the compact surface, and antisymmetrize. Uniqueness follows from the maximum principle. The regular parts are harmonic across the marked points. Green's second identity outside small coordinate disks gives the symmetry
$$
v=U_0(\infty^+)=U_\infty(0^+).
$$

**Claim.** For $0<s<1$,
$$
(1-s)^2 b_\infty+s^2 b_0-2s(1-s)v\ge0.
\tag{1}
$$
Flipping the sign at zero changes $v$ to $-v$. Thus $b_\infty,b_0\ge0$ and $b_\infty b_0\ge v^2$.

## 1. The weighted capacity

Write $H=(1-s)U_\infty+sU_0$, and put $E=\pi(\{H=0\})$. This is a compact subset of $\mathbb C^\times$. The absolute value $g(z)=|H(p)|$ with $\pi(p)=z$ is well defined by antisymmetry. It is continuous and nonnegative away from the poles, and harmonic on the complement of $E\cup\{0,\infty\}$. All branch points lie over $E$, since the involution fixes them. The sheet on which $H>0$ supplies a single-valued holomorphic branch of $f$ on $\mathbb C^\times\setminus E$. Its germs are exactly the prescribed ones. The complement need not be connected.

Write $B_\infty=(1-s)b_\infty-sv$ and $B_0=sb_0-(1-s)v$. We have
$$
g(z)=(1-s)\log|z|-B_\infty+o(1)\ \text{at infinity},
\qquad g(z)=-s\log|z|-B_0+o(1)\ \text{at zero}.
$$
The function $g+s\log|z|$ is subharmonic on the plane, with value $-B_0$ at zero. Indeed $|H|$ is subharmonic in local coordinates away from the poles, hence also on the base away from the branch points, where boundedness and continuity give removable singularities for subharmonicity. Its growth at infinity yields a probability measure $\nu$ on $E$ by taking the distributional Laplacian divided by $2\pi$. By the fundamental solution of the Laplacian and Liouville's theorem for harmonic functions,
$$
g(z)+s\log|z|=\int\log|z-w|\,d\nu(w)-B_\infty .
$$
In particular this potential is continuous, and $\int\log|w|\,d\nu(w)=B_\infty-B_0$.

For a probability measure $\mu$ on $E$ put
$$
I_s(\mu)=\iint\log|z-w|\,d\mu(z)d\mu(w)-2s\int\log|z|\,d\mu(z).
$$
Then
$$
\sup_{\mu} I_s(\mu)=I_s(\nu)=(1-s)B_\infty+sB_0 .
\tag{2}
$$
Indeed, the mixed term in the expansion about $\nu$ vanishes because its weighted potential is constant on $E$. The logarithmic energy of $\mu-\nu$ is nonpositive. This last assertion for a compactly supported signed measure of total mass zero and finite energy follows by smoothing and integrating by parts, which gives minus the Dirichlet integral of its potential divided by $2\pi$. To justify the limit one can smooth each measure with a smooth radial decreasing approximate identity on disks. For each pair, the averaged logarithmic kernel decreases to the original kernel as the radii decrease by the circle mean identity, so each of the three finite energy integrals converges separately. If $\mu$ has energy $-\infty$, the upper bound is automatic.

If (1) fails, the right side of (2) is strictly negative. Consequently some fixed closed neighborhood $C$ of $E$ disjoint from zero still has $\sup_{\operatorname{supp}\mu\subset C} I_s(\mu)<0$. Otherwise take weak limits along nested shrinking neighborhoods and bound the logarithmic kernel from above by the continuous truncations $\max(-A,\log|z-w|)$ before sending $A$ to infinity. The same compactness argument for empirical measures shows that if $r\to\infty$, $m/r\to s$, then for all $z_i\in C$,
$$
\prod_{i<j}|z_i-z_j|^2\prod_{i=1}^r |z_i|^{-2m}
\le e^{-c r^2}
\tag{3}
$$
for some $c>0$ and all sufficiently large $r$. The diagonal omitted from the pair sum costs at most $A/r$ in the normalized truncated sum.

## 2. A rectangular matrix of integral moments

With $f_\infty,f_0$ denoting the two germs, put
$$
\mu_j=[z^{-j-1}]\,(f_\infty-f_0),\qquad j\in\mathbb Z .
$$
These are integers, each also given by $(2\pi i)^{-1}\int_\Gamma f(z)z^j\,dz$ for a fixed finite system of contours $\Gamma$ in $C\setminus E$ surrounding $E$ and excluding zero. For instance take the boundary of a finite union of small closed squares with $E$ in its interior, oriented positively around that union. The identity follows by integrating between small and large concentric circles and deleting the union, using the branch from Section 1 in every component.

Choose a nonnegative integer $D$ such that both germs have polar order at most $D$, and fix an integer $\delta>2D+2$. Let $N=m+n+1$ tend to infinity through positive integers $m,n$ with $m/N\to s$. Put $r=N-\delta$. Form the matrix $(\mu_{i+j})$ with rows $-m\le i\le n$ and columns $-m\le j\le n-\delta$. Suppose for contradiction that (1) fails, so (3) holds.

Every $r$-row minor of this matrix vanishes for sufficiently large $N$. To see this, expand its determinant by multilinearity of integration and symmetrize the $r$ variables. The integrand for row indices $i_1<\cdots<i_r$ is
$$
\frac{1}{r!(2\pi i)^r}
\det(z_k^{i_j})_{j,k}\,
\det(z_k^{-m+j-1})_{j,k}
\prod_k f(z_k)\,dz_k
$$
on $\Gamma^r$. Factoring the negative powers gives the squared Vandermonde and $\prod_k z_k^{-2m}$, with one additional Schur polynomial. Its partition fits an $r\times\delta$ rectangle because $0\le i_j+m-(j-1)\le\delta$. By the alternating determinant and tableau descriptions of Schur polynomials, its modulus on $C^r$ is at most $2^{r\delta}R^{r\delta}$ for $R=\max(1,\max_{z\in C}|z|)$. Indeed entries in each of at most $\delta$ columns of a semistandard tableau strictly increase and are chosen from $1,\ldots,r$. The contour lengths and suprema of $|f|$ contribute only an additional exponential in $r$. By (3) each minor has modulus less than one for sufficiently large $N$, uniformly over the row choices. Integrality proves the assertion.

## 3. Gluing the two approximations

The rectangular matrix now has a nonzero column kernel vector $(c_j)$. Set $B(z)=\sum_j c_j z^{m+j}$, a nonzero polynomial of degree at most $N-1-\delta$. By the row equations, the Laurent coefficients of $B f_\infty$ and $B f_0$ agree at every index from $m-n-1$ through $2m-1$. There is therefore a Laurent polynomial $A$ matching $Bf_0$ at all exponents below $2m$ and matching $Bf_\infty$ at all exponents above $m-n-2$. Each germ has only a finite tail in the required direction, and the prescribed ranges overlap.

The Laurent polynomial $A^2-B^2Q$ has order at least $2m-D$ at zero by factoring using $f_0$. At infinity its largest exponent is at most
$$
(m-n-2)+(N-1-\delta+D)=2m-2-\delta+D
$$
by factoring using $f_\infty$. The latter exponent is strictly smaller than $2m-D$. Hence $A^2=B^2Q$, contrary to the hypothesis. This proves (1).

## 4. Consequence for one finite pole

Suppose $Q=Q_*(\varphi)$ with $Q_*$ polynomial of even degree, and $\varphi$ a Laurent polynomial of leading term $z^q$ and trailing term $C z^{-k}$ where $q,k>0$. Assume the nonsquareness and integrality conditions above. Label the two positive sheets by their projections to the same positive point at infinity on the original double cover. Let its canonical dipole be $U_*$ with constant $a$. By uniqueness, $U_*\circ\varphi=qU_\infty+kU_0$ on the new cover, with the lift to the original cover implicit. Comparing regular parts at the two poles gives
$$
q b_\infty=a+k v,\qquad k b_0=a+qv-\log|C|.
$$
When $|C|=1$, the determinant identity is
$$
qk(b_\infty b_0-v^2)=a\big(a+(q+k)v\big).
$$
Thus if $a>0$, any such map must have $v\ge-a/(q+k)$. Equivalently, for the opposite choice of sign at zero the quadratic form in (1) cannot become negative. This is a necessary arithmetic inequality. A construction violating it for hypothetical small positive Mahler measure is still missing.
