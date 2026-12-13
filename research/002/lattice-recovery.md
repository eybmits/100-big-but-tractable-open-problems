[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Finding the short-interval relation by lattice reduction

We use the notation and numbering of the [eight-column determinant argument](determinant.md). The count bounds also bound the expected bit complexity of listing the representations exactly, assuming inputs reduced in (1) and (2) as there and $m\le kn$ for each number of terms $k$. Larger numerators can be rejected immediately. Randomness is needed only for factoring integers, as in §4 of the [square-root algorithm](pointwise.md).

## 1. Constructing a relation without knowing any solutions

Fix $a$ and the box parameters of §2 of the determinant argument. Write
$$
 \mathbf x=(1,i,i^2,i^3,i^4,j,ij,i^2j).
$$
For an interval of length $D$, take $i_0$ to be the first integer in it with $L\le i_0+\alpha<2L$, skipping the interval if there is none. Apply the column operations of that section symbolically, writing the transformed row as $\mathbf x E$. This gives a known rational matrix $E$ with determinant one. Define the diagonal matrix
$$
 W_0=\operatorname{diag}
 (1,D,D^2,D^3,D^4,\lambda D^5+\delta D^2/L^2,2\delta L,2D\delta L).
$$
Then $\|\mathbf x E W_0^{-1}\|_\infty\le1$ for every solution in the interval. Indeed the exact quartic remainder is $-\Lambda L v^5/(X^5(v+X))$, bounded by $\lambda D^5$ since $X,v+X\ge L$.

Use the largest dyadic $D\le\Gamma$ for which
$$
 \det W_0=4\lambda(\delta L)^2 D^{16}+4\delta^3D^{13}\le2^{-40}.
$$
By the estimates following (10), this takes only a bounded number of halvings from the largest dyadic at most $\Gamma$, and $D\asymp\Gamma$.

Apply [Lenstra, Lenstra and Lovász, (1.9) and Proposition (1.26)](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=3) to the rank-eight lattice $W_0 E^{-1}\mathbb Z^8$, clearing a common denominator and removing that scale after reduction. The algorithm finds a vector
$$
 \mathbf v=W_0 E^{-1}\mathbf z,\qquad
 \mathbf z\in\mathbb Z^8\setminus\{0\},\qquad
 \|\mathbf v\|_2\le2^{7/4}(\det W_0)^{1/8}.
$$
It follows that for each solution
$$
 |\mathbf x\mathbf z|
 \le\|\mathbf x E W_0^{-1}\|_\infty\|\mathbf v\|_1
 \le\sqrt8\,2^{7/4}2^{-5}<1 .
$$
Thus the integer $\mathbf x\mathbf z$ vanishes. This constructs the required relation uniformly for the whole interval.

All entries of $E,W_0$ and their inverses are rational with numerators and denominators polynomially bounded in $2n$. Indeed the parameters $\alpha,\beta,L,\Lambda,\lambda,\delta$ are rational by definition, all matrix dimensions are fixed, and all dyadic endpoints and their reciprocals are polynomially bounded. Comparisons involving $\Gamma,Z,P$ reduce to integer comparisons by raising to a fixed power. Consequently the lattice reduction costs $(\log(2n))^{O(1)}$ bit operations. Also $\mathbf z=E W_0^{-1}\mathbf v$ has polynomially bounded entries. The divisor recovery in §3 of the determinant argument now lists a superset of all solutions in the interval. Check each candidate in the original equation and retain those meeting every restriction.

## 2. Accounting for empty boxes and lifting the algorithm

The denominator bounds in the square-root algorithm make all parameters polynomially bounded. Use the same enumeration of coefficient divisors, dyadic scales and elementary factorizations. In (5) fixed $f$ or fixed $\ell$ ranges over a single class modulo $mR$ or $mT$, respectively, so the three bounds there are constructive. Use the square-root algorithm when $m\le Z^{15}$. Otherwise skip all boxes unless
$$
 A/(8m)\le UWH\le3A/m,\qquad
 BW/(4V)\le F\le4BW/V.
$$
These are necessary by $A\le macd\le3A$ and $Bc\le bf\le2Bc$. Thus (6) holds in all retained boxes, whether occupied or empty. When $P<Z^{15/2}$ or one of $I,UH,K$ is below $P/Z$, use the smallest bound from (5). In the other boxes (7) and (9) now hold for all $a$ in range, using only the two displayed tests, the parameter sizes and the restrictions in the determinant argument. Loop over all $a$ satisfying $(a,AB)=1$, so $(ma,RS)=1$. For each such $a$ the number of intervals is
$$
 O(1+L/D)=O(L/\Gamma)
$$
by (9). The same summation as in §3 gives the cost in (1).

In §4 loop over the possible first denominators, run the indicated algorithms for the remaining terms, and check the ordering. The loop costs are covered by the first terms of (2) and (3), and fractions exceeding the number of terms left are rejected immediately. Sorting the outputs and removing duplicates costs at most an additional logarithmic factor. The same procedure gives the fixed-$k$ bounds for listing solutions when $k\ge6$ by the usual summation over the first denominator. As always these time estimates include a factor $n^\varepsilon$, which absorbs the expected cost of factoring polynomially bounded integers. $\square$
