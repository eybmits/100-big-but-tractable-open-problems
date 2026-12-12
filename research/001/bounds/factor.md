# A gap for large factors of polynomials with a dominant coefficient

[Technical notebook](../notes.md)

Let $P$ be a primitive irreducible integer polynomial of degree $d$ other than $X$ or a cyclotomic polynomial, up to sign. Write $h=\log M(P)$. Suppose $V\in\mathbb C[X]$ is nonzero, of degree $N$, with $P\mid V$. Define
$$
\gamma(V)=\frac{\max_i |v_i|}{\sum_i |v_i|},\qquad V=\sum_i v_i X^i.
$$
Then, with an absolute constant,
$$
h\gg \frac dN\,\gamma(V)^2 .
\tag{1}
$$
In particular, a factor accounting for at least a fraction $\eta>0$ of the degree of a $k$-term polynomial has $h\gg\eta/k^2$, independently of the size of the coefficients or any arithmetic conditions on the cofactor. This is a consequence of quantitative equidistribution and a relative height bound.

## 1. Reduction to polynomials with no rotational symmetry

If $h\ge\log 2$, (1) holds at once. Otherwise the leading and constant coefficients of $P$ have modulus one. Choose the sign so that $P$ is monic. Write $P=P_0(X^r)$ with maximal $r$. Then $P_0$ is irreducible, has degree $d/r$ and has the same Mahler measure. Write $V=\sum_{i=0}^{r-1} X^i V_i(X^r)$. Every $V_i$ is divisible by $P_0$ by applying the same decomposition to $V/P$. The component containing a coefficient of maximal modulus satisfies $\gamma(V_i)\ge\gamma(V)$ and $\deg V_i\le N/r$. It therefore suffices to prove (1) with $r=1$.

## 2. Angular means up to the degree of the multiple

Let $\alpha_1,\ldots,\alpha_d$ be the conjugates of $\alpha=\alpha_1$, a root of $P$, and let $w_j=\alpha_j/|\alpha_j|$. Put $T=Nh/d$. We may take $T<1$. We show uniformly for $1\le m\le N$ that
$$
\left|\frac1d\sum_j w_j^m\right|\ll\sqrt T .
\tag{2}
$$
Set $L=\mathbb Q(\mu_m)$, $D=[L(\alpha):L]$, $b=[\mathbb Q(\alpha^m):\mathbb Q]$. We have $D\le b$. Indeed, if two distinct $L$-conjugates of $\alpha$ have the same $m$th power, an automorphism over $L$ takes one, say $a$, to $\zeta a$ for an $m$th root of unity $\zeta\ne1$. Iteration gives all $\zeta^i a$, since $\zeta\in L$. Applying the rational Galois action shows that the entire root set of $P$ is stable under every rotation by a root of unity of order dividing $\operatorname{ord}(\zeta)$. Since $P(0)\ne0$, this implies $P\in\mathbb Z[X^{\operatorname{ord}(\zeta)}]$, contrary to the reduction.

By [Amoroso and Zannier, Theorem 1.1](https://www.numdam.org/item/ASNSP_2000_4_29_3_711_0.pdf), in the weak form with exponent $-3/2$, the absolute logarithmic Weil height $h/d$ is $\gg D^{-3/2}$ uniformly over the abelian fields $L$. Hence
$$
T\ge h\gg D^{-1/2},\qquad \frac{1+\log b}{b}\ll T.
$$

Let $F$ be the minimal polynomial of $\alpha^m$. It has degree $b$ and logarithmic Mahler measure $bmh/d\le bT$. For its roots $\beta_i$ put $u_i=\beta_i/\max(1,|\beta_i|)^2$. Retaining the first term of [the energy inequality (5)](energy.md) at $t=b/(1+b)$ gives
$$
\left|\frac{1}{b}\sum_i u_i\right|^2
\le 2\left(\frac{\log(1+b)}b+2T+\frac1{2b}\right)\ll T .
$$
Each $\beta_i$ occurs with the same multiplicity among the $\alpha_j^m$. The error in replacing $u_i$ by $\beta_i/|\beta_i|$ has mean at most $b^{-1}\sum_i|\log|\beta_i||=2mh/d\le 2T$ since $\alpha$ is a unit. This proves (2).

## 3. Testing the coefficient

For each $j$, subtract the zero $\max(1,|\alpha_j|)^{-N}V(\alpha_j)$ from $V(w_j)$. The multiplier on each $v_i w_j^i$ in the difference is between zero and $N|\log|\alpha_j||$. Thus
$$
\frac1d\sum_j |V(w_j)|\le 2T\sum_i |v_i| .
$$
For any index $a$ average $w_j^{-a} V(w_j)$ over $j$. By (2) all terms other than the constant $v_a$ contribute $O(\sqrt T\sum_i |v_i|)$ in total. Hence $\gamma(V)\ll\sqrt T$, proving (1).

## 4. A consequence for bounded boundary logarithms

Let $F$ be a nonzero integer polynomial of degree $n$ and suppose $\int\log^+|F|\le K$ on the circle with probability Haar measure. For **every** noncyclotomic irreducible factor $P$ of $F$ with nonzero constant term and degree $d$,
$$
\log M(P)\gg_K d/n .
$$
Indeed the outer function and [the sparse quotient lemma](sparse-ratio.md) give $F=V/U$ with at most $s=s(K)$ terms in each polynomial. In $FU=V$, split the exponents of $U$ into clusters at every gap larger than $n$. The products of $F$ with these clusters have disjoint support intervals. Retain one cluster, removing its common monomial from both sides. The resulting right side has at most $s$ terms and degree at most $sn$, and is divisible by $P$. Now apply (1).
