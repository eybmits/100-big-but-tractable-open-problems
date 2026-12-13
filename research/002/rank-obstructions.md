[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Arbitrarily many characters can be necessary to detect a failed Erdős–Straus shift

## Result

Fix $c\equiv3\bmod4$, and let $p>c$ be a prime congruent to $1\bmod24$. Consider either prescription
$$
 \frac4p=\frac1{K_c}+\frac{c}{pK_c},\quad K_c=\frac{p+c}{4},
 \qquad
 \frac4p=\frac1{pL_c}+\frac{c}{L_c},\quad L_c=\frac{cp+1}{4}.
$$
The question at that prescription is whether $c/N$ is the sum of two positive unit fractions, with $N=pK_c$ or $N=L_c$, respectively. Both $N$ are units modulo $c$.

In the group $G=(\mathbb Z/c\mathbb Z)^\times$ put
$$
 D(N)=\{d/N\bmod c:d\mid N^2,\ d>0\}
     =\Big\{\prod_{\ell\mid N,\ \ell\ {\rm prime}}\ell^{j_\ell}:
                  -v_\ell(N)\le j_\ell\le v_\ell(N)\Big\}.
$$
The binary equation fails precisely when $-1\notin D(N)$. Indeed $(cy-N)(cz-N)=N^2$ gives the criterion in both directions. For characters $\chi_1,\dots,\chi_s$ of $G$, consider the simultaneous test
$$
 \big(\chi_1(-1),\dots,\chi_s(-1)\big)
 \notin \big\{(\chi_1(u),\dots,\chi_s(u)):u\in D(N)\big\}.
 \tag{1}
$$
This suffices for failure. Characters have arbitrary orders and may be chosen after factoring $N$. A test with one character includes, for instance, the case of all prime factors lying in an odd quadratic kernel. Taking enough characters to separate the elements of $G$ gives the exact criterion.

**Theorem.** For every integer $r\ge2$ there are a fixed squarefree $c\equiv3\bmod4$ and a real number $\delta>0$ with the following property. For either prescription separately, every sufficiently large $X$ has
$$
 \gg_c \frac{X}{(\log X)^{2-\delta}}
$$
primes $p\in(X/2,X]$, $p\equiv1\bmod840c$, for which the binary equation fails and the **least** number of characters making (1) hold is exactly $r$. In fact $r$ characters of orders dividing six suffice. The same $c$ works for both prescriptions. The sets of primes need not coincide.

Thus no bounded number of simultaneous character coordinates, even of unrestricted orders, detects all failed shifts. The theorem concerns the specific image test (1). It does not restrict methods using the full collection of character values together, and it does not assert failure of $4/p$ to split at other denominators.

For background see [Dahan, Theorem 2.6 and Sections 3–4](https://arxiv.org/pdf/2608.24035) on divisor criteria and quadratic obstructions and [his second paper, Section 9](https://arxiv.org/pdf/2611.08717) on signed products and stabilizers. [Odd quadratic characters explain almost all failures of a prescribed Erdős–Straus denominator](https://hexagonmath.org/pdf/2612.00589v2) proves that a single odd quadratic character suffices for almost all failures of the first prescription for each fixed $c$. Its Corollary 1.3 constructs many different characters with large exclusive failure sets. Here the issue is how many coordinates must be tested jointly for the **same** prime. Our lower bound is for a smaller set among the failures.

## 1. A finite quotient requiring $r$ characters

Use additive notation in
$$
 A=C_2\times \mathbb F_3^r,\qquad h=|A|=2\cdot3^r,\qquad \tau=(1,0),
$$
where $C_j$ is a cyclic group of order $j$. For each standard basis vector $e_j$ take two elements of the form $(1,\pm e_j)$. Use each with an independent coefficient from $\{-1,0,1\}$. The resulting sums give exactly $A\setminus\{\tau\}$.

In fact on each axis the two elements can yield either nonzero coordinate with either parity in $C_2$. Use one nonzero coefficient for odd parity and two for even parity. A zero coordinate forces even parity. Thus only the vector with every coordinate zero and parity one is missing. Also the sum of the two elements on each axis, with both coefficients $1$, has second coordinate $0,e_j$ or $-e_j$ at will, by choosing the original signs.

The group $A$ cannot be a quotient of a finite subgroup of a product of fewer than $r$ cyclic groups. Its $3$-primary part has rank $r$, while the subgroup's elements killed by $3$ have dimension less than $r$ over $\mathbb F_3$. The finite abelian group structure theorem gives the same bound on the number of generators of its $3$-primary part and every quotient thereof. On the other hand $A\cong C_6\times C_3^{r-1}$.

## 2. Combining independent moduli

Let $b$ be a large odd integer to be chosen later. For $1\le i\le b$ choose distinct primes $q_{i1},\dots,q_{ir}$, all distinct across the indices, satisfying
$$
 q_{i1}\equiv19\bmod24,\qquad
 q_{ij}\equiv1\bmod24\quad(j>1),\qquad
 q_{ij}\equiv1\bmod35.
$$
They can be chosen arbitrarily large by the Chinese remainder theorem and Dirichlet's theorem. Put
$$
 c_i=\prod_j q_{ij},\quad c=\prod_i c_i,\quad
 G_i=(\mathbb Z/c_i\mathbb Z)^\times,\quad G=\prod_i G_i.
$$
Then $c\equiv19\bmod24$, $c\equiv1\bmod35$. In particular $(c+1)/4$ is coprime to $210c$. There are surjections $\pi_i:G_i\to A$ with $\pi_i(-1)=\tau$. Take the quadratic character at $q_{i1}$ for the $C_2$ coordinate and the discrete logarithms modulo three at the $r$ primes for the other coordinates. The cyclic group of units at each of these primes has order divisible by six, so these coordinates are independent. Write $H_i=\ker\pi_i$, $\pi=\prod_i\pi_i$, and $H=\prod_i H_i$.

We construct an integer $B$, coprime to $210c$, satisfying
$$
 B\equiv(c+1)/4\bmod 210c^2,\qquad
 D(B)=\prod_i\big(G_i\setminus(-H_i)\big).
 \tag{2}
$$
Here $-H_i$ denotes the coset obtained by multiplying by the class $-1$. All prime factors in the construction can be taken arbitrarily large.

* For each $i$ realize the $2r$ elements of Section 1 in the $i$th component of $A^b$, with zero in all other components, by distinct primes in classes modulo $c$. Choose the signs to make their sum $-\pi_i(4)$ in that component, possible since its $C_2$ coordinate is zero.
* Include primes whose signed products fill $H$ and stay in $H$. For example take a prime representative of each element of $H$.
* For the product so far, $B_0$, the image $\pi(B_0)$ is $-\pi(4)$. This is also the image of $(c+1)/4$. Include one more prime in the class $((c+1)/4) B_0^{-1}\bmod 210c^2$. Its class modulo $c$ belongs to $H$.

All choices use Dirichlet's theorem for primitive classes. Signed products respect multiplication of integers, $D(UV)=D(U)D(V)$, including repeated prime factors. Thus Section 1 and the full set of kernel elements give (2). We choose all primes for $c,B$ sufficiently large that
$$
 M=210c^2B,\qquad M/\varphi(M)\le10.                   \tag{3}
$$
Indeed $210/\varphi(210)<5$, and at each stage only finitely many primes have to be chosen.

We record two consequences for $N$ divisible by $B$.

* For any $s<r$ characters, let $\Phi$ denote their joint homomorphism, and $\Phi_i$ its restriction to $G_i$. If $\ker\Phi_i\subseteq H_i$, then $A$ would be a quotient of $\Phi_i(G_i)$, contrary to Section 1. Choose $k_i\in\ker\Phi_i\setminus H_i$. Then $(-k_i)_i\in D(B)\subseteq D(N)$ and its image under $\Phi$ is $\Phi(-1)$. Thus (1) fails for every such tuple.
* If all prime factors of $N/B$ have classes in $H_i$ modulo $c_i$ for at least one $i$, then $\pi_i(D(N))=A\setminus\{\tau\}$, interpreting $\pi_i$ on $G$ by projection to the $i$th component. This gives failure detected by the $r$ coordinate characters of $A\cong C_6\times C_3^{r-1}$.

It remains to produce primes for which some index $i$ has the latter property. The number of indices $b$ will be large enough that the primes violating it for every $i$ can be discarded by an upper bound.


## 3. A lower bound with a bounded number of large factors

For the two prescriptions respectively put
$$
 (a,f)=(c,1)\quad\text{or}\quad (1,c),\qquad
 p=\frac{4Bn-a}{f},\qquad n\equiv1\bmod M.
 \tag{4}
$$
In the first case $K_c=Bn$ and $N=pBn$. In the second $L_c=Bn$ and $N=Bn$. By (2) and (3), $p$ is integral and $p\equiv1\bmod840c$ in both cases. In particular the factor $p$ in the first case lies in every $H_i$. The progression in (4) has modulus and representative
$$
 R=4BM/f,\qquad p_0=(4B-a)/f.
$$
It is primitive. At primes dividing $840c$ use $p_0\equiv1\bmod840c$ and at primes dividing $B$ use $(B,af)=1$.

We use two standard sieve inputs, the [fundamental lemma of sieve theory, for example Corollary 19 in Tao's Notes 4](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/), and the [Bombieri–Vinogradov theorem, Theorem 17 in Tao’s Notes 3](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/). In the fundamental lemma we use squarefree levels $d\le D$ and local densities $g(\ell)$. For a sequence of total model mass $Z$ with counts $Zg(d)+r_d$ on intersections of the local exclusions, the sifted count to $z=D^{1/s}$ is
$$
 (1+O(e^{-s}))Z\prod_{\ell<z}(1-g(\ell))
       +O\left(\sum_{d\le D,\ \mu^2(d)=1}|r_d|\right).
 \tag{5}
$$
The constants are uniform under the usual bounded sieve dimension condition. Here all $g(2)=0$ and $0\le g(\ell)\le 2/\ell$ for odd primes. The condition holds with absolute constants by Mertens' theorem, since the inverse products on $w\le\ell<z$ are bounded by $(\log z/\log w)^2(1+O(1/\log w))$.

Let $J>12$ be a sufficiently large absolute integer, fixed so the relative error in (5) with $s=J/3$ is at most $1/2$. Set
$$
 Y=fX/(4B),\qquad z=Y^{1/J},\qquad D=Y^{1/3}.
$$
We count $2Y/3<n\le Y$ and impose
$$
 n=wm,\qquad w\in\mathcal W,\qquad
 \ell\mid m\ \Longrightarrow\ \ell\ge z\quad(\ell\ {\rm prime}),
$$
where
$$
 \mathcal W=\{w\le Y^{1/(2J)}:\mu^2(w)=1,\ (w,M)=1,\
        \ell\bmod c\in H\text{ for every prime }\ell\mid w\}.
$$
The factorization is unique since every prime of $w$ is less than $z$. The range of $p$ is
$$
 I=(2X/3-a/f,X-a/f]\subset(X/2,X]
$$
for large $X$. All parameters $c,B,M$ are fixed before $X$ tends to infinity.

For fixed $w$, count primes $p$ in $I$ in the class $p_0\bmod R$ with $w\mid n$. To sieve $m$, for squarefree $d$ coprime to $M$ the condition $d\mid m$ is equivalent to imposing
$$
 fp\equiv-a\bmod wd
$$
in addition to the progression modulo $R$. These are coprime moduli giving a primitive class, even when $w,d$ have common factors. A prime of $M$ cannot divide $m$. Put $\mathcal L=\int_I dt/\log t$. The model mass and local densities are
$$
 Z_w=\frac{\mathcal L}{\varphi(R)\varphi(w)},\qquad
 g_w(\ell)=
 \begin{cases}
 0&\ell\mid M,\\
 1/\ell&\ell\mid w,\\
 1/(\ell-1)&\ell\nmid Mw.
 \end{cases}
$$
In particular $\prod_{\ell<z}(1-g_w(\ell))\gg1/\log Y$ uniformly, by comparison at odd primes with $1-1/(\ell-1)$ and Mertens' theorem.

The total error in (5), summed over $w$, is $O_A(X/(\log X)^A)$ for each fixed $A>0$, for all sufficiently large $X$ depending on the fixed parameters. Indeed let $\Delta(q)$ be the maximum absolute discrepancy from $\mathcal L/\varphi(q)$ in the prime count over $I$ in a primitive class modulo $q$. The total error is bounded by
$$
 \sum_{q\le X^{5/12}}\tau(q)\Delta(q)
$$
since $q=Rwd\le RY^{1/3+1/(2J)}\le X^{5/12}$ eventually, with at most $\tau(q)$ choices. The Bombieri–Vinogradov theorem bounds the unweighted sum by $O_{A'}(X/(\log X)^{A'})$ for any $A'$. For the version stated with von Mangoldt weights one uses partial summation over $I\subset[X/2,X]$ together with the prime number theorem for the ordinary mean. Prime powers of exponent at least two cost $O(X^{11/12}(\log X)^2)$ after summing over these moduli. Cauchy–Schwarz gives the weighted claim using $\Delta(q)\ll X\tau(q)/q$ in this range and $\sum_{q\le X}\tau(q)^3/q\ll(\log X)^8$, the latter immediate from the Euler product.

As $X/R=Y/M$ and $\log Y\sim\log X$, (5) yields a lower bound
$$
 C_0\,\frac{Y}{M(\log Y)^2}\,\mathcal H,\qquad
 \mathcal H=\sum_{w\in\mathcal W}\frac1w,                 \tag{6}
$$
for the number of primes in (4) with these restrictions. Here $C_0>0$ is absolute, though the threshold for $X$ may depend on all the fixed parameters. Indeed $\varphi(R)\le R$, $\varphi(w)\le w$, and after the parameters are fixed the summed error is negligible even for $\mathcal H\ge1$.


## 4. Removing primes that spoil every index

Call an index $i$ good if every prime factor of $m$ projects into $H_i$. Since $w$ has all its prime factors in $H$ and $p\equiv1\bmod c$, a single good index suffices for the theorem by Section 2.

Write $m=\ell_1\cdots\ell_t$ as a product of primes, with repetitions. For our range of $m$, $1\le t\le J$. In particular we need only consider a bounded number of residue coordinates, irrespective of how many indices $i$ we chose. For fixed $w$ and $t$ consider ordered tuples of units $u_j\bmod M$ satisfying
$$
 \prod_{j=1}^t u_j\equiv w^{-1}\bmod M.
$$
There are $\varphi(M)^{t-1}$ choices, since the first $t-1$ residues are free. For a uniformly chosen tuple, index $i$ is good precisely when the first $t-1$ residues project into $H_i$, because $w$ belongs to $H$. This has probability $h^{1-t}$ and the events for distinct $i$ are independent by the Chinese remainder theorem. Thus the number of tuples with no good index is
$$
 \varphi(M)^{t-1}(1-h^{1-t})^b.                          \tag{7}
$$
This independence is only a count of residue tuples. We use an upper bound uniform over the tuples for the actual primes.

**Uniform upper bound.** For any fixed tuple $u_1,\dots,u_t$, the number of factorizations with $\ell_j\equiv u_j\bmod M$ and $p$ prime is
$$
 \ll_J \frac{Y}{M(\log Y)^2\varphi(M)^{t-1}}\,
           \frac1w\left(\frac w{\varphi(w)}\right)^2.      \tag{8}
$$
The implied constant is independent of $b,r,c,B,M$. As before $X$ is sufficiently large depending on the fixed parameters.

Indeed fix the first $t-1$ primes and write $v=\ell_1\cdots\ell_{t-1}$, $T=Y/(wv)$. We may assume $T\ge z$, else there is no final factor. Write $\ell_t=u_t+Mj$ with an arbitrary integral representative $u_t$. In the interval $2T/3<\ell_t\le T$ this gives an interval of length $T/(3M)$ for $j$. The second expression
$$
 p=(4Bwv\ell_t-a)/f
$$
is also an integral linear polynomial in $j$, by the tuple condition. For every prime $\ell<T^{1/J}$ not dividing $Mw$, both polynomials have one root modulo $\ell$, and those roots are distinct. Here $\ell$ does not divide $v$ since $T^{1/J}\le z$ and all prime factors of $v$ are at least $z$. Also $a,f$ are units modulo $\ell$, so the root of $\ell_t$ cannot be a root of $p$. Neither prime value to be counted can equal a sieving prime.

Apply (5) with sieve level $T^{1/3}$ and sifting limit $T^{1/J}$ to these two roots, omitting the primes of $Mw$. The error from interval counting is
$$
 \ll\sum_{d\le T^{1/3}}2^{\omega(d)}\ll T^{1/3}\log(2T),
$$
which is $o(T/(M(\log T)^2))$ uniformly since $T\ge z$ and $M$ is fixed. The remaining product is bounded by
$$
 \prod_{\substack{\ell<T^{1/J}\\ \ell\nmid Mw}}(1-2/\ell)
 \ll_J \frac{1}{(\log T)^2}
             \left(\frac{Mw}{\varphi(Mw)}\right)^2
 \ll_J \frac{1}{(\log Y)^2}
             \left(\frac w{\varphi(w)}\right)^2,
$$
by $1-2/\ell\le(1-1/\ell)^2$, (3) and $\log T\ge(\log Y)/J$. This bounds the number of choices of $\ell_t$ by
$$
 \ll_J \frac{T}{M(\log Y)^2}
             \left(\frac w{\varphi(w)}\right)^2.
$$
Now for each remaining coordinate the prime number theorem in fixed progressions gives, uniformly in $u$ for this fixed $M$,
$$
 \sum_{\substack{z\le\ell\le Y\\ \ell\ {\rm prime}\\\ell\equiv u\bmod M}}\frac1\ell
   =\frac{\log J+o(1)}{\varphi(M)}.
$$
Thus the reciprocal factor $1/v$ in $T=Y/(wv)$ supplies $\varphi(M)^{1-t}$ up to a constant depending only on $J$. This proves (8).

Combining (7) and (8) and summing over $t$ and $w$, the number having no good index is at most
$$
 C_J(1-h^{1-J})^b \frac{Y}{M(\log Y)^2}\mathcal H.         \tag{9}
$$
To justify the sum over $w$, write $b_\ell=(1-1/\ell)^{-2}-1\ll1/\ell$. The set $\mathcal W$ is closed under divisors, so expanding the product gives
$$
 \sum_{w\in\mathcal W}\frac1w
       \left(\frac{w}{\varphi(w)}\right)^2
 \le \mathcal H\prod_{\ell\ {\rm prime}}(1+b_\ell/\ell)
 \ll \mathcal H.
$$
Counting ordered tuples can only increase the upper bound in (9).

We now specify the order of choices. With $J$ absolute and $r$ given, choose $b$ odd so large that $C_J(1-h^{1-J})^b<C_0/2$. This is possible because $C_0,C_J$ are independent of $b$ and all the choices of primes for $c,B$. Make those choices as in Section 2, then take $X$ sufficiently large. Subtracting (9) from (6) retains at least half the lower bound in (6).

## 5. The gain over exponent two

The allowable prime factors of $w$ have density
$$
 \delta=|H|/|G|=h^{-b}>0
$$
among primes, by the prime number theorem in fixed progressions. More precisely Mertens' theorem in these progressions gives
$$
 \prod_{\substack{\ell\le Y^{1/(8J)},\ \ell\ {\rm prime}\\
      \ell\nmid M,\ \ell\bmod c\in H}}(1+1/\ell)
 \gg_{c,M} (\log Y)^\delta.
$$
In the product expansion, normalized to total mass one, the average $\log w$ is at most $\sum_{\ell\le Y^{1/(8J)}}(\log\ell)/\ell\le (\log Y)/(8J)+O(1)$ with the sum over primes. Thus at least half the mass has $w\le Y^{1/(2J)}$ for large $Y$. This proves $\mathcal H\gg_{c,M}(\log Y)^\delta$. Combining with (6) and (9) proves the stated prime count, since $Y$ is a fixed positive multiple of $X$. All parameters besides $X$ were chosen once for each $r$ and the same construction works for either choice in (4).

The exponent gain $\delta$ from this construction is small. The proof aims at showing that the number of simultaneous character coordinates needed in (1) is unbounded on actual prime failures.
