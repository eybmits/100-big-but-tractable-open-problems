# An obstruction for widely separated groups of coefficients

[Technical notebook](../notes.md)

Let $m$ denote logarithmic Mahler measure. All circle integrals use probability Haar measure. Assume
$$
 F(x,y)=\sum_{j=0}^{k-1} A_j(x)y^{e_j},\qquad
 A_j\in\mathbb Z[x]\setminus\{0\},\quad
 0\le e_0<\cdots<e_{k-1},\quad k\ge2,
$$
with $\deg A_j\le d$, $d\ge1$, and $\gcd(A_0,\ldots,A_{k-1})=1$ in $\mathbb Q[x]$. The $e_j$ need not be consecutive. The gcd condition excludes concealing an arbitrary univariate polynomial in the common factor. Common factors of measure one can be removed in advance.

Put $B_j=\binom{k-1}{j}$, $B=\max B_j$, $K=4\binom{2k-2}{k-1}$, $b=1/(32B^2)$. The following results are derived here without a claim of priority.

* If $m(F)<b$, then $F$ has fewer than $K$ terms.
* Put $s=\#\operatorname{supp}F\le k(d+1)$, $T=(s-1)\log(24s^2/b)$. If $N>d$ and $N\ge8d(T+\log s)/b$, then $P(x)=F(x,x^N)$ satisfies either $m(P)=0$ or
$$
 m(P)\ge \min(b/2,\delta_K)>0,
$$
where $\delta_K$ is any lower bound for positive logarithmic Mahler measures of integer polynomials with at most $K$ terms. Existence follows from [Dobrowolski and Smyth, Theorem 2](https://arxiv.org/pdf/1606.04376). For fixed $k$ the displayed condition follows from $N\ge C_k d^2\log(2d)$.

## Small measure forces few terms in two variables

For each $j$ remove any initial power $x^{v_j}$ from $A_j$, calling the result $a_j$. This preserves the moduli on the circle. Define there
$$
 R(x)=\max_j |a_j(x)|/B_j.
$$
It is positive and continuous by the gcd condition. By [Akhtari and Vaaler, Theorem 1.1](https://arxiv.org/pdf/1810.12413), applied as a polynomial in $y$,
$R(x)\le M_y(F(x,y))$ almost everywhere. Also $R\ge |a_0|$. By Jensen's formula and Fubini,
$$
 0\le \log|a_0(0)|\le m(a_0)\le h:=\int\log R\le m(F)<b<\log 2.
$$
Change overall sign if necessary so $a_0(0)=1$. On the open disk form
$$
 O(z)=\exp\int_{|u|=1}\frac{u+z}{u-z}\log R(u)\,du.
$$
Here $du$ denotes probability Haar measure. Then $O(0)=e^h$, $O$ is zero-free, and $|O(ru)|\to R(u)$ uniformly as $r\uparrow1$ by the Poisson formula for continuous functions. The maximum principle gives $\|a_j/O\|_\infty\le B_j$. For $f=a_0/O$ this implies by Parseval
$$
 \|f-1\|_{H^2}^2\le2(1-e^{-h})\le2m(F).
$$
The formal series $q_j=a_j/a_0$ has integer coefficients since $a_0(0)=1$. The identity $fq_j=a_j/O$ holds in formal Taylor series even if $q_j$ has poles in the disk.

Suppose $q_j$ has at least $t=4B_j^2$ nonzero terms, with first $t$ indices $n_1<\cdots<n_t$ and coefficients $c_1,\ldots,c_t$. The corresponding coefficients of $fq_j$ are the vector $Lc$ where $L_{pq}=[z^{n_p-n_q}]f$, negative indices giving zero. Each row of $L-I$ has squared norm at most $\|f-1\|_{H^2}^2$, so its operator norm is bounded by its Frobenius norm $\le\sqrt{2t m(F)}<1/2$. Thus
$$
 B_j\ge\|a_j/O\|_{H^2}\ge\|Lc\|_2>\tfrac12\|c\|_2\ge\tfrac12\sqrt t=B_j,
$$
a contradiction. Hence $q_j$ is a polynomial with fewer than $4B_j^2$ terms. Since $a_0$ divides all $a_j$, the gcd condition makes $a_0=1$. Summing the term bounds and using Vandermonde's identity proves the first assertion.

## Specializing the two variables

For coefficient height $H=\max|[x^a y^e]F|$, set
$g(x,y)=\max\{-T,\log(|F(x,y)|/H)\}$ on the torus. This function takes values in $[-T,\log s]$. For fixed $y$, $x\mapsto |F(x,y)|^2$ on the unit circle is a trigonometric polynomial of order at most $d$. Its derivative is identically zero or has at most $2d$ zeros per period. Consequently the total variation of $g(\cdot,y)$ is at most $2d(T+\log s)$, because clipping a monotone function preserves monotonicity.

Conditioning on $y=x^N$ yields the equally weighted average over the $N$ roots of each $y$. On each of the $N$ equal arcs beginning at a grid point the discrepancy between the endpoint and the arc average is bounded by the variation on that arc. Hence
$$
 \int g(x,x^N)\,dx\ge \iint g(x,y)\,dx\,dy-2d(T+\log s)/N
 \ge m(F)-\log H-2d(T+\log s)/N.
$$
Since $N>d$, the terms of $P$ do not collide, so it has $s$ terms and height $H$. By [Dobrowolski, A Note on Lawton's Theorem, Theorem 1.1](https://doi.org/10.4153/CMB-2016-066-x),
$$
 \mu\{|P|/H\le e^{-u}\}\le 6(s-1)e^{-u/(s-1)}
$$
for $u>0$. Integrating from $T$ to infinity bounds the clipping loss on the left by $6s^2 e^{-T/(s-1)}$. We conclude
$$
 m(P)\ge m(F)-\frac{2d(T+\log s)}N-6s^2e^{-T/(s-1)}.
$$
The two error terms are at most $b/4$ each. If $m(P)<b/2$, then $m(F)<b$, so $P$ has fewer than $K$ terms. The sparse gap gives the result.

The bound applies to groups of growing width and arbitrary internal coefficients. The gap hypothesis cannot be omitted from this argument. For $F(x,y)=1+x-y$, $F(x,x)=1$, while $m(F)>0$ by integrating $\log^+|1+x|$. This collision is excluded by $N>d$. Even without collisions the specialization $F=1+x+y$, $N=2$, has $m(1+x+x^2)=0$ while $m(F)>0$.
