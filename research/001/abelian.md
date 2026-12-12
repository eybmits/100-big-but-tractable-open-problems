# The whole measure of a sparse polynomial over an abelian field

[Technical notebook](notes.md) · [Large-factor result](relative.md) · [Geometric reduction](compression.md)

For a Laurent polynomial $F$ with coefficients in a number field $K$ define $\mathfrak m(F)$ to be the average of the logarithmic Mahler measures at all embeddings, plus the sum over finite places $v$ of $\log\max_a|F_a|_v$ weighted by $[K_v:\mathbb Q_v]/[K:\mathbb Q]$. The absolute values extend those on $\mathbb Q$. This quantity is unchanged by scaling by a nonzero constant by the product formula. In one variable it is the sum, with multiplicity, of the absolute logarithmic heights of the nonzero roots. Indeed pass to a splitting field, use Jensen at infinity and multiplicativity of the Gauss norm at each finite place, and cancel the leading coefficient by the product formula.

Let $F$ have exactly $s$ nonzero terms in one variable over a finite abelian extension $K/\mathbb Q$. If $\mathfrak m(F)>0$, then
$$
\mathfrak m(F)\gg s^{-13}.
\tag{1}
$$
The implied constant is absolute. This statement concerns the whole measure, even if all positive-measure factors have degrees much smaller than the degree of $F$. For irreducible polynomials the separate [Gram matrix estimate](relative.md) gives the stronger exponent two. This note uses the original published relative Dobrowolski theorem.

## 1. Compress the degree without merging terms

We give details since allowing a changing coefficient field could otherwise introduce constants. Put $h=\mathfrak m(F)$ and assume $0<h<1/4$. We have $s\ge2$. Regard the $s$ terms as the restriction of $A(X)=\sum_{j=1}^s a_j X_j$ to the line of their exponents, shifting off any common monomial. Dividing the exponent vector by its gcd leaves the same Haar mean and separates the same terms. We will obtain a polynomial $Q$ with the identical list of coefficients, no collisions and
$$
h/2\le\mathfrak m(Q)\le2h,\qquad
\log(2+\deg Q)\ll s\log(2s/h).
\tag{2}
$$

For a single graph restriction $X^N=Z^\gamma$ in integral coordinates, suppose the width $D$ in $X$ satisfies $D/N\le\epsilon<1$. Distinct terms remain distinct on the graph. The finite-place parts are unchanged. At each individual complex embedding normalize the largest coefficient modulus to one for the comparison, so the coefficient sum is at most $s$. This normalization changes both logarithmic means by the same amount. The clipping argument of [Section 7 of the restriction estimate](geometry/transfer.md) works with arbitrary complex coefficients and gives an absolute difference at most
$$
\epsilon(T+\log s)+14s e^{-T/s}.
$$
It applies on the original and restricted tori because one may use any direction separating the terms in their respective character lattices. Take
$$
\eta=h/(100s),\qquad T=s\log(14s/\eta),\qquad
\epsilon=\eta/(1+T+\log s).
$$
Each step costs at most $2\eta$ also after averaging. There is no coefficient-height dependence.

Apply [Sections 2 and 3 of the compression argument](compression.md) with $k=s$, $R=1$ and this $\epsilon$. For clarity, start with the rational line and enlarge its tangent space along a shortest nonzero projected lattice vector as long as that vector has length at most $\epsilon/4$. Each enlargement compares two tori by a primitive graph with $D/N\le\epsilon$. Terms stay distinct since they were distinct on the initial line. The final lattice has covolume at most $(8\sqrt{s}/\epsilon)^s$. Pull back along the independent successive lattice vectors there, a finite covering, and substitute the mixed powers of Section 3 one by one. Their widths satisfy $D/N\le\epsilon/2$, so no coefficients coalesce. At most $2s$ comparisons give total error at most $4s\eta$. The product bound for the lattice vector lengths there gives $\log(2+\deg Q)\ll s\log(2s/\epsilon)\ll s\log(2s/h)$ after removing a monomial. This proves (2).

## 2. Apply the relative height bound

A positive $\mathfrak m(Q)$ gives a nonzero root $\beta$ which is not a root of unity by Kronecker's theorem. Put $D=[K(\beta):K]\le\deg Q$. Its $D$ conjugates over $K$ contribute $D h_W(\beta)$ to $\mathfrak m(Q)$. By [Amoroso and Zannier, Theorem 1.1](https://www.numdam.org/item/ASNSP_2000_4_29_3_711_0.pdf),
$$
2h\ge\mathfrak m(Q)\ge D h_W(\beta)
\gg\left(\frac{\log\log(5D)}{\log(2D)}\right)^{13}.
$$
Dropping the numerator up to an absolute constant and using (2) first yields $x=\log(1/h)\le13\log s+13\log(\log(2s)+x)+O(1)$. Absorb the logarithmic dependence on $x$ to get $x\ll\log(2s)$. Thus $\log(2D)\le C s\log(2s)$. Now use the full numerator and monotonicity of $\log t/t$ for $t\ge e$, with smaller degrees treated directly. The ratio in parentheses is at least a constant times $1/s$. This proves (1).

The argument also works with any exponent in place of 13 for which the cited relative height estimate holds with the same logarithmic ratio. In particular [Rovera's December 2026 preprint, Theorem 1.2](https://arxiv.org/pdf/2612.08848#page=2) would give exponent four by taking the degree over $\mathbb Q^{\rm ab}$, which is at most $D$. This last refinement is conditional on that preprint. The proof of (1) does not depend on it.
