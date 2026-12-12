# Controlling extra cancellation under a cyclic restriction

[Technical notebook](../notes.md)

We use logarithmic Mahler measure $m$ with probability Haar measure. For a pair of nonzero integer Laurent polynomials $U,V$ on a torus, define
$$
\mu(U,V)=m(U/\gcd(U,V)).
$$
The gcd is in the integer Laurent ring, including any common integer content. The value is independent of the unit chosen, since units are signed monomials. All nonzero integer Laurent polynomials have nonnegative log measure by iterating Jensen on leading coefficients.

Let $T$ have coordinates $(X,Z_1,\ldots,Z_l)$, with $l\ge1$. Let $S\subset T$ be the connected subtorus given by
$$
X^N=Z^\gamma,\qquad
N\ge1,\quad \gamma\in\mathbb Z^l,\quad \gcd(N,\gamma_1,\ldots,\gamma_l)=1 .
$$
The projection $S\to\mathbb T^l$ is surjective, with each fiber a uniform grid of $N$ points in $X$. Averaging over the grid then over the base gives Haar probability on $S$, by translation invariance.

**Lemma.** Suppose $U,V$ are integer Laurent polynomials of $X$-widths at most $D$ and coefficient lengths at most $L$ (sum of absolute coefficients). Assume $N>2D$, so the restrictions $U_S,V_S$ are nonzero. Let $W$ be their gcd on $T$, including content, and $G$ the gcd on $S$ of the restrictions of $U/W$ and $V/W$, again including content. Then
$$
m(G)\le \frac{2D\log L}{N}.
$$
In fact, the argument needs only the two nonzero restrictions in place of $N>2D$. When $N>2D$, two distinct exponents in one input cannot become identical, since their difference would have to be a nonzero multiple of $(N,-\gamma)$. We also prove
$$
\mu(U,V)\ \le\ \mu(U_S,V_S)+m(U)-m(U_S)
+\frac DN\big(\log2+2\log L\big).
\tag{1}
$$
This estimate is one-sided. The final term does not involve the degrees in the $Z$ coordinates or any coefficient bound on a factor.

## 1. Factoring the generic Sylvester map

Write $R=\mathbb Z[Z_1^{\pm1},\ldots,Z_l^{\pm1}]$ and
$$
\mathcal A=R[X]/(X^N-Z^\gamma).
$$
Since $Z^\gamma$ is a unit, so is $X$ in $\mathcal A$. The ring is the integer group ring of the quotient of $\mathbb Z^{l+1}$ by the primitive vector $(N,-\gamma)$. Completing that vector to an integer basis identifies $\mathcal A$ with a Laurent polynomial ring over $\mathbb Z$ in $l$ variables. In particular it is a domain and a unique factorization domain. As an $R$-module it is free of rank $N$ with basis $1,X,\ldots,X^{N-1}$.

Multiply $U,V$ separately by powers of $X$ so they belong to $R[X]$ and both have nonzero constant coefficient in $X$. These shifts do not change any measure used here. Take $W=\gcd_{R[X]}(U,V)$ and put $U'=U/W$, $V'=V/W$. Write
$$
a=\deg_X U,\quad b=\deg_X V,\quad w=\deg_X W,\quad r=a+b-w .
$$
Over the fraction field of $R$, the polynomials $U',V'$ are coprime by Gauss's lemma.

Let $R[X]_{<j}$ denote polynomials of degree less than $j$, including the zero module for $j=0$. Consider the Sylvester map
$$
\Phi:R[X]_{<b}\oplus R[X]_{<a}\longrightarrow R[X]_{<a+b},
\qquad (f,g)\longmapsto fU+gV .
$$
It factors through $R[X]_{<r}$ by first applying $\Phi'(f,g)=fU'+gV'$ and then multiplying by $W$. Its generic rank is $r$. Indeed, over the fraction field the kernel consists exactly of $(f,g)=(hV',-hU')$ with $\deg h<w$. Choose a nonzero $r$-row, $r$-column minor $T_0$ of $\Phi$ in coefficient bases. By the factorization, $T_0$ is the product of the determinant of the selected $r$ rows of multiplication by $W$ and the determinant of the selected $r$ columns of $\Phi'$. Call the latter square matrix $H$.

Every column of the selected minor of $\Phi$ has Euclidean norm at most $L$ at every point of the $Z$-torus, by the coefficient length bound on the **original** inputs. Hadamard gives
$$
m(T_0)\le r\log L\le 2D\log L .
\tag{2}
$$
When $r=0$ the determinant is the empty determinant, equal to one.

## 2. Multiplicities of the additional common factor

Write
$$
G=\gcd_{\mathcal A}(U'_S,V'_S).
$$
It is nonzero by the restriction hypothesis. We show
$$
\operatorname{Norm}_{\mathcal A/R}(G)\ \mid\ \det H
\quad\text{in }R .
\tag{3}
$$
The norm here is the determinant of multiplication by $G$ on the free module $\mathcal A$. This determinant is nonzero since multiplication is injective.

Fix any irreducible $p$ of $R$. Localize $R$ at the prime $(p)$, obtaining the discrete valuation ring $R_p$ with residue field $\kappa$. Put $\mathcal A_p=\mathcal A\otimes_R R_p$. There is a surjection
$$
R_p[X]_{<r}\longrightarrow \mathcal A_p/(G)
\tag{4}
$$
given by the natural map. To verify this, reduce modulo $p$. At least one of $U',V'$ is a nonzero polynomial in $\kappa[X]$, since a simultaneous vanishing of every coefficient would make $p$ a common factor in $R[X]$. Its degree is at most $r$. Since it maps to zero in the reduced target, division by that polynomial shows that the powers $1,X,\ldots,X^{r-1}$ span the target over $\kappa$. If the polynomial is a nonzero constant, the reduced target is zero. This also handles $r=0$. Nakayama's lemma applied to the cokernel gives (4), since the target is finitely generated over $R_p$.

Every column of $H$ maps to zero in (4), by the definition of $G$. Consequently the cokernel of $H$ over $R_p$ surjects onto $\mathcal A_p/(G)$. These modules have finite length. For any square matrix of nonzero determinant over a discrete valuation ring, the length of its cokernel equals the valuation of its determinant, by Smith normal form. Apply this first to $H$ and then to multiplication by $G$. We obtain
$$
\operatorname{ord}_p(\det H)\ \ge\
\operatorname{ord}_p\big(\operatorname{Norm}_{\mathcal A/R}(G)\big).
$$
This holds at every irreducible of the unique factorization domain $R$, including rational primes. It proves (3).

**Equivalent elementary matrix argument.** The same divisibility follows from a block determinant. Let $M$ be the $N$ by $N$ matrix of multiplication by $G$ and let $E$ map the first $r$ powers of $X$ into the basis of $\mathcal A$. The reduction argument for (4) says that the columns of $[M\ E]$ span $\kappa^N$. Hence some $N$ by $N$ minor has determinant a unit of $R_p$, so $MP+EQ=I_N$ for matrices $P,Q$ over $R_p$ by the adjugate formula. Also $EH=MF$ for some matrix $F$ over $R_p$, since each selected column of $\Phi'$ is divisible by $G$ in $\mathcal A$. Thus $M^{-1}=P+FH^{-1}Q$ over the fraction field, and
$$
\frac{\det H}{\det M}
=\det H \cdot\det(P+FH^{-1}Q)
=\det\begin{pmatrix}P&F\\ -Q&H\end{pmatrix}\in R_p .
$$
This at every irreducible $p$ proves (3) using only reduction modulo primes and the determinant identity.

On the $Z$-torus, the norm is the product of the $N$ evaluations of $G$ at the roots of $X^N=Z^\gamma$. Indeed the specialized algebra over $\mathbb C$ splits into the product of $N$ copies of $\mathbb C$ by evaluation. Thus by the Haar fiber formula,
$$
N m(G)=m(\operatorname{Norm}_{\mathcal A/R}(G))
\le m(T_0)\le2D\log L.
\tag{5}
$$
The first inequality uses (3), the determinant factorization and nonnegative log measure of the residual integer Laurent polynomial. This controls the full common factor with all its multiplicities.

## 3. Comparing the generic gcd with its restriction

For any nonzero Laurent polynomial $Q$ of $X$-width at most $D$ whose restriction is nonzero,
$$
m(Q_S)\le m(Q)+\frac{D\log2}{N}.
\tag{6}
$$
For almost every $Z$, after clearing a monomial in $X$, factor $Q(X,Z)$ as a one-variable polynomial with roots $\beta_i$. Each linear factor contributes $N^{-1}\log|Z^\gamma-\beta_i^N|$ to the grid average of its log modulus. This is at most $\log^+|\beta_i|+(\log 2)/N$. Integrate over $Z$ to obtain (6).

Finally $W$ has $X$-degree at most $D$ and $W_S\ne0$. In the ring $\mathcal A$ we have $\gcd(U_S,V_S)=W_S G$ up to a unit. Therefore
$$
\begin{aligned}
\mu(U,V)
&=m(U)-m(W)\\
&=\mu(U_S,V_S)+m(U)-m(U_S)+m(W_S)-m(W)+m(G).
\end{aligned}
$$
Equations (5) and (6) prove (1).
