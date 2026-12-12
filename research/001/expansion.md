# A uniformity test for periodic representations

[Technical notebook](notes.md) · [Exact certificate](expansion.py)

One proposed route to Lehmer's problem uses the real base expansion of one and zeros of its truncations. We tested the uniformity needed to conjugate a small remainder. The following example concerns a **proof technique**. The limiting Salem number here exceeds Lehmer's number. This gives no counterexample to Lehmer's conjecture or to a statement restricted to smaller measures.

## What needs to be uniform?

In [Verger-Gaugry, proof of Proposition 5.29, case (ii-2), pp. 67–68](https://arxiv.org/pdf/1911.10590#page=67), an eventually periodic signed representation replaces a potentially nonperiodic greedy one. In order for the estimate in (5.4.32) to vanish, the alphabet size and the index of the first nonzero digit must be controlled **together** as the base varies. An identity of values at a particular algebraic number need not be a polynomial identity. Two separate upper bounds for the coefficient heights of the expressions in (5.4.29) do not by themselves give the asserted upper bound on the alphabet. With signed digits, cancellation also allows very small values without a late first digit.

We checked the related [Dutykh and Verger-Gaugry, Theorem 1.4](https://arxiv.org/pdf/2012.15135#page=3). Its part (iii) explicitly allows a constant depending on the base and alphabet. A constant that can depend on the varying base does not supply a uniform lower bound on the starting index. Here is a concrete obstruction even with a fixed reciprocal target, fixed polynomial and actual truncations of its greedy expansion. It shows why extra hypotheses on the target would have to enter such an inference.

## 1. A fixed Salem base

Let
$$
P(X)=X^{12}-X^{11}+X^{10}-X^9-X^6-X^3+X^2-X+1 .
$$
It is the minimal polynomial of a Salem number $\beta\in(31/25,5/4)$. Here are details, all checked by [expansion.py](expansion.py) using Python integers and fractions. The trace polynomial is
$$
T(t)=t^6-t^5-5t^4+4t^3+5t^2-2t-1,\qquad P(X)=X^6T(X+1/X).
$$
It is irreducible modulo two by trial division through degree three. Its signs at the points given by $(-40,-37,-17,-6,14,28,40,41)/20$ are $+,-,+,-,+,-,-,+$, so it has five roots in $(-2,2)$ and one above two. Its degree-six field is totally real. The discriminant $t^2-4$ of the quadratic for $X$ is negative under some real embeddings, hence is not a square in that field. This proves irreducibility of $P$. The signs of $P$ at $31/25$ and $5/4$ give the claimed bracket.

Put
$$
D(X)=(X^{20}+1)(X^{12}+1),\qquad
F(X)=(X-1)(X^{47}-1)-X^8D(X).
$$
We have $P\mid F$ by exact division. Dividing $F(\beta)=0$ by $\beta(\beta^{47}-1)$ gives
$$
1=\beta^{-1}+\sum_{j\ge0}
\sum_{k\in\{8,20,28,40\}}\beta^{-k-47j}.
\tag{1}
$$
This is the greedy expansion. In the tail after the first digit all gaps between ones are at least eight, so every normalized remainder after at least one step is at most $\beta^{-1}/(1-\beta^{-8})<1$. This bound already holds at $31/25$. Multiplying a remainder by the base therefore recovers the next prescribed digit by taking the integer part. The right side in (1), as a function of the base greater than one, is strictly decreasing with strictly negative derivative. Thus $\beta$ is a simple root of $F$.

There is also a simple root $\xi$ of $F$ in the closed disk of radius $1/1000$ about $(899+642i)/1000$. This disk lies outside the unit circle and $P$ has no root in it. The script translates $F/P$ to this center. On the bounding circle the linear Taylor term strictly dominates the sum of all other terms. For $P$ the constant term dominates. The test uses the maximum of the two absolute coordinates as a lower bound for each complex modulus and their sum as an upper bound. Rouché's theorem gives the assertions.

## 2. Conjugates of the truncated bases

Retain the first $j$ full blocks of the sum in (1), with $j\ge1$. There is a unique real base $\gamma_j>1$ giving value one for this finite sum. These bases increase strictly to $\beta$, by monotonicity and convergence at each fixed base greater than one. In particular they exceed $31/25$ eventually, so the same remainder bound proves greediness. Clearing powers gives a monic polynomial with digits in $\{0,1\}$ subtracted from the leading monomial. Removing the trailing factor $X^8$ gives a polynomial $Q_j$ satisfying
$$
(X^{47}-1) Q_j(X)=X^{47j-8}F(X)+D(X).
\tag{2}
$$
In particular $\gamma_j$ is an algebraic integer.

For all sufficiently large $j$, the right side of (2) has just one noncyclotomic irreducible factor, by [Sawin, Shusterman and Stoll, Theorem 1.2 and Corollary 1.3](https://arxiv.org/pdf/1803.10811#page=2). To check the hypotheses in their notation, take $c(X)=X^{48}F(1/X)$, $d(X)=D(X)$ and $N=47j+40$. Both constant terms are nonzero and the degrees differ. The polynomials $F,D$ are coprime since $D$ is nonzero at 1 and at all primitive 47th roots, by its degree and the irreducibility of $\Phi_{47}$. The pair is non-Capellian because $-d(X)/c(1/X)$ has a simple pole at $\beta$, which also precludes the fourth-power exception.

Near $\xi$, dividing (2) by $X^{47j-8}$ gives locally uniform convergence to $F$. Rouché's theorem gives a root $\xi_j\to\xi$. Thus $\xi_j$ and $\gamma_j$ are conjugate for all sufficiently large $j$. Their common minimal polynomial has no unit-circle root. Otherwise it would be reciprocal and $\xi_j^{-1}$ would also be a root of (2), impossible since the right side there converges at $\xi_j^{-1}$ to $D(\xi^{-1})\ne0$.

## 3. Small values with no uniformly delayed representations

We have $0\ne P(\gamma_j)\to0$ and $0\ne P(\gamma_j^{-1})\to0$. For either choice of sign, consider an eventually periodic representation with integer digits
$$
P(\gamma_j^{\pm1})=\sum_{k\ge u_j}a_{j,k}\gamma_j^{-k},
\qquad |a_{j,k}|\le m_j .
$$
Eventual periodicity expresses the sum as a rational function. Conjugating to $\xi_j$ is therefore valid. Since $|\xi_j|>1$ eventually,
$$
0<|P(\xi^{\pm1})|=\lim_{j\to\infty}|P(\xi_j^{\pm1})|,
\qquad
|P(\xi_j^{\pm1})|\le \frac{m_j|\xi_j|^{-u_j}}{1-|\xi_j|^{-1}} .
$$
Consequently a uniform digit bound makes $u_j\to+\infty$ impossible. In fact if the starting indices tend to infinity the digit bound must grow at least exponentially in them. The same holds for the negatives of these polynomial values.

Thus small real values, bounded polynomial height, greedy truncations, reciprocity of the target and absence of circle conjugates for the approximating bases do not suffice for the needed simultaneous control. A separate argument using the particular small-measure or location hypotheses in the proposed application remains necessary. We do not count that route as a verified solution.
