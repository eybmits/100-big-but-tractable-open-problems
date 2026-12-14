[Main notebook](notes.md) · [Session report](README.md) · [PDF](report.pdf)

# Propagation of shear pairs in dimension three

*Working argument for #004. No independent proof review or claim of priority.*

This argument gives a necessary condition on the interior limit set of a counterexample to the classical real Littlewood conjecture. It does not show that the condition is impossible. The distinction between shear pairs and entire shear orbits also appears in [An and Weiss, proof of Theorem 2](https://arxiv.org/pdf/1212.0216).

Write $X$ for the space of unimodular lattices in $\mathbb R^3$, $A$ for the group of positive diagonal matrices of determinant one, and $u_{ij}(t)=I+tE_{ij}$ for $i\ne j$. Say $K$ has a pair in direction $ij$ if $x,u_{ij}(t)x\in K$ for some $t\ne 0$, with the points distinct.

**Claim.** If a compact $A$-invariant subset $K$ of $X$ has a pair in one direction, then it has pairs in all six directions. The bases of these pairs need not be the same.

Every nonzero vector in every lattice in $K$ has all coordinates nonzero. Otherwise $A$ could shrink that vector arbitrarily, contradicting compactness. This holds also for the compact $A$-invariant set of dual lattices $K^*$. A nontrivial $u_{ij}(t)$ cannot fix a lattice in $K$, since subtracting a vector from its image would produce a nonzero vector on a coordinate axis.

## A repeated eigenvalue flow

Relabel coordinates to start with $x,u_{12}(t)x\in K$, $t\ne 0$. Let

$$
b_r=\mathrm{diag}(e^r,e^r,e^{-2r}),\qquad
 U(v)=I+v_1E_{13}+v_2E_{23}.
$$

Take a nonempty compact minimal set $Z$ for the $b_r$-flow inside the closure of the $b_r$-orbit of $x$. Commutation gives $u_{12}(t)Z\subset K$.

We show that $Z$ contains $z,U(v)z$ with $v\ne 0$. If it does not, every small relative matrix $g$ between points of $Z$ preserves the line $\mathbb Re_3$. Indeed, otherwise take $g_n\to I$ with $z_n,g_nz_n\in Z$ and $v_n=((g_n)_{13},(g_n)_{23})\ne 0$. Choose $r_n$ so $e^{3r_n}|v_n|=1$. Then along a subsequence $b_{r_n}g_nb_{-r_n}\to U(v)$ with $|v|=1$. Compactness gives the asserted pair, a contradiction. Thus line preservation holds throughout some neighborhood of the identity.

Choose $z\in Z$ and times $r_n\to+\infty$ with $b_{r_n}z\to z$, which exist by minimality. By local lifts we have $b_{r_n}z=g_nz$ with $g_n\to I$. Discard finitely many terms so all $g_n$ preserve the line. The matrices $H_n=g_n^{-1}b_{r_n}$ stabilize $z$, preserve $\mathbb Re_3$, and satisfy

$$
e^{-r_n}H_n\longrightarrow P=\mathrm{diag}(1,1,0).
$$

In a lattice basis $z=M\mathbb Z^3$, the column $q=M^{-1}e_3$ has rationally independent coordinates. Otherwise $M^{-T}k$ would be a nonzero dual vector with last coordinate zero for an integer $k\ne0$. All $M^{-1}H_nM$ are integral and have the common eigenvector $q$. They commute since their additive commutators are rational matrices annihilating $q$. Each $H_n$ therefore commutes with $P$ by taking the limit in the display.

Fix a nonscalar $H=H_n$, which exists by that same limit. Its eigenvalue $\lambda$ on the line is irrational, since a rational eigenvalue there would make $M^{-1}HM-\lambda I$ a rational matrix annihilating $q$. Multiplication by this eigenvalue preserves the three-dimensional rational span of the coordinates of $q$. That span is a vector space over $\mathbb Q(\lambda)$, so the degree divides three and must be three. Thus the characteristic polynomial of $H$ is irreducible and has distinct roots.

## Centralizer argument

The connected centralizer $D$ of $H$ in $\mathrm{SL}_3(\mathbb R)$ is abelian of dimension two and contains $B=\{b_r\}$, since $b_r$ is a linear combination of $I,P$. In a real eigenbasis it consists of positive diagonal matrices if the roots are real. With a complex pair it consists of positive scalings and rotations on the real two-plane, with the remaining scaling fixed by the determinant. The two-plane is $\langle e_1,e_2\rangle$ in either case by commutation with $P$ and simplicity of the spectrum.

The orbit $Dz$ is closed and the map $D/\mathrm{Stab}_D(z)\to Dz$ is a homeomorphism. To see both assertions, let $d_nz\to y$ with $d_n\in D$. Write $d_nz=h_n y$, $h_n\to I$. Then $h_n^{-1}Hh_n$ belongs to the discrete stabilizer of $y$ and tends to $H$. Thus it equals $H$ eventually. It follows that $h_n\in D$ eventually, by the explicit description of the centralizer near identity. Hence $y=h_n^{-1}d_nz\in Dz$, and the small $h_n$ exhibit convergence in the quotient as well.

The flow $B$ has no nonzero period on any lattice. A repeated eigenvalue of an integral characteristic polynomial of degree three must be rational, since any algebraic conjugate is equally repeated. A rational eigenvalue of a unimodular integral matrix is a unit $\pm1$, ruling out $e^r$ for $r\ne0$. The closure of $Bz$ in the abelian Lie group $D/\mathrm{Stab}_D(z)$ is a compact connected subgroup. It must be the full two-dimensional group. Indeed a one-dimensional compact connected subgroup is a circle, on which a nontrivial continuous one-parameter subgroup has a period, and a two-dimensional closed subgroup is open. We conclude that $Dz=Z$.

This is impossible. In the complex case the rotations in the plane can send the projection of a lattice vector to a coordinate axis. In the split case, let $p_1,p_2$ be the two eigenvectors in the plane. For either of the first two coordinate functionals, nonvanishing on both $p_1,p_2$ would allow a choice of lattice vector with opposite signed contributions on the two eigenlines. Such vectors form an open cone and every lattice meets a nonempty open cone. Independent positive rescaling of the eigenlines then makes this coordinate zero. Thus both functionals must each vanish on an eigenline, forcing $D=A$. But $u_{12}(t)Dz\subset K$ is then impossible by the same argument applied to the functional $X_1+tX_2$.

## Propagation

We have obtained $z,U(v)z\in Z$, $v\ne0$. The images under $u_{12}(t)$ are in $K$, with relative matrix $U(v_1+t v_2,v_2)$. In at least one of the two pairs the first component is nonzero. Conjugate that pair by $\mathrm{diag}(e^s,e^{-2s},e^s)$ and pass to a limit as $s\to+\infty$. The second component disappears, giving a pair in direction $13$. Applied to $K^*$, this implication changes $21$ to $23$, giving $32$ in $K$. Thus any arrow $ij$ forces $ik$ and $kj$ for the third index $k$. Iteration gives all six directions.

## Why a Littlewood counterexample starts the propagation

Put $L=\{(n,n\alpha-p,n\beta-q):n,p,q\in\mathbb Z\}$. A positive lower bound on $n\|n\alpha\|\|n\beta\|$ makes the orbit under $a(s,t)=\mathrm{diag}(e^{-s-t},e^s,e^t)$, $s,t\ge0$, relatively compact by the shortest-vector bound. Let $K$ be all limits with both $s,t\to+\infty$. This is a compact $A$-invariant set.

If $K$ has no shear pairs, then all sufficiently small relative matrices between points of $K$ are diagonal. Otherwise take $g_m\to I$ with $x_m,g_mx_m\in K$ and a fixed off-diagonal entry $(i,j)$ of largest off-diagonal absolute size $\epsilon_m>0$. Conjugate by the diagonal with entries $\epsilon_m^{-1/2},\epsilon_m^{1/2},1$ at $i,j,k$, respectively. Only the $(i,j)$ entry survives off the diagonal, with limit $\pm1$ along a subsequence. Compactness produces the forbidden pair.

Let $d=a(1,1)$. Since $d^nL$ approaches $K$, choose $y_n\in K$ and $h_n\to I$ with $d^nL=h_ny_n$. By right multiplying $h_n$ by a small diagonal and adjusting $y_n$ in $K$, normalize the three diagonal entries of $h_n$ to a common positive value. For all large $n$, $h_{n+1}^{-1}d h_n d^{-1}$ sends $dy_n$ to $y_{n+1}$ and is close to identity, so is diagonal. The normalization and determinant one force it to be identity. Consequently $h_{n+1}=d h_n d^{-1}$ eventually. Since $h_n\to I$, the only possible nonzero off-diagonal entries of these $h_n$ are $12$ and $13$. Such matrices preserve the second and third coordinates. But $d^nL$ contains vectors on those axes, whereas no lattice in $K$ has a nonzero vector with a zero coordinate. This proves existence of a first pair.

## Gap

The different shear directions may occur at different base lattices or in different closed subsets for the repeated eigenvalue flows. Nothing here gives even an interval of shear parameters at one base lattice. An entire shear orbit inside a compact $A$-invariant set would be impossible, since one can choose its parameter to make a coordinate of a nonzero lattice vector vanish.

## A transverse period for one direction suffices

Let $K$ be a compact $A$-minimal set, $B=\{b_r\}$ as above, and $Z\subset K$ a $B$-minimal set. Suppose $aZ=Z$ for some $a\in A\setminus B$. Then $K$ is a compact $A$-orbit. This uses propagation together with the argument of [An and Weiss, proof of Theorem 2](https://arxiv.org/pdf/1212.0216) in a single direction.

Indeed $AZ$ is compact because the quotient by $B\langle a\rangle$ is compact, so minimality gives $AZ=K$. Every $B$-orbit closure in $K$ is a translate of $Z$ and is therefore $a$-invariant. Take a putative pair $x,u_{12}(t)x\in K$. The two $B$-orbit closures are compact minimal sets, and powers of $a$ in the appropriate sign make the pair arbitrarily close. Consequently those two closures intersect and are equal, say to $W$. As $B$ commutes with the shear, $u_{12}(t)W=W$. Conjugating by powers of $a$ gives nonzero shear parameters tending to zero in the stabilizer, so this closed stabilizer contains all $u_{12}(s)$. This contradicts nonvanishing of every coordinate. Therefore $K$ lacks a $12$-pair and by propagation lacks every pair. The small-relative-matrix argument above implies that each $A$-orbit is open in $K$, so there is only one.

The same conclusion follows from $AZ=K$ alone. The closed stabilizer of $Z$ in $A$ contains $B$. To see that it strictly contains $B$, write $c_s=\mathrm{diag}(e^s,e^{-s},1)$. The compact unions $\bigcup_{|s|\le n} c_s Z$ cover $K$, so one has interior by Baire category. The $A$-translates of that interior cover $K$ by minimality, and a finite subcover gives $K=\bigcup_{|s|\le N} c_s Z$ for finite $N$. The set $c_{N+1}Z$ then intersects one $c_s Z$ with $|s|\le N$. By $B$-minimality they coincide, giving the required period.

### Stabilizers of the repeated-eigenvalue minimal set

For such a $Z$, let $S$ be the subgroup of the embedded $\mathrm{SL}_2(\mathbb R)$ on the first two coordinates that preserves $Z$. If $K$ is not a compact orbit, then $S$ is finite.

* A hyperbolic element, after squaring and conjugating in the two-plane, gives a transverse positive diagonal symmetry of the transformed $B$-minimal set $Z'$. Its $A$-saturation is compact by the period and minimal because every point lies on a $B$-minimal translate of $Z'$. The preceding result makes the saturation a compact orbit. The $B$-flow is dense on this orbit, by the no-period argument above, so $Z'$ is the whole orbit. On undoing conjugation, the open-cone argument in the centralizer proof forces the original eigenlines to be the two coordinate axes. Then $Z$ and hence $K$ are compact $A$-orbits.
* A nonscalar parabolic element, after squaring and conjugation, would give a compact family of lattices invariant under $u_{12}(t)$ for fixed $t\ne 0$. Fix a lattice in this conjugated family. Its primal and dual lattices still have nonzero third coordinate on every nonzero vector, since the conjugation only changes the first two coordinates. There are nonzero vectors with both last coordinates arbitrarily small. Indeed among integer linear combinations of a fixed basis with coefficients between $0$ and $N$, the last two coordinates lie in a square of side $O(N)$. Partitioning into squares of side $N^{-1/4}$ and subtracting two points in one square proves the assertion. The sublattice of vectors with second coordinate zero has rank at most one, since a rank-two kernel would give a nonzero dual vector parallel to the second axis. On a rank-one sublattice the absolute third coordinate is bounded away from zero on nonzero vectors. Thus the small projected points can be chosen with second coordinate nonzero. An integer shear power can reduce the first to at most $|t|/2$ times the second in absolute value, contradicting compactness.
* If every nonscalar element is elliptic, fix one such element and conjugate it to a rotation $R_\theta$ with $\sin\theta\ne0$. For any $g$ of the conjugated group, write a singular value decomposition with rotations and singular values $r,r^{-1}$, $r\ge 1$. The trace of $R_\theta g R_\theta g^{-1}$ is $2\cos^2\theta-(r^2+r^{-2})\sin^2\theta$. The absence of hyperbolic elements bounds $r$. The group is closed and bounded, hence compact. After averaging an inner product it is contained in the rotations in some coordinates. An infinite closed subgroup would then give all rotations, again making a coordinate vanish.
