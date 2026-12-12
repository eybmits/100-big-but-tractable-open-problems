# An angular criterion, including a sign-change test

[Technical notebook](../notes.md)

Let $P$ be a nonzero integer polynomial of degree $d$ with $1<M(P)<2$. Remove powers of $X$ and choose overall sign so the constant term is one. The leading coefficient has modulus one. Write $h=\log M(P)$ and represent the roots with multiplicity as $\alpha_j=|\alpha_j|e^{2\pi i x_j}$. On $\mathbb R/\mathbb Z$, let $D$ be the mean-zero counting discrepancy with distributional derivative
$$
  D'=\sum_{j=1}^d\delta_{x_j}-d\,dt.
$$
Thus one subtracts the mean from the ordinary cumulative count minus $dt$, where $t$ is the argument in turns. The assertions below hold also after adding or subtracting the discrepancies of any cyclotomic factors.

**Criterion.** If the discrepancies are uniformly integrable in a family, its Mahler measures stay uniformly away from one on the side $M>1$. This includes any uniform $L^p$ bound with $p>1$.

## The proof for bounded $L^2$

The centered logarithm is
$$
 g(t)=\log|P(e^{2\pi it})|-h
     =\sum_j \log|1-r_j e^{2\pi i(t-x_j)}|,
 \qquad r_j=\exp(-|\log|\alpha_j||).
$$
Replacing every $r_j$ by one gives $g_0$. Its mean is zero, and for $n>0$,
$$
 \widehat g_0(n)=-\frac1{2n}\sum_j e^{-2\pi i n x_j}
 =-\pi i\,\widehat D(n).
$$
Consequently $\|g_0\|_2=\pi\|D\|_2$. For $0<r<1$, the derivative in $r$ of $\log|1-r e^{2\pi it}|$ is $(1-\mathcal P_r(t))/(2r)$, where the Poisson kernel $\mathcal P_r$ is nonnegative with integral one. Its $L^1$ norm is therefore at most $1/r$. Integrating and using Fatou at $r=1$ gives
$$
 \|g-g_0\|_1\le\sum_j -\log r_j=2h.
$$
The [first-moment gap](../bounds/sparse-ratio.md) applies since $\|g\|_1\le \pi\|D\|_2+2h$. Cyclotomic corrections change $g_0$ and $g$ by the same amount, preserving this argument.

## The proof under uniform integrability

Suppose $h\to0^+$. In the [moment argument](../moments.md), write $B$ for the normalized Blaschke factor, $G=\log(P/B)$, $L=\log P$ as a formal series and $E=L-G$. Only the positive Fourier coefficients are needed. They satisfy
$$
 G_n=2\widehat g(n)=\widehat w(n),\qquad
 w=-2\pi iD+2(g-g_0),\qquad n\ge1.
$$
The functions $w$ are uniformly integrable, since the first term is by assumption and the second tends to zero in $L^1$.

For clarity, the following verifies the necessary modification of the argument. Write $P=\prod_m(1-z^m)^{-c_m}$ formally, with integral exponents. Put $n_k$ equal to the position of the $k$th nonzero exponent. They all exist because a finite product would have measure one. Assume inductively that the preceding $k-1$ nonzero exponents have bounded size. Then through index $n_k-1$ the coefficients $E_j$ are positive Fourier coefficients of
$$
 v(t)=-2\sum_{m<n_k} c_m\log|1-e^{2\pi i m t}|-w(t).
$$
This family is uniformly integrable, since there are only $k-1$ added logarithms with bounded coefficients and fixed $L^2$ norm. For $n\le n_k$, the identity
$$
 E_n=B_n-\sum_{j=1}^{n-1}(j/n)E_j B_{n-j}
$$
expresses the sum as the $n$th Fourier coefficient of $v$ times the order-$(n-1)$ Fejér mean of $B-1$. That mean is uniformly bounded in supremum norm and tends to zero in $L^2$ uniformly in $n$, since $\|B-1\|_2^2=e^{2h}-1$. Thus $\max_{n\le n_k}|E_n|\to0$, by splitting $v$ at a large fixed threshold. This bounds $L_{n_k}=E_{n_k}+G_{n_k}$, completing the induction by $L_n=\sum_{m\mid n}(m/n)c_m$.

Uniform integrability of $w$ bounds all $G_n$ and the number of indices with $|G_n|\ge1/4$ by truncation and Parseval. The integer-prefix argument in Section 2 of the moment note now gives a bound for $k$ independent of the chosen $k$. Explicitly, on a fixed prefix through $n_k$, eventually $|E_n|<1/4$, so $|L_n|\le C$ with $C$ fixed, and $J=\{n\le n_k:|L_n|\ge1/2\}$ has bounded size. Every index $n\le n_k$ with $c_n\ne0$ is a least common multiple of a subset of
$$
  J\ \cup\ \{pj:j\in J,\ p\le2C\text{ prime}\}.
$$
Indeed, if $n\notin J$ and the proper divisors with nonzero $c_m$ have lcm less than $n$, all divide $n/p$ for some prime $p\mid n$. Then $L_n=c_n+L_{n/p}/p$ forces $|L_{n/p}|>p/2$. In the other case use induction on the proper divisors, admitting the empty lcm as one. This proves the claimed bound on $k$, a contradiction.

## A sign-change consequence

Let $P$ be reciprocal of degree $d$. List its nonzero values on the $d$th roots in cyclic order, ignoring the zeros. If their signs change at most $K$ times, there is a uniform gap for this family. This covers either sign occurring arbitrarily often.

To see this, write $f(\theta)=e^{-id\theta/2}P(e^{i\theta})$, real by reciprocity. Consecutive nonzero grid samples at positions $j,j+\ell$, extending the indices through the wrap, have $\ell-1$ intermediate grid zeros. If the two original samples have the same sign, the endpoint signs of $f$ have ratio $(-1)^\ell$. The number of roots in this open interval counted with multiplicity has the same parity as $\ell$, since the real analytic function changes sign precisely at zeros of odd multiplicity. There are therefore at least $\ell$ roots there. After assigning one root to each interior grid zero, the extra root can be matched to the left endpoint. When the original signs differ, assign only the interior zeros.

Equivalently, all grid zeros have already received a matched root, each same-sign interval relocates one additional root from its left endpoint to somewhere in the interval, and at most $K$ endpoints and roots are left unmatched. The intervals have disjoint interiors. Relative to the uniform grid, the count on any arc can thus change by at most $K+2$, as only intervals at the two arc boundaries can alter the matched count. The centered discrepancy is bounded in supremum norm by a constant depending on $K$. If all samples vanish, $P$ is a scalar multiple of $X^d-1$ and causes no near-one exception. This proves the consequence.
