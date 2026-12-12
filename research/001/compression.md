# A single logarithm from the real boundary norm

[Technical notebook](notes.md) · [Box construction](cover.md) · [Cancellation lemma](bounds/sylvester.md)

Let $h=\log M(P)>0$ for an integer polynomial. We allow multiplication and division by arbitrary finite products of cyclotomic polynomials, with the same letter $P$ for the resulting rational function. Put $K=\int|\log|P|-h|$ on the circle with probability Haar measure.

**Claim.** With absolute constants, for $0<h<1/4$,
$$
\log(1/h)\le18K+O(1).
\tag{1}
$$
This strengthens the [double logarithm argument](cover.md). It is uniform in the degree, the number of roots off the circle and the cyclotomic corrections. It is still conditional as a route to Lehmer's problem. It forces a lower bound for $K$ when $h$ is small, and does not provide the needed upper bound.

**More generally**, let $F=A/B$ be a nonzero formal integer Taylor series with $A,B$ analytic in the disk, having coefficient $\ell^2$ norms at most one, and $|B(0)|\ge\delta>0$. By the [sparse quotient lemma](bounds/sparse-ratio.md), $F$ is rational. Let $h$ now be the log measure of either its reduced integer numerator or its reduced integer denominator, cancelling common integer content too. If $0<h<1/4$, then
$$
\log(1/h)\le36\log(1/\delta)+O(1).
\tag{2}
$$
In particular the bound is independent of the measure of the other member of the pair.

We give a quantitative reduction to one variable of bounded degree for a quotient of sparse polynomials. Cancellation in the denominator is important. The proof uses a [Sylvester minor bound](bounds/sylvester.md) to account for additional common factors on a subtorus. Throughout, $m$ denotes logarithmic Mahler measure, including on tori of dimension larger than one. All polynomials on tori are Laurent polynomials. Monomials may be removed freely.

## 1. Quantitative reduction

Suppose $U,V\in\mathbb Z[X_1^{\pm1},\dots,X_k^{\pm1}]$ are nonzero, each with at most $s$ terms, Euclidean lengths of exponent vectors at most $R$ and sum of absolute coefficients at most $L$, with $R,L,s\ge1$. Suppose the restrictions to a connected one-dimensional subtorus $S$ are nonzero and the **reduced denominator** of $V|_S/U|_S$ has logarithmic measure $0<h<1/4$. We show that there is an integer polynomial $Q$ of degree $d$ with
$$
h/2\le m(Q)\le 2h,\qquad
\log(2+d)\ll k\big(\log(2kRs)+\log(1+\log L)+\log(1/h)\big).
\tag{3}
$$
The same result applies to the numerator by exchanging $U,V$.

We identify a connected subtorus with its rational tangent space modulo its lattice, writing angles in turns in this note. Its character ring is the Laurent polynomial ring in any integral coordinates for the torus. This ring over $\mathbb Z$ is a unique factorization domain. A nonzero integer Laurent polynomial always has $m\ge0$, by successive applications of Jensen's formula to a leading coefficient.

### A comparison across one relation

In a torus with coordinate $X$ and remaining coordinates $Z$, let $S'$ be given by a primitive relation $X^N=Z^\gamma$, $N>0$. Haar measure on $S'$ integrates first over the $N$ equally spaced $X$ values and then over $Z$. Write $D$ for an upper bound on the width of the $X$-exponents, and assume $D/N\le\epsilon<1/2$.

For any nonzero Laurent polynomial $A$ of width at most $D$, Jensen's formula and the product over this grid give
$$
m(A|_{S'})\le m(A)+(D/N)\log 2 .
\tag{4}
$$
Indeed, for each root $a$ of a generic $X$ fiber one has $|a^N-Z^\gamma|\le2\max(1,|a|)^N$. Leading coefficients are carried unchanged. Exceptional fibers of smaller degree or identically zero have measure zero. A nonzero polynomial of width less than $N$ cannot vanish identically on the graph. The estimate applies to every factor since widths add.

For the unreduced polynomials $A=U,V$, additionally assume that the full polynomial has at most $s$ terms and coefficient length at most $L$. These bounds are preserved under all integral monomial substitutions here, by the triangle inequality. Clipping the logarithm below at $-T$, the range has width at most $T+\log L$. In each $X$ fiber the squared modulus is a trigonometric polynomial of order at most $D$. There are at most $2D$ monotonicity intervals if it is nonconstant, and the clipped logarithm is monotone on each. The centered-arc quadrature estimate of [the five-term proof](five.md) therefore bounds the absolute difference of clipped means by $(D/N)(T+\log L)$. The clipping loss in either mean is at most
$$
6s^2 e^{-T/s}
$$
by [Dobrowolski's sublevel estimate](https://doi.org/10.4153/CMB-2016-066-x). Indeed choose an integral direction separating the distinct characters, apply the one-dimensional estimate on each translate, and integrate. After collecting like monomials the nonzero integer coefficients still have modulus at least one. For a monomial the loss is zero. Consequently
$$
|m(A|_{S'})-m(A)|\le \epsilon(T+\log L)+6s^2 e^{-T/s}.
\tag{5}
$$

Take
$$
\eta=\frac{h}{100(k+1)},\qquad
T=s\log(6s^2/\eta),\qquad
\epsilon=\frac{\eta}{1+T+\log L}.
\tag{6}
$$
The last comparison costs at most $2\eta$. The upper comparison (4) costs at most $\eta$.

### Lifting through that relation

Let $W$ be the gcd of $U,V$ on the larger torus, including integer content. Let $D_*=U/W$ there, and let $G$ be the gcd on $S'$ of the restrictions of $U/W$ and $V/W$. Then the reduced denominator on $S'$ is $D_*|_{S'}/G$. By [the cancellation lemma](bounds/sylvester.md),
$$
0\le m(G)\le 2(D/N)\log L\le 2\eta .
$$
Thus the logarithmic measure of the reduced denominator on the larger torus is at most that of the reduced denominator on $S'$ plus $5\eta$. To see this explicitly, subtract the smaller value from the larger. The difference is
$$
m(U)-m(U|_{S'}) + m(W|_{S'})-m(W)+m(G),
$$
bounded by $2\eta+\eta+2\eta$ using (5), (4) and the lemma. For the reverse direction, (4) applied to $D_*$ and nonnegativity of $m(G)$ give $m(D_*)\ge m(D_*|_{S'}/G)-\eta$. This argument uses the coefficient length of the original polynomials, with no bound assumed on the coefficients of their gcd.

## 2. Enlarging the torus until it has small height

Start on the given line $S$ in the $k$-torus. For the current rational subspace $E$ let $\Lambda_E=E\cap\mathbb Z^k$, and let $H(E)$ be its lattice covolume in $E$. The orthogonal projection of $\mathbb Z^k$ to $E^\perp$ is a lattice of covolume $1/H(E)$. Indeed a basis of the primitive lattice $\Lambda_E$ extends to a basis of $\mathbb Z^k$. Orthogonally projecting the additional basis vectors gives a basis of the projected lattice, and the volume factors.

Set $\rho=\epsilon/(4R)$. If $E$ is the whole space, stop. Otherwise take a shortest nonzero projected vector $p$. If $|p|>\rho$, stop. If $|p|\le\rho$ enlarge $E$ to $E'=E+\mathbb R p$. The new space is rational. The projection of $\Lambda_{E'}$ along $E$ is exactly $\mathbb Zp$ by minimality. Thus $u=p/|p|^2$ defines a primitive integral character on $E'$ cutting out $E$.

Choose a primitive vector $a$ in $\Lambda_{E'}$ with $u\cdot a\ge |a|/(2|p|)$. This is possible by approximating the direction of $p$ with a lattice direction, or directly since $p$ is rational. Use $a$ as the first vector of an integral basis of $\Lambda_{E'}$, with coordinate $X$. The relation for $E$ has the form $X^N=Z^\gamma$ with $N=u\cdot a$. The original width in that direction is at most $2R|a|$, so
$$
D/N\le 4R|p|\le\epsilon .
$$
All restrictions are nonzero because they are nonzero on the starting line. This is precisely a lifting step from Section 1.

There are at most $k-1$ such steps. At the final space $E$, the reduced denominator $D_*=U|_E/W$ therefore satisfies
$$
h-k\eta\le m(D_*)\le h+5k\eta,
$$
where $W$ is the gcd on the final torus.

At termination we have
$$
H(E)\le (2\sqrt k/\rho)^k .
\tag{7}
$$
Indeed in codimension $j>0$, a ball of radius $\rho/2$ packs modulo the projected lattice, so its covolume is at least the volume of a cube of side $\rho/\sqrt j$ inside the ball. In codimension zero $H(E)=1$.

## 3. Returning to a line of controlled degree

Let $r=\dim E$. Choose $a_i\in\Lambda_E$ greedily as a shortest vector outside the span of the preceding vectors. Their lengths $\lambda_i$ are nondecreasing. In Gram–Schmidt unit directions $e_i$ the open box $|\langle x,e_i\rangle|<\lambda_i/(2\sqrt r)$ packs modulo $\Lambda_E$. Indeed if a nonzero lattice vector were a difference of two points of the box and its highest nonzero coordinate had index $j$, it would be in the first $j$-dimensional span, outside the preceding span, with norm strictly below $\lambda_j$. Consequently
$$
\prod_{i=1}^r\lambda_i\le r^{r/2} H(E).
$$
These vectors give a surjective map from an $r$-torus to $E/\Lambda_E$ preserving Haar probability. They need not be a basis of the whole lattice.

In these new coordinates the absolute exponents in coordinate $i$ of $U,V$ are at most $A_i=\lceil R\lambda_i\rceil$. Every pulled-back factor has width at most $2A_i$ in that variable. Put $B_1=1$ and $B_{i+1}=B_i\lceil8A_i/\epsilon\rceil$. Substitute $X_i=X^{B_i}$ one coordinate at a time in increasing order. Just before replacing $X_{j+1}$ by $X^{B_{j+1}}$ the width in $X$ is at most
$$
2\sum_{i\le j} A_i B_i \le \frac\epsilon4\sum_{i\le j}B_{i+1}\le\frac\epsilon2 B_{j+1}.
$$
Thus (5) applies successively to $U$ and (4) to the pulled-back factors $W,D_*$. No nonzero input or factor vanishes at these steps.

Let $Q$ be the specialization of $D_*$, before further cancellation. Its log measure is at most $m(D_*)+k\eta$ by (4). It is at least $m(D_*)-3k\eta$, by subtracting the upper bound for the specialized $W$ from the lower bound for the specialized $U$. Removing monomials gives an integer polynomial with degree at most $B_{r+1}$. Since $\lambda_i\ge1$ and $R\ge1$, the product bound and equations (6) and (7) yield
$$
\log(2+B_{r+1})\ll k\log(2kR/\epsilon)
\ll k\big(\log(2kRs)+\log(1+\log L)+\log(1/h)\big).
$$
This proves (3).

## 4. Applying the reduction

Use [the box construction](cover.md) on the series $F$. Put $Y=\log(1/\delta)$. The proof gives an identity $F=V/U$ with supports in the same translate of an integer box in $k\le J\ll e^{4Y}$ generators. Cancel the common translation. Write the exponents as box combinations and choose one representation for each. This gives polynomials on a $k$-torus specializing to these inputs on the line defined by the generators.

Dividing the generator vector by its gcd parameterizes the same line. After that division, a coprime numerator and denominator over $\mathbb Z$ remain coprime upon the corresponding power substitution by Bézout over $\mathbb Q$ and invariance of content. The substitution preserves all measures. Thus either reduced log measure is unchanged. The constant case cannot arise for the chosen member of the pair since $0<h<1/4$.

In the notation of [the box construction](cover.md), we can take
$$
R=\sqrt{k}\,D^J,\qquad s=(2D^J+1)^J,\qquad L=s\delta^{-2s}.
$$
The last bound follows from the integer minors there. In particular
$$
\log(2kRs)+\log(1+\log L)\ll (1+Y)e^{8Y}.
$$
Writing $x=\log(1/h)$, (3) gives an integer polynomial with positive logarithmic measure at most $2h$ and
$$
1+\log(2+d)\ll e^{12Y}(1+Y+x).
$$
The weak form $m(Q)\gg(1+\log(2+d))^{-3}$ of [Dobrowolski's theorem, see Voutier](https://arxiv.org/abs/1211.3110) follows by taking a positive-measure irreducible factor, treating nonmonic and bounded degrees separately. We obtain
$$
x\le36Y+3\log(1+Y+x)+O(1).
$$
This first gives $x\ll 1+Y$ by absorbing the logarithm. To obtain an absolute additive error in (2), return to the full degree dependence in Voutier's bound. We have $1+\log(2+d)\le T_*=C e^{12Y}(1+Y)$ for some absolute $C\ge e^2$. The positive-measure irreducible factor has degree at most $d$. For large degrees the bound for its log measure is a positive constant times $(\log\log d/\log d)^3$, using monotonicity of $\log t/t$ for $t\ge e$. Bounded degrees cost only an absolute constant, by finiteness of the set of polynomials of bounded degree and bounded measure. Therefore
$$
2h\ge m(Q)\gg(\log T_*/T_*)^3\gg e^{-36Y}
$$
as $\log T_*\gg1+Y$. This proves (2).

Finally remove any common monomial from the modified polynomial $P$. For $h<1/4$ its nonzero end coefficients have modulus one, and its denominator can only have cyclotomic factors. Thus its Taylor coefficients are integers and its reduced numerator has log measure $h$. By [the outer-function construction](bounds/sparse-ratio.md) take $\delta=e^{-1-K/2}$. Applying (2) yields (1), using only the norm of the **real** boundary logarithm.

## 5. A necessary bound for every integer numerator

Let $P$ be an irreducible monic integer polynomial with $|P(0)|=1$ and $0<h=\log M(P)<1/4$. For **every** integer polynomial $Q$ not divisible by $P$,
$$
\int \log^+|Q/P|\ge \tfrac1{36}\log(1/h)-O(1).
$$
Indeed $Q/P$ has integral Taylor coefficients. Multiply by a finite Blaschke product cancelling the poles inside the disk. Its constant term has modulus $e^{-h}$ by the unit constant term of $P$. Now apply the outer-function argument to the resulting analytic function with boundary log positive part $\log^+|Q/P|$. Including the Blaschke product in the analytic denominator gives $\delta=\exp(-h-\int\log^+|Q/P|)$, so (2) proves the assertion. This permits $Q$ of arbitrary degree. Finding even one such numerator with uniformly bounded integral for every candidate $P$ would suffice for the original problem.
