# A double logarithm bound without restricting the number of roots

[Technical notebook](notes.md)

Write $h=\log M(P)>0$ for an integer polynomial. As in [the moment argument](moments.md), we may first modify $P$ by an arbitrary finite product and quotient of cyclotomic polynomials, using the same letter for the resulting rational function. Put $g(t)=\log |P(e^{it})|-h$, with probability Haar measure. We obtain
$$
\log\log(1/h)\le 4\|g\|_1+O\big(\log(2+\|g\|_1)\big)
\qquad (0<h<1/4).
\tag{1}
$$
In particular, for any sequence of positive measures $h$ tending to zero, the first norm has to tend to infinity at least on the scale of $\log\log(1/h)$, uniformly in the choice of cyclotomic corrections. The [bounded root-count argument](endpoint.md) gives a stronger rate in its range.

The key is a quantitative refinement of [the sparse quotient lemma](bounds/sparse-ratio.md). A single well-chosen row of an integer minor captures a substantial amount of coefficient energy at a time.

## 1. Statement for integer power series

Let $P$ be a nonzero formal series with integer coefficients. Suppose $A,B$ are analytic in the disk, $A=PB$ formally, both have coefficient $\ell^2$ norm at most one, and $|B(0)|\ge\delta>0$. Put
$$
L=1+\log(1/\delta),\quad \epsilon=(1+L)^{-1},\quad
J=\lfloor 8e^4\delta^{-4}\rfloor+1,\quad
D=\lceil 16(J+1)^2/\epsilon^2\rceil,\quad
s=(2D^J+1)^J.
$$
Then $P=V/U$ with $U,V$ nonzero integer polynomials of at most $s$ terms each. In particular
$$
\log s\ll \delta^{-8}(1+\log(1/\delta)).
\tag{2}
$$

For any finite list of integers $u_1,\ldots,u_k$ and a positive integer $R$, let
$$
C(R)=\left\{\sum_{i=1}^k n_i u_i:\ n_i\in\mathbb Z,\ |n_i|\le R\right\}.
$$
For $k\le J$, some $1\le l<D$ has
$$
|C((l+1)R)|\le(1+\epsilon)|C(l R)|.
\tag{3}
$$
Indeed $C(DR)$ is covered by at most $(2D+1)^k$ translates of $C(R)$ by division of each coefficient by $R$. Failure at every step would give a growth factor greater than $(1+\epsilon)^{D-1}$, impossible since $(D-1)\epsilon/2>J\log(2D+1)$. For the last inequality use $\log(2D+1)\le 2\sqrt D$ and $\sqrt D\ge4(J+1)/\epsilon$.

## 2. Add one generator per step

Start with $k=0$, $R=1$, and $C(R)=\{0\}$. Throughout define
$$
e_i=|[z^i]A|^2+|[z^i]B|^2\quad(i\ge0),\qquad e_i=0\quad(i<0).
$$
Their sum is at most two.

At step $k<J$ take $l$ from (3), and let $S=b+C(lR)$ be any nonnegative translate, $M=|S|$. Consider the $2M$ columns $z^j P,z^j$ for $j\in S$. Dependence over the rationals yields the desired identity by clearing denominators. Otherwise mark the first $2M$ rows that increase the rank. As in [Section 1 of the quotient lemma](bounds/sparse-ratio.md), the determinant on these rows is a nonzero integer. Multiplying all series by $B$ multiplies the determinant by $B(0)^{2M}$ since earlier rows are spanned by the earlier marked rows. Thus the product of the squared norms of the transformed rows is at least $\delta^{4M}$ by Hadamard.

The squared norm of the transformed row of index $t$ is exactly
$$
\sum_{j\in S}e_{t-j}\le 2.
$$
At most $(1+\epsilon)M$ of the marked indices are in $S+C(R)$ by (3). Consequently some marked $t$ outside this set has squared row norm at least
$$
\left(\frac{\delta^4}{2^{1+\epsilon}}\right)^{1/(1-\epsilon)}
\ge \frac{\delta^4}{4e^4}.
\tag{4}
$$
Indeed if all these rows were smaller, using $2$ for the remaining rows would contradict the product bound. The last inequality uses $1/(1-\epsilon)=1+1/L$ and $(1+\epsilon)/(1-\epsilon)=1+2/L$.

Adjoin $u_{k+1}=t-b$ to the list and replace $R$ by $lR$. The new box contains the old box as well as $t-S$, since the old box at radius $lR$ is symmetric. The set $t-S$ is disjoint from the old $C(R)$ by the choice of $t$. Thus (4) increases the captured energy by at least $\delta^4/(4e^4)$. To see the numerical bound in (4) explicitly, note that
$$
\delta^{4/L} 2^{-1-2/L}
=\tfrac12\exp(-4+(4-2\log 2)/L)\ge \tfrac12 e^{-4}.
$$
With this bound $J$ independent steps would exceed the total energy of two. Some step therefore gives dependence. Since $R\le D^k$ at step $k$ and $l<D$, the size $M$ never exceeds $s$. This proves (2). The bound on coefficient sizes from signed minors in the earlier lemma applies as well.

## 3. From boxes to the boundary logarithm

For the modified polynomial use [Section 2 of the sparse quotient argument](bounds/sparse-ratio.md). There we can take
$$
\delta=\exp(-1-\|g\|_1/2).
$$
By [Section 3 there](bounds/sparse-ratio.md), $V_0=\int g^2\ll s^3$ via the sparse polynomial sublevel estimate. By [the quantitative moment argument](moments.md),
$$
h\gg \frac1{(1+V_0)(1+\log(2+V_0))^6}.
$$
Hence $\log(1/h)\ll1+\log s\ll \exp(4\|g\|_1)(1+\|g\|_1)$ by (2). Taking logarithms proves (1).

The estimate gives no upper bound for the minimum of $\|g\|_1$ over cyclotomic modifications. Establishing such an upper bound uniformly for all small positive $h$ would suffice for the original problem.
