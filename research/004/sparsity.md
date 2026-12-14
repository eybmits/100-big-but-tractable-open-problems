[Main notebook](notes.md) · [Session report](README.md) · [PDF](report.pdf)

# Conditional sparsity of dual coefficients

*Working argument for #004. No independent proof review or claim of priority.*

This argument is conditional on a positive Littlewood lower bound. It gives no contradiction so far.

Write $|j|_+=\max(1,|j|)$ for integers $j$. Fix $c>0$ and let

$$
E_c=\{(\alpha,\beta)\in\mathbb R^2:
        n\|n\alpha\|\|n\beta\|\ge c\quad\text{for all integers }n\ge1\}.
$$

If a pair violates Littlewood's conjecture it lies in some $E_c$. A zero product at any given positive integer would repeat at every positive multiple.

For $A\ge2,\ \eta>0$ set

$$
S_c(A,\eta)=\{a\in\mathbb Z: |a|\le A,\ \exists(\alpha,\beta)\in E_c,\
                   \exists b\in\mathbb Z,\quad |b|_+\|a\alpha+b\beta\|\le\eta\}.
$$

There is **no bound on the size of $b$**, and the same set contains the relevant coefficients from all pairs with the specified lower bound.

**Claim.** For every $\epsilon>0$,

$$
|S_c(A,\eta)|\ll_{c,\epsilon} A^\epsilon (1+A\eta).
$$

In particular $ |S_c(A,C/A)|\le A^{o(1)}$ for any fixed $C>0$, with the upper bound understood as $A\to\infty$. Interchanging the two real numbers gives the same conclusion for the second coefficient.

## Common compact set

Use the dual lattice

$$
\Lambda_{\alpha,\beta}
  =\{(a,b,p-a\alpha-b\beta):a,b,p\in\mathbb Z\}
$$

and the commuting diagonal flows

$$
h_s=\operatorname{diag}(e^{-s},1,e^s),\qquad
g_t=\operatorname{diag}(1,e^{-t},e^t).
$$

Every $h_sg_t\Lambda_{\alpha,\beta}$, $s,t\ge0$, for $(\alpha,\beta)\in E_c$ belongs to one compact subset of $X=\mathrm{SL}_3(\mathbb R)/\mathrm{SL}_3(\mathbb Z)$. Indeed the dual lattice of this translate consists of the vectors

$$
(e^s(m+n\alpha),e^t(\ell+n\beta),e^{-s-t}n),\qquad m,\ell,n\in\mathbb Z.
$$

For $n\ne0$ the product of their absolute coordinates is at least $c$. For $n=0$ a nonzero vector has sup norm at least 1. Mahler compactness and continuity of lattice duality give the assertion. Let $K$ be the closure of the union of the displayed lattice translates. It is compact and forward invariant under both flows.

## Zero entropy, including the boundary direction

The proof of Theorem 10.1 in [Einsiedler, Katok and Lindenstrauss, 2006](https://arxiv.org/pdf/math/0612721) gives $h_{\rm top}(h_1|K)=0$. Here is the boundary case explicitly. If the entropy were positive, the variational principle would furnish an $h_1$-invariant probability measure $\nu$ on $K$ with positive entropy. Every translate $(h_sg_t)_*\nu$, $s,t\ge0$, remains on $K$ and has the same $h_1$-entropy by commutation and invertibility on $X$. Finite convex combinations preserve that entropy by affinity. The average over $[0,T]^2$ is a weak limit of such combinations and has entropy at least $h_\nu(h_1)$ by EKL Corollary 9.3. A weak limit of these averages as $T\to\infty$ is invariant under the entire positive diagonal group of determinant one, by the Følner property. Its $h_1$-entropy is still positive by the same upper semicontinuity. An ergodic component for the full group has positive $h_1$-entropy by the entropy decomposition formula. EKL Theorem 1.3 and Corollary 1.4 in dimension three force that component to be Haar probability, which cannot be supported in $K$. This only uses that $K$ is forward invariant under both flows. The entropy element itself may lie on the boundary of their positive cone.

## Integer first coordinates on a Bowen ball

By compactness, lattices in $K$ have a basis of uniformly bounded length $D=D(c)$ and a uniform positive lower bound for the shortest vector. There is a neighborhood $U$ of identity in $\mathrm{SL}_3(\mathbb R)$ such that at most one element of $U$ carries any given lattice in $K$ to another prescribed lattice. This follows from uniform local injectivity of the quotient map over the compact set. Choose a smaller neighborhood $V$ with $V\subset U,\ h_1Vh_{-1}\subset U$, all matrix entries of elements of $V$ bounded by 2, and $\|u-I\|D<1/2$ for all $u\in V$. Fix $\delta>0$ sufficiently small so two lattices in $K$ within $\delta$ are related by an element of $V$.

Let $m=\lceil\log A\rceil$. Cover the boundary family

$$
\mathcal F=\{g_t\Lambda_{\alpha,\beta}:t\ge0,\ (\alpha,\beta)\in E_c\}
$$

by sets of diameter less than $\delta$ for the Bowen metric $\max_{0\le j\le m} d(h_jL,h_jL')$ with integer $j$. The number required is at most $\exp(o(m))$ by zero topological entropy on $K$. Choose a representative $L_0\in\mathcal F$ in each nonempty set. For $L$ in the same set choose $u_j\in V$ with $h_jL_0=u_j h_jL$. By uniqueness in $U$ one has $u_{j+1}=h_1u_j h_{-1}$, hence $u_m=h_m u_0h_{-m}$.

The first coordinates of every vector of both $L,L_0$ are integers. On a basis of $L$ of length at most $D$, the first coordinate changes by less than $1/2$ under $u_0$, so it stays exactly the same. Linearity gives preservation of the first coordinate on every vector. Thus $u_m$ preserves the first coordinate as well.

## Count

For $a\in S_c(A,\eta)$, select a witness $b,\alpha,\beta$ and a nearest integer $p$ to $a\alpha+b\beta$. Set $t=\log |b|_+$. At $L=g_t\Lambda_{\alpha,\beta}$ the corresponding vector becomes, after $h_m$,

$$
v=(e^{-m}a,\ e^{-t}b,\ e^{m+t}(p-a\alpha-b\beta)).
$$

Its coordinates have absolute values at most $1,1,e^m\eta$. The representative receives $u_mv\in h_mL_0$ with first coordinate exactly $e^{-m}a$. The second row, third column entry of $u_m$ has size at most $2e^{-m}$ by conjugation. For $0<\eta\le1$ the second coordinate of $u_mv$ is therefore bounded by 6. The third is $O(1+A\eta)$. Such a box contains $O_c(1+A\eta)$ points of $h_mL_0$, by the uniform shortest-vector bound and disjoint-ball packing. Distinct $a$'s require distinct points. Multiplication by the Bowen cover size proves the claim. For $\eta>1$ the trivial bound $2\lfloor A\rfloor+1$ suffices.

## A lower bound and the remaining gap

For every one pair in $E_c$, the corresponding set at $\eta=1/A$ contains $\gg_c\log A$ distinct first coefficients when $A$ is a sufficiently large integer. To see this, write $\kappa=\inf_{L\in K}\min_{0\ne v\in L}|v|_\infty>0$, decreased to at most 1 if necessary. For $(a,b)\ne(0,0)$, rescale the dual lattice by $s=\log(2|a|_+/\kappa),\ t=\log(2|b|_+/\kappa)$. The first two coordinates have size at most $\kappa/2$, so

$$
|a|_+|b|_+\|a\alpha+b\beta\|\ge d,\qquad d=\kappa^3/4.
$$

For integer $B$, the $(A+1)(B+1)$ circular points $i\alpha+j\beta$, $0\le i\le A,0\le j\le B$, have a gap at most $1/((A+1)(B+1))$. Subtract endpoints to obtain $a,b$ with $|a|\le A,\ |b|\le B,\ \|a\alpha+b\beta\|\le 1/(AB)$. For $A,B>2/d$ the preceding bound forces $|a|\ge dA,\ |b|\ge dB$. Choose $B$'s in a geometric progression with integer ratio $>2/d$, starting above $2/d$ and stopping at $\sqrt A$. Repetition of $a$ at $B<B'$ gives $b\ne b'$ and

$$
\frac{d}{2B'}\le\|(b-b')\beta\|\le\frac{2}{AB},
$$

which is impossible for large enough $A$. This separates logarithmically many coefficients. To reach a contradiction from the upper bound one would need a positive power lower bound, or a stronger obstruction than counting.

## Two attempted transfers

Let $x=(\alpha,\beta)^t$ satisfy a positive Littlewood lower bound.

* For $T=\left(\begin{smallmatrix}d&c^t\\ b&A\end{smallmatrix}\right)\in SL_3(\mathbb Z)$ and $D=d+c^t x\ne0$, set $y=(b+Ax)/D$. If $E=nx-p$ and $(n',p')=T(n,p)$, then $n'=Dn-c^t E$ and $E'=n'y-p'=(A-yc^t)E$. For a continued fraction change $\alpha'=(a\alpha+b)/(q\alpha+d)$, $ad-bq=1$, and $\beta'=(\beta+g+h\alpha)/(q\alpha+d)$, one obtains $E'_1=E_1/(q\alpha+d)$, $E'_2=E_2+(hd-qg-q\beta)E'_1$. If $q$ is a convergent denominator for $\alpha$, the mixing coefficient has size at least $\|q\beta\|$, bounded below uniformly by hypothesis. This prevents a direct two-sided transfer of the extreme aspect ratios by entrywise bounds, even at a finite but increasing horizon. It does not in itself exclude transformed finite survivors.
* In the argument above, replacing the Bowen time $\log A$ by $\log(1/\eta)$ when $A\eta\gg1$ would be useful, since an upper density $o_{\eta\to0}(1)$ uniform in $A$ would contradict near-complete coverage by rotation intervals for fixed $\eta$. But the first transformed coordinate then has size $A\eta$, and leakage from that coordinate into both other ones under the Bowen change of basis is of the same size. Preservation of the first coordinate alone does not remove those terms.
