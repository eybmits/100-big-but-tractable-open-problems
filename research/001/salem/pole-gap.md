# A uniform pole gap for integer Taylor series

[Technical notebook](../notes.md)

This uses the [bounded-height sparse quotient lemma, Section 1](../bounds/sparse-ratio.md) and a theorem of Bombieri and Zannier. It permits arbitrarily many growing terms in the weighted power sum application. The resulting bound is qualitative.

## 1. Sparse numerators and denominators after cancellation

Suppose $F_j\ne0$ are integer Taylor series and $A_j,B_j$ are analytic in the disk with coefficient $\ell^2$ norms at most one, $A_j=F_jB_j$ as formal series, and $|B_j(0)|\ge\delta>0$. Then $F_j$ are rational and can be represented as $V_j/U_j$ with integer polynomials having uniformly bounded numbers of terms *and* uniformly bounded coefficients, by the sparse quotient lemma. The height bound follows by taking maximal minors of the dependent columns on the first rank-increasing rows, as in that proof.

We claim that along some subsequence the reduced denominator is, up to a nonzero rational factor, a monomial and products or quotients of cyclotomic polynomials, represented by an integer Laurent polynomial with boundedly many terms. Here is the full cancellation argument.

Pass to fixed support sizes and fixed nonzero coefficients, enumerate all exponents of $U_j,V_j$ by a vector $a_j\in\mathbb Z^s$, and take a diagonal subsequence so that for each $b\in\mathbb Z^s$ the relation $b\cdot a_j=0$ either holds eventually or fails eventually. The set $\Lambda$ of eventual relations is a saturated subgroup of $\mathbb Z^s$, hence the quotient is free abelian of some rank $r$. A finite basis of $\Lambda$ holds simultaneously on all sufficiently large indices. Each $a_j$ then induces a homomorphism $\mathbb Z^s/\Lambda\to\mathbb Z$, given in a fixed basis by a vector $v_j\in\mathbb Z^r$. No fixed nonzero integer vector is orthogonal to $v_j$ infinitely often. The case $r=0$ gives constants, so take $r\ge1$.

Write $\phi_j(z)=(z^{v_{j,1}},\ldots,z^{v_{j,r}})$. The original pair is the specialization by $\phi_j$ of a fixed pair of Laurent polynomials in $r$ variables, by using the images of the standard basis vectors in the quotient. Cancel their multivariate gcd over $\mathbb Q$ and denote the resulting denominator and numerator by $U,V$, clearing fixed scalar denominators. They are coprime over $\overline{\mathbb Q}$ as well, since the product of the distinct conjugates of a common irreducible factor would give a rational common factor after normalization. The specialization of the cancelled factor is nonzero for large $j$, since distinct monomial exponents of a fixed polynomial stay distinct under $v_j$. Hence
$$
  F_j(z)=V(\phi_j(z))/U(\phi_j(z)).
$$
Each irreducible component of $U=V=0$ in the torus has codimension at least two. The [Bombieri–Zannier theorem in the form of Amoroso, Leroux and Sombra, Theorem 3.1](https://arxiv.org/pdf/1307.5788) implies the following. If $\alpha\in\overline{\mathbb Q}^{\times}$ is not a root of unity and $\phi_j(\alpha)$ belongs to such a component, then $b\cdot v_j=0$ for a nonzero integer vector $b$ of bounded size depending only on the component. There are finitely many components and finitely many possible $b$, so this is impossible for all sufficiently large $j$. Consequently all remaining common factors of the two specialized polynomials, after clearing monomial shifts, are powers of $z$ and cyclotomic factors. This proves the claim without any assumption about multiplicities.

Let $D_j\in\mathbb Z[z]$ be the primitive reduced denominator of $F_j$, chosen with positive constant coefficient. Then $D_j(0)=1$. For completeness, the shifts of the integer coefficient sequence of $F_j$ span a finite-dimensional rational space by rationality. Finitely many evaluation coordinates embed the space into $\mathbb Q^d$, so the integral span of the shifts is a subgroup of $\mathbb Z^d$, finitely generated and free. Shift acts on that lattice by an integer matrix $T$. The sequence therefore has denominator dividing $\det(I-zT)$, by the geometric series for $(I-zT)^{-1}$. Gauss's lemma yields the asserted constant term.

Clear Laurent powers in $U(\phi_j)$, strip any factor $z$, and divide by the content. The resulting primitive integer polynomial has a bounded number of terms and differs from $D_j$ only by a sign and cyclotomic factors, by Gauss's lemma and the cancellation argument. Hence its Mahler measure equals
$$
 M(D_j)=\prod_{\substack{\beta\ {\rm pole\ of}\ F_j\\|\beta|<1}}|\beta|^{-1},
$$
where poles are counted with multiplicity. Apply [Dobrowolski and Smyth, Theorem 2](https://arxiv.org/pdf/1606.04376) to the sparse polynomial. A sequence of these products strictly above one and tending to one would remain so along the extracted subsequence, a contradiction.

**Pole gap.** For every fixed $\delta>0$ in the analytic hypotheses above, there is $c(\delta)>0$ such that either $F$ has no poles in the disk or
$$
 \sum_{\beta\ {\rm pole},\,|\beta|<1}\log(1/|\beta|)\ \ge\ c(\delta).
$$
## 2. Arbitrarily many growing terms

Assume
$$
 u_n=\sum_{i=1}^{t} b_i\alpha_i^n+\int_{|a|\le1}a^n\,d\nu(a)\in\mathbb Z,\qquad
 \sum_{i=1}^t|b_i|+\|\nu\|_{\rm TV}\le K,\qquad n\ge0,
$$
where the $\alpha_i$ are distinct, $|\alpha_i|>1$, $b_i\ne0$ and $t\ge1$ is arbitrary. Then
$$
 h=\sum_i\log|\alpha_i|\ \ge\ c_K>0
$$
independently of $t$. No algebraic assumption is needed on the individual terms.

**Proof.** It suffices to treat $h\le1$. The generating function is $F=F_{\rm in}+F_{\rm out}$, with
$$
 F_{\rm in}(z)=\int\frac{d\nu(a)}{1-az},\qquad
 F_{\rm out}(z)=\sum_i\frac{b_i}{1-\alpha_i z}.
$$
Inside the disk its poles are exactly $1/\alpha_i$, all simple. Put $\mathcal B$ equal to the finite Blaschke product with these zeros, so $|\mathcal B(0)|=e^{-h}$ and $|\mathcal B|=1$ on the circle.

Decompose $\nu$ into at most four positive measures with scalar coefficients from $1,-1,i,-i$, using positive and negative parts of the real and imaginary components. Let $G_1,\ldots,G_4$ be their respective transforms with kernel $(1-az)^{-1}$, using zeros as needed. Similarly decompose the discrete measure of weights $b_i$ at $1/\bar\alpha_i$ and write its positive components' transforms as $G_5,\ldots,G_8$. Every individual mass is at most $K$, and $\Re G_j\ge0$, whence $|1+G_j|\ge\max(1,|G_j|)$. With $D_{\rm in}=\prod_{j=1}^4(1+G_j)$ and $D_{\rm out}=\prod_{j=5}^8(1+G_j)$,
$$
 |F_{\rm in}/D_{\rm in}|\le4
$$
throughout the disk. On the circle one has
$$
  \frac1{1-\alpha_i z}=1-\overline{\frac1{1-z/\bar\alpha_i}}.
$$
Thus $|F_{\rm out}|\le K+\sum_{j=5}^8|G_j|$ there. The function $\mathcal B F_{\rm out}/D_{\rm out}$ is analytic through the closed disk, so the maximum modulus principle bounds it by $K+4$ throughout the disk.

Now take
$$
 B=\frac{\mathcal B}{(K+8)D_{\rm in}D_{\rm out}},\qquad A=BF.
$$
Both are analytic and bounded by one in the disk, hence have coefficient $\ell^2$ norms at most one by Parseval. Moreover $|B(0)|\ge e^{-1}/((K+8)(1+K)^8)$. The pole gap gives the result.

This applies, for example, if a noncyclotomic irreducible monic integer polynomial with nonzero constant coefficient supplies the growing terms through a nonzero integral weighted power sum over all its conjugates, with uniformly bounded sum of absolute weights. The unweighted trace costs the degree. The argument does not supply uniformly bounded weights for general algebraic units.
