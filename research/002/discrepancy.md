[Technical notebook](notes.md) · [The sharp finite example and both layer formulas](filtered.md)

# Unbounded ratios in the filtered comparison

The counterexample at $31$ is the first possible reversal of the filtered inequality in [Jiang, Conjecture 9.5, version 1](https://arxiv.org/pdf/2609.09204v1#page=28). The preprint was [withdrawn](https://arxiv.org/abs/2609.09204). We now prove an unconditional result on the size of the discrepancy in **each** allowed class modulo eight. This argument leaves the comparison of the two **total** counts open.

For a prime $p>5$ count unordered solutions of $4/p=1/x+1/y+1/z$.

* $N_{\rm I}(K;p)$ counts those with just one multiple of $p$ and with $4x-p\le K$ for the smaller of the two other denominators $x$.
* $N_{\rm II}(K;p)$ counts those with exactly two multiples of $p$ and with $4Y-1\le K$ for the smaller multiple $pY$.

**Theorem.** For each $b\in\{3,5,7\}$ and all sufficiently large $X$ there is an integer $K\le 2(\log X)^{20200}$ such that at least $X^{0.97}$ primes $p\in(X/2,X]$, $p\equiv b\bmod8$, satisfy
$$
 \frac{N_{\rm II}(K;p)}{N_{\rm I}(K;p)}
 \gg \frac{\log X}{(\log\log X)^2}.
 \tag{1}
$$
In particular the ratio is unbounded without a hypothesis on simultaneous primes. The stronger prescription of individual layers with bounded Type I count in the [conditional construction](filtered.md) still uses Dickson's conjecture.

The idea is to force one Type II solution at each product of a fixed odd number of selected primes. The only Type I contribution that could match this count comes from the divisors of one linear form. The last layer of products is excluded for that contribution by the residue at two. All estimates below allow constants depending on the fixed numerical parameters.

## 1. A progression with many prescribed divisors

Put
$$
 k=\begin{cases}2&b=5,\\4& b=3,7,\end{cases}
 \quad L=\log X,\quad Z=L^{200},\quad t=101,\quad
 r=\left\lfloor\frac{L}{20000\log L}\right\rfloor,\quad
 K=\left\lfloor\frac32 Z^t\right\rfloor.
$$
We choose $r$ distinct primes in $(Z,1.001Z]$, all $-1\bmod16$, and denote their product by $M$. Then $Z^t<(1.001Z)^t<K$ for large $X$, $M=X^{1/100+o(1)}$, and $M/\varphi(M)=1+o(1)$. We can arrange both properties below.

1. The set $\mathcal P$ of primes in $(X/2,X]$ with
   $p\equiv b\bmod8,\ p\equiv-k\bmod M$ has cardinality $\gg X/(ML)$.
2. For every odd $1\le c\le K$,
   $$
   \omega((c,M))+\omega((c-k,M))\le t.                         \tag{2}
   $$
   Parentheses denote positive gcds, and $\omega$ counts distinct prime factors.

For the first condition use [Alford–Granville–Pomerance, Theorem 2.1](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf), with $x=X$, relative error $1/10$, $A=3$ and $\delta=1/20$, as in [the prime moment argument](moments.md). Both endpoints $X/2,X$ allow modulus $8M<X^{1/20}$. From the pool of primes remove one prime factor of each of the bounded number of exceptional divisors that could divide $8M$. This is possible since every exceptional divisor exceeds $\log X$. For any selection from the remaining pool the two endpoint estimates for the logarithmically weighted prime count in the indicated unit class give property 1 by subtraction.

The remaining pool has size $\gg Z/\log Z$ by the prime number theorem in fixed progressions. Choose a uniformly random $r$-element subset. Each odd $c$ has $c(c-k)\ne0$ with at most $2t+2$ prime factors exceeding $Z$. No selected prime can divide both factors. The union bound for failure of (2) is therefore
$$
 \ll K(r\log Z/Z)^{t+1}\ll L^{101\cdot200+102(1-200)}=o(1).
$$
Fix a successful selection.

For each product $c$ of exactly $t$ selected primes one has $c\le K$ and $c\equiv-1\bmod16$. Write $Y=(c+1)/4$. Then $d=Y/k$ is integral, $d\mid Y^2$, and $pd\equiv-Y\bmod c$. As $p>K^2$, [formula (II)](filtered.md) gives a Type II solution at this layer. Thus
$$
 N_{\rm II}(K;p)\ge\binom rt\gg r^t \qquad(p\in\mathcal P).
 \tag{3}
$$
Also $N_{\rm I}(K;p)>0$ at $c=1$ for $b=3,7$ and at $c=3$ for $b=5$ by [formula (I)](filtered.md), taking $d=2$ in the latter case.

## 2. The Type I variables

The two counting formulas in [the finite proof](filtered.md) were stated there up to 31. Their derivations apply unchanged for every $c\le K$ here, since $p>K^2$. We prove
$$
 \sum_{p\in\mathcal P}N_{\rm I}(K;p)
 \ll \frac{X}{ML}\, r^{t-1}\log L.                             \tag{4}
$$
By (I), each occurrence at $c$ comes from $x=(p+c)/4$ and a divisor $d\mid x^2$ with $4d\equiv-1\bmod c$. Write $d/x=u/v$ in lowest terms, so $uv\mid x$. Equivalently
$$
 x=uvw,\quad d=u^2w,\quad (u,v)=1,\quad
 p=4uvw-c,\qquad c\mid4u^2w+1.                               \tag{5}
$$
The variables are units modulo $c$ since $(x,c)=1$. Set
$$
 G=(c,M),\qquad A=(c-k,M).
$$
In particular $G\mid ku-v$ by (5) and $p\equiv-k\bmod G$.

First dispose of $ku=v$. Then $u=1,v=k$, so $c\mid4w+1$ and $p=4kw-c$. Hence
$$
 c\mid p+k,\qquad c\equiv-p\bmod 4k.
$$
If $\omega(G)=t$ then $G>Z^t$, so $c=G$ and $c\equiv-1\bmod16$. This would require $p\equiv1\bmod 4k$, impossible. For each of the remaining $O(r^{t-1})$ choices of $G$, put $c=Gh$. Here $h$ can share prime factors with $G$. The condition $p\equiv-k\bmod c$ together with the original progression determines a unit class modulo $8Mh$, since $\operatorname{lcm}(c,M)=Mh$. The [Brun–Titchmarsh inequality, as used in Elsholtz–Tao, Appendix A](https://arxiv.org/pdf/1107.1010) gives
$$
 \ll \frac{X}{ML\varphi(h)}
$$
primes, as $8Mh<X^{1/10}$ and $\varphi(Mh)\ge\varphi(M)\varphi(h)$. For given $p,c$ there is at most one such solution. Summing uses $\sum_{h\le K}1/\varphi(h)\ll\log(2K)\ll\log L$, which follows by expanding $h/\varphi(h)=\sum_{d\mid h}\mu^2(d)/\varphi(d)$ and using the convergent Euler product for $\sum_d1/(d\varphi(d))$. This proves (4) for that part.

For all remaining solutions we count **integers** in place of primes, retaining $p\equiv-k\bmod M$ and $ku\ne v$. At least one of $u,v,w$ exceeds $X^{1/4}$, by $x>X/8$. Use each such variable as the long variable in turn, allowing overcount. Let $s_1,s_2$ be the other two, and
$$
 A_0=(s_1s_2,M)\mid A.
$$
The long variable belongs to a unique class modulo $M/A_0$ by (5). For $u$ or $w$ long we have also at most $\tau(c)$ classes modulo $c$ by $4u^2w\equiv-1\bmod c$. Indeed at odd prime powers there are at most two square roots of a unit. The moduli have gcd $G$, including when $c$ contains higher powers. Thus the number of possibilities for fixed $s_1,s_2,c$ is at most a constant times
$$
 \frac X M\frac{A_0}{s_1s_2}
 \begin{cases}
   G\tau(c)/c & u\text{ or }w\text{ long},\\
   1          & v\text{ long}.
 \end{cases}                                                   \tag{6}
$$
There is no rounding loss since $X/(s_1s_2)>X^{1/4}$ in any contributing case and the period is at most $MK<X^{1/10}$.

We use two elementary observations. For a fixed $A_0$ we may assign each prime factor to one of $s_1,s_2$ divisible by it. Write $s_i=D_i s_i'$ with $D_1D_2=A_0$. There are at most $2^t$ assignments and $A_0/(s_1s_2)=1/(s_1's_2')$. Secondly, for one residue modulo $q$ the harmonic sum over $R\le n\le X$ in that class is
$$
 \ll R^{-1}+L/q\quad(R\ge1)
 \tag{7}
$$
by separating the first term. Uniformly for $c\le K$ and for any positive integer bounded by a fixed power of $K$, the divisor function is $L^{o(1)}$.


## 3. Long $u$ or $w$

If $\omega(G)\le t-8$, the first line of (6) suffices. For each fixed $c$ the possible $A_0$ and assignments number $O(1)$ by (2). Sum $1/(s_1's_2')$ up to $X$ in both variables, at cost $O(L^2)$. Sum $G/c$ over the multiples of each $G$ at cost $O(\log K)$. This gives at most
$$
 \frac X M\, r^{t-8} L^{2+o(1)}
$$
up to a constant, smaller than (4).

Otherwise $G>Z^{93}$ and $A_0\le A\le 2Z^8$ by (2) and the upper bound on the selected primes. For $w$ long we have $0\ne ku-v\equiv0\bmod G$. One of $u,v$ is at least $G/k$. For $u$ long the same congruence and $G\mid4u^2w+1$ give
$$
 G\mid 4v^2w+k^2.
$$
Thus one of $v,w$ is at least a constant times $G^{1/3}$. In either case one of the corresponding primed variables is at least $Z^{22}$ for large $X$, even after removing $D_i\le 2Z^8$. Fix the other variable. The large one lies in at most $\tau(G)$ classes modulo $G$, since $D_i$ are units there, and in the quadratic case all unknowns are units there. Use (7) for this variable and a harmonic sum for the other. The total from (6) after summing over the $O(r^t)$ possible $G$ and their multiples $c$ is
$$
 \ll \frac X M\, r^t L^{1+o(1)}\left(Z^{-22}+L/Z^{93}\right),
$$
also sufficient.

## 4. Long $v$

Fix $A_0=(uw,M)$, assign its prime factors as above and put
$$
 u=Uu',\qquad w=Ww',\qquad UW=A_0 .
$$
Here we sum over $A_0$ **before** choosing $c$. The restrictions we retain are
$$
 c\equiv k\bmod A_0,\qquad c\mid4U^2W u'^2w'+1.                \tag{8}
$$

For $\omega(A_0)\le t-8$ there are $O(r^{t-8})$ choices. For each choice and assignment the sum of $1/(u'w')$ over $u',w'\le X$ and admissible $c$ is $\ll L^{2+o(1)}$. Indeed if $u',w'\le K$, the integer on the right of (8) is polynomially bounded in $K$ because $A_0\le |c-k|\le K$. It has $L^{o(1)}$ divisors. If at least one of $u',w'$ exceeds $K$, fix $c$ and the other variable. By (8) the larger variable belongs to at most $\tau(c)$ classes modulo $c$. The coefficients to invert are units whenever there is a solution. Formula (7) gives a bound
$$
 \ll L\sum_{c\le K}\tau(c)(K^{-1}+L/c)\ll L^{2+o(1)}.
$$
The second line of (6) now gives the same sufficient bound as in the first case of §3.

Finally let $\omega(A_0)>t-8$, so $A_0>Z^{93}$ and $c=A_0h+k$ with $1\le h\le2Z^8$. Here $h$ is positive since $c$ is odd and $k$ is even. We claim
$$
 u'^2w'\gg A_0.                                                \tag{9}
$$
In fact put $f=(4U^2W u'^2w'+1)/c$. As $kf\equiv1\bmod A_0$ and $k\ge2$, we have $f\ge A_0/k$. When $U<2h$, this gives
$$
 4U A_0 u'^2w'+1=cf\ge A_0^2h/k,
$$
which proves (9). When $U\ge2h$, multiply (8)'s divisibility by $Wh^2$ to obtain
$$
 c\mid4k^2 u'^2w'+Wh^2.
$$
This integer is positive and $Wh^2\le A_0h/2<c/2$, proving (9) in this case too.

Hence at least one primed variable exceeds $Z^{30}$. For each of the $O(r^t)$ choices of $A_0$ and the $O(Z^8)$ choices of $h$, apply (7) to that variable modulo $c$ as before. The second line of (6) now gives
$$
 \ll \frac X M\, r^t Z^8 L^{1+o(1)}(Z^{-30}+L/Z^{93}).
$$
This finishes (4).

By (4) and property 1, at least half the primes in $\mathcal P$ have $N_{\rm I}(K;p)\ll r^{t-1}\log L$. Combining with (3) proves (1), including the cardinality claim. The proof uses a specific cutoff. Increasing it brings in additional Type I layers for which the estimate (4) need not hold.
