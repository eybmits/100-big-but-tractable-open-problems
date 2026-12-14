[Main notebook](notes.md) · [Session report](README.md) · [PDF](report.pdf)

# Why a fixed number of matched corners cannot suffice

*Working argument for #004. No independent proof review or claim of priority.*

This note checks a proposed contradiction using rectangles on the circle. It explains a failure of that proof strategy, conditional on the same dual lower bound a counterexample would have to satisfy.

Put $|r|_+=\max(1,|r|)$. Assume that for every nonzero integer pair $(r,s)$,

$$
|r|_+ |s|_+ \|r\alpha+s\beta\|\ge d>0.
$$

Take integer lists $a,b$ of length $m$ and permutation matrices $P,Q$. Suppose that for each $i$,

$$
|a_i|_+ |b_i|_+\le M,\qquad |(Pa)_i|_+ |(Qb)_i|_+\le M,
$$

and the two corners are close on the circle,

$$
\|(a_i-(Pa)_i)\alpha+(b_i-(Qb)_i)\beta\|\le\epsilon .
$$

If $4m^3 M\epsilon<d$, then the signed area
$F(a,b)=a\cdot b-(Pa)\cdot(Qb)$ is zero.

## Cut argument

Write $A=I-P$, $B=I-Q$. The columns of each matrix are oriented graph edges, with a zero column allowed for a loop. Label the columns of $A$ by $r_j=|a_j|_+$ and those of $B$ by $s_j=M/|b_j|_+$. At each of the two corners evaluated at vertex $i$, the label of its $A$ column is at most that of its $B$ column by the product bounds.

For $1\le t\le M$ let $U_t$ be the span of the $A$ columns with $r_j>t$, and $V_t$ the span of the $B$ columns with $s_j<t$. In the graph of these selected edges take any connected component $C$. Sum the approximate congruences over its vertices. Selected edges cancel. The two integers

$$
R=\sum_{i\in C}(Aa)_i,\qquad S=\sum_{i\in C}(Bb)_i
$$

satisfy $|R|\le 2mt$, $|S|\le 2mM/t$ and $\|R\alpha+S\beta\|\le m\epsilon$. The dual bound forces $R=S=0$. Vectors with zero sum on each component are exactly the span of its edge differences, by taking a spanning tree in each component. Thus both $Aa$ and $Bb$ belong to $W=\bigcap_{1\le t\le M}(U_t+V_t)$.

## Splitting the two filtrations

The $U_t$ decrease and the $V_t$ increase. These are finite chains of subspaces even though $t$ is real. Two finite flags have a common adapted basis. To see it, put both chains in increasing order and include the zero and whole spaces. At intersection $(i,j)$ extend a basis of the sum of intersections $(i-1,j)$ and $(i,j-1)$ to a basis of $(i,j)$. The previous choices agree on the overlap $(i-1,j-1)$, so neither spanning nor independence is lost. Proceed in order of increasing $i+j$.

Hence $W$ is a coordinate span in that basis. Each of its basis elements belongs to $U_1$ and $V_M$ by the endpoint conditions. It stays in $U_t$ for $t<r$ and lies in $V_t$ for $t>s$ for some labels $r,s$. It must have $s<r$, since the cut at $r$ would otherwise omit it. It therefore has both a lift on the $A$ columns with labels at least $r$ and a lift on the $B$ columns with labels at most $s$. For $M=1$, $W$ is already zero.

## Cancellation

Represent each basis element by a pair $(u,v)$ with $Au=Bv$ and a separating cut, with $u$ supported at strictly higher labels and $v$ at strictly lower ones. Decompose $a$ into the first members of such pairs and a kernel vector, and $b$ into the second members and a kernel vector. The coefficients in these two decompositions need not agree. Use $(u,0)$ and $(0,v)$ for kernel vectors, with cuts outside the label range.

For any two pairs with $Au=Bv=w$ and $Au'=Bv'=w'$ one has
$F(u,v')=u\cdot w'+w\cdot v'-w\cdot w'$. Orthogonality of $P,Q$ gives
$u\cdot w'+u'\cdot w=w\cdot w'$ and $v\cdot w'+v'\cdot w=w\cdot w'$. Thus $F(u,v')=-F(u',v)$. In the ordering where the first cut is higher, both products in $F(u,v')$ vanish coordinatewise by the ordering of labels at each corner. Antisymmetry handles the other ordering. Bilinearity proves the assertion.

## Consequence for the proposed argument

A fixed number of rectangles of size $O(N)$ with matching error $o(1/N)$ cannot produce the desired nonzero area under the dual hypothesis. A growing number of rectangles would have to escape the quantitative condition, while still keeping the total analytic error below the area. No such construction has been established.
