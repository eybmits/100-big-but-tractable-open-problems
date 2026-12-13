[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Arbitrarily long runs of failed Erdős–Straus shifts

## Theorem

Fix a positive integer $k$. There is an integer $d\equiv3\bmod4$, independent of $X$, for which the following holds. At least
$$
 \gg_{k,d}\frac{X}{(\log X)^{1+k-\delta}}
$$
primes $p\in(X/2,X]$, $p\equiv1\bmod840$, for some fixed $\delta>0$ and all sufficiently large $X$, have **no** decomposition
$$
 \frac4p=\frac1x+\frac1y+\frac1z
$$
at **any** of the $k$ consecutive values
$$
 x=\frac{p+d}4,\ \frac{p+d}4+1,\ \ldots,\ \frac{p+d}4+k-1.
$$
The offset $d$ can be taken arbitrarily large. For the primes in this construction there is a quadratic character modulo each shift $c=d+4i$ with value $-1$ on $-1$ and value $1$ on every prime factor of $p(p+c)/4$.

Two variants hold.

* At each $c=d+4i$ we may prescribe the denominator $p(cp+1)/4$ instead of $(p+c)/4$, or prescribe both. The lower bound has exponent $1+s-\delta$ with $s$ the total number of prescriptions.
* For any fixed $r\ge2$ we may instead require that detecting each failure by the simultaneous character test below needs **exactly $r$ characters**, of arbitrary orders. Again some $\delta>0$ works, with the offset and constants now allowed to depend on $r$. The detecting characters can be chosen to have orders dividing six.

These results construct gaps among prescribed denominators. They give no evidence of an integer without a decomposition. In particular the left endpoint of the gaps is selected by the construction. We cannot place the first shift at $3$ by this method.

For background, [Dahan](https://arxiv.org/pdf/2608.24035) gives divisor criteria and quadratic obstructions. [Math Discoveries](https://mathdiscoveries.org/static/papers/erdos-straus-type-ii/2026-12-06-v5/erdos-straus-type-ii-2026-12-06-v5-paper.pdf) gives upper bounds for simultaneous fixed shifts. [Odd quadratic characters explain almost all failures of a prescribed Erdős–Straus denominator](https://hexagonmath.org/pdf/2612.00589v2) proves a lower bound of order $X/(\log X)^{3/2}$ at every single fixed shift. Here the aim is a simultaneous lower bound at specially arranged shifts. We do not obtain the expected order for arbitrary prescribed shifts.

## 1. Divisor classes

For $c\equiv3\bmod4$, $p\equiv1\bmod24$ prime and $p>c$, put
$$
 K_c=(p+c)/4,\qquad L_c=(cp+1)/4.
$$
Since $4/p=1/K_c+c/(pK_c)=1/(pL_c)+c/L_c$, the two prescription tests ask whether $c/N$ is a sum of two unit fractions with $N=pK_c$ and $N=L_c$, respectively. Both $N$ are coprime to $c$. In the unit group $G_c$ of $c$ write
$$
 D_c(N)=\{a/N\bmod c:a\mid N^2,\ a>0\}
       =\Big\{\prod_{\ell\mid N,\ \ell\ {\rm prime}}\ell^{j_\ell}:
                  -v_\ell(N)\le j_\ell\le v_\ell(N)\Big\}.
$$
By $(cy-N)(cz-N)=N^2$, failure is equivalent to $-1\notin D_c(N)$. For any tuple $\Phi=(\chi_1,\dots,\chi_m)$ of characters of $G_c$ the test
$$
 \Phi(-1)\notin\Phi(D_c(N))                                  \tag{1}
$$
suffices for failure. All characters are allowed, and a single odd quadratic character suffices when every prime factor lies in its kernel. The last variant of the theorem concerns the minimum possible $m$ in (1). In particular all characters in the tuple are evaluated on the *same* element when computing the joint image.

The proof first supplies a simultaneous sieve for linear forms. Its main feature is that at each form there are many independent moduli and it suffices to succeed at **one** modulus for that form.

## 2. A simultaneous sieve lemma

Fix positive integers $s,h$ with $h\ge2$. There is an integer $b=b(s,h)$ with the following property.

Take a primitive progression $p=p_0+R t$, where $R$ contains every prime at most $2s+3$. Suppose $s$ forms
$$
 n_i(p)=\frac{f_i p+a_i}{D_i},\qquad 1\le i\le s,              \tag{2}
$$
have fixed positive integral coefficients, $(f_i,a_i)=1$, and the rational numbers $-a_i/f_i$ are distinct. Require
$$
 D_i\operatorname{rad}(R)\mid R,\qquad n_{i0}=n_i(p_0)\in\mathbb Z,\qquad
 M_i=f_i R/D_i,\qquad (n_{i0},M_i)=1 .
$$
Here $\operatorname{rad}(R)$ is the product of the distinct primes dividing $R$. In particular every prime of $R$ divides every $M_i$, so no $n_i$ is divisible by such a prime. For each $i$ suppose there are $b$ pairwise coprime divisors $Q_{ij}$ of $M_i$, each with a subgroup $H_{ij}$ of index $h$ in its unit group, such that $n_{i0}\bmod Q_{ij}\in H_{ij}$. Moduli for different $i$ may overlap.

Then for all sufficiently large $X$ there are
$$
 \gg \frac{X}{(\log X)^{1+s-s h^{-b}}}                         \tag{3}
$$
primes $p\in(X/2,X]$ in the progression satisfying the following property for **each** $i$. There is a $j$ such that every prime factor of $n_i(p)$ belongs modulo $Q_{ij}$ to $H_{ij}$. The constant in (3) and the threshold for $X$ may depend on all fixed data. The choice of $b$ depends only on $s,h$.

### Sieve inputs

We use the [fundamental lemma of sieve theory, Corollary 19 in Tao's Notes 4](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) in the following form. If the count imposing all local conditions at primes of a squarefree $d$ is $Zg(d)+r_d$ for multiplicative $g$, the count avoiding all conditions below $z$ is
$$
 (1+O_s(e^{-u})) Z\prod_{\ell<z}(1-g(\ell))
       +O\left(\sum_{d\le D,\ \mu^2(d)=1}|r_d|\right),\qquad
 u=\log D/\log z\ge1.                                        \tag{4}
$$
In the applications $g(\ell)\le(s+1)/\ell$ and $g(\ell)=0$ for primes $\ell\le2s+3$, giving the required bounded sieve dimension by Mertens' theorem.

We also use the [Bombieri–Vinogradov theorem, Theorem 17 of Tao's Notes 3](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/). If $\Delta(m)$ is the maximum over primitive classes of the absolute discrepancy of their prime counts on $(X/2,X]$ from $\int_{X/2}^X dt/\log t$ divided by $\varphi(m)$, we use
$$
 \sum_{m\le X^{2/5}}\tau(m)^K\Delta(m)\ll_{K,A} X(\log X)^{-A} \tag{5}
$$
for any fixed $A,K>0$. The usual form gives this for $K=0$ by partial summation, the prime number theorem for the ordinary mean and trivial treatment of prime powers. For general $K$ use Cauchy–Schwarz, $\Delta(m)\ll X\tau(m)/m$ in this range, and $\sum_{m\le X}\tau(m)^{2K+1}/m\ll_K(\log X)^{O_K(1)}$ by the Euler product.


### Lower sieve with a bounded number of large factors

Write $L=\log X$. For $\ell\nmid R$ let $\nu_\ell$ be the number of distinct **nonzero** roots modulo $\ell$ of the linear forms $f_i p+a_i$. Thus $0\le\nu_\ell\le s$. Fix a sufficiently large integer $J>12$, depending only on $s$, so the relative error in (4) at $u=J/3$ is at most $1/2$. Put
$$
 z=X^{1/J},\qquad V(z)=\prod_{\substack{\ell<z\\\ell\nmid R}}
                              (1-\nu_\ell/(\ell-1)).
$$
The product satisfies $V(z)\gg_s L^{-s}$ by comparison with the factors using $\nu_\ell=s$ at all primes above $2s+3$.

Let $\mathcal W$ consist of tuples $\mathbf w=(w_1,\dots,w_s)$ with squarefree product
$$
 W=\prod_i w_i\le X^{1/(8J)}.
$$
Omit from $W$ all primes dividing $R$, any $f_i a_i$, or any nonzero determinant $a_i f_j-a_j f_i$ with $i\ne j$. Require every prime of $w_i$ to belong to all $b$ subgroups $H_{ij}$ for that $i$, via the respective reductions. Put $\mathcal H=\sum_{\mathbf w\in\mathcal W}1/W$.

For a fixed tuple impose $w_i\mid n_i$ and put $m_i=n_i/w_i$. These divisibilities determine one primitive class modulo $RW$. Sieve the primes in that class for the extra conditions that all prime factors of all $m_i$ are at least $z$. The density at $\ell<z$ is
$$
 g(\ell)=
 \begin{cases}
 0&\ell\mid R,\\
 1/\ell&\ell\mid W,\\
 \nu_\ell/(\ell-1)&\ell\nmid RW.
 \end{cases}
$$
In fact a prime of $W$ belongs to just one $w_i$ and cannot divide any other $n_j$ by the determinant exclusion. Divisibility of $m_i$ by this prime specifies a single lift modulo its square. At the other sieving primes the distinct root classes are counted in the units, since $p>X/2$.

In (4) the mass before sifting is $\int_{X/2}^X dt/\log t$ divided by $\varphi(RW)$. The local product is at least $V(z)\varphi(W)/W$, since dropping the factors of $V$ at $W$ only increases it. Use level $D=X^{1/3}$. The total error over all $\mathbf w$ is $O_{s,A}(XL^{-A})$ for each fixed $A$, once $X$ is sufficiently large. Indeed each squarefree sieve divisor $d$ coprime to $R$ imposes at most $s^{\omega(d)}$ primitive classes modulo $RWd$, with the lifting convention at primes of $W$. Every fixed modulus $RWd$ occurs with multiplicity bounded by a fixed power of its divisor count depending only on $s$. One assigns each prime to at most one $w_i$ and independently decides if it belongs to $d$. For large $X$, $RWd\le X^{2/5}$, so (5) applies.

These counts do not duplicate $p$ across tuples, since $w_i$ is exactly the part of $n_i$ composed of primes less than $z$. Thus the total number obtained is at least
$$
 c_s\frac{X}{\varphi(R)L} V(z)\mathcal H,                     \tag{6}
$$
where $c_s>0$ depends only on $s$. The cutoff for $X$ can depend on all fixed data, as $R$ is fixed, $\mathcal H\ge1$ and $V(z)\gg_s L^{-s}$.

### Discarding forms without a suitable subgroup

Fix $\mathbf w$ and $i$ and call a form bad if no $H_{ij}$ contains every prime factor of $m_i$ via the appropriate reductions. For $p$ in the progression modulo $RW$, $m_i$ belongs to a fixed unit class $u_0$ modulo
$$
 M_i'=M_i W/w_i.
$$
Indeed $w_i$ is coprime to $M_i$ and $n_i$ avoids the primes dividing $W/w_i$. Moreover $u_0$ belongs to $H_{ij}$ modulo every $Q_{ij}$ by the restrictions on $w_i$.

Write $m_i=q_1\cdots q_t$ as a product of primes, with multiplicity. For large $X$ we have $1\le t\le J+1$, since each $q_l\ge z$ and $m_i\ll X$ with a fixed coefficient. Among ordered tuples of units modulo $M_i'$ of product $u_0$, the number that can give a bad form is exactly
$$
 \varphi(M_i')^{t-1}(1-h^{1-t})^b.                           \tag{7}
$$
In the uniform count of tuples, the first $t-1$ residues are free. For a fixed $j$, the condition that all factors belong to $H_{ij}$ is equivalent to that condition on the first $t-1$ residues, and has probability $h^{1-t}$. The $b$ conditions are independent by coprimality within this form. This assertion concerns the finite residue count alone.

We next show that for **any** one such tuple the number of factorizations with $p$ prime and the sieve conditions of (6) is
$$
 \ll_{s,J}
 \frac{X V(z)}{\varphi(R)L\,W\,\varphi(M_i')^{t-1}}\,
             C(W)^{O_s(1)},\qquad C(W)=W/\varphi(W).           \tag{8}
$$

Fix the first $t-1$ primes and write $v=q_1\cdots q_{t-1}$. The last prime $q_t$ is in its prescribed residue class modulo $M_i'$ and is at most
$$
 T=\frac{f_iX+a_i}{D_i w_i v}.
$$
We need only consider $T\ge z$. As $q_t$ runs in the prescribed progression, $p=(D_i w_i v q_t-a_i)/f_i$ is an integral linear function of the progression parameter with slope $RWv$. To check integrality, the residue condition gives $v q_t\equiv u_0\bmod M_i'$, exactly the condition obtained from $m_i$ on the progression modulo $RW$. The other $m_j$ are therefore integral as well.

Sieve this parameter at $\ell<z'=X^{1/J^2}$ not dividing $RW$. Since $\ell\nmid v$, the slope $RWv$ is nonzero modulo $\ell$. We must avoid $p=0$ and all the nonzero roots of the forms in $p$. There are exactly $1+\nu_\ell$ excluded classes. This uses the condition on every $m_j$, including $m_i=v q_t$. Thus the local factors satisfy the identity
$$
 1-\frac{1+\nu_\ell}{\ell}
    =(1-1/\ell)(1-\nu_\ell/(\ell-1)).
$$
In particular the correlations from coincident roots have the same factors as in the lower sieve. The product at these sieving primes is
$$
 \ll_{s,J}\frac{RW}{\varphi(RW)L}\,V(z)\,C(W)^{O_s(1)}.
$$
Here extending the second product from $z'$ to $z$ costs a bounded factor depending only on $s,J$ by Mertens' theorem. Inserting the omitted factors at primes of $W$ costs $C(W)^{O_s(1)}$, since those primes exceed $2s+3$.

The interval length in the progression parameter is at most
$$
 T/M_i'+1\ll X/(RWv).
$$
The constant here is absolute for large $X$, using $T/M_i'=(X+a_i/f_i)/(RWv)$ and $M_i'\le X^{1/(4J)}$ eventually. The counting error in (4) with level $X^{1/(3J)}$ is $\ll_s X^{1/(3J)}L^{O_s(1)}$ using discrepancies at most $(s+1)^{\omega(d)}$. This is absorbed by the resulting bound since $T/M_i'\ge X^{3/(4J)}$ and $V(z)\gg_s L^{-s}$. We obtain
$$
 \ll_{s,J}\frac{X V(z)}{\varphi(R)L\,Wv} C(W)^{O_s(1)}
$$
choices of the last prime.


For each earlier prime the sum of its reciprocal in the prescribed unit class modulo $M_i'$ satisfies
$$
 \sum_{\substack{z\le q\le X^2\\q\equiv u\bmod M_i'}}\frac1q
 \ll_J\frac1{\varphi(M_i')}.
$$
Indeed $M_i'\le z^{1/4}$, so for $y\ge z$ we have $\pi(y;M_i',u)\ll y/(\varphi(M_i')\log y)$ uniformly, followed by partial summation. The prime count bound is Brun–Titchmarsh, or follows directly by applying (4) to the progression below $y$ with level $y^{1/3}$ and sifting limit $y^{1/10}$, counting smaller primes trivially. This proves (8).

Combining (7) and (8) and summing over $t,i,\mathbf w$ bounds the primes lost to any bad form by
$$
 \ll_{s,J}(1-h^{-J})^b\frac{X V(z)}{\varphi(R)L}\mathcal H.  \tag{9}
$$
In this sum we use $\sum_{\mathbf w\in\mathcal W}C(W)^K/W\ll_{K,s}\mathcal H$ for fixed $K$. Indeed expand $C(W)^K=\prod_{\ell\mid W}(1+b_\ell)$ with $b_\ell=(1-1/\ell)^{-K}-1\ll_K1/\ell$. For each selected subset of primes in the expansion, remove them from their $w_i$. The remaining tuple is still in $\mathcal W$, and each removed prime had at most $s$ possible locations. The cost is at most the convergent product $\prod_\ell(1+s b_\ell/\ell)$.

With $J$ depending only on $s$, we may choose $b$ large enough depending only on $s,h$ that (9) is less than half of (6). Every prime remaining has the required property, since all prime factors of $w_i$ already belong to every $H_{ij}$ for that $i$.

### The harmonic gain

By the Chinese remainder theorem the primes allowed as factors of any *one* $w_i$ occupy a fraction $h^{-b}$ of the reduced classes modulo $\prod_j Q_{ij}$, up to finitely many exclusions. Let $r_\ell$ be the number of indices $i$ for which $\ell$ is allowed. By Mertens' theorem in fixed progressions,
$$
 \prod_{\ell\le X^{1/(32sJ)}}(1+r_\ell/\ell)\gg L^{s h^{-b}}.
$$
This product allows each prime to be used in at most one $w_i$, with no independence required between the conditions for different $i$. In its expansion normalized to mass one, the average $\log W$ is at most
$$
 s\sum_{\ell\le X^{1/(32sJ)}}\frac{\log\ell}{\ell}
    \le\frac{\log X}{32J}+O_s(1).
$$
Hence at least half the mass has $W\le X^{1/(8J)}$ eventually. It follows that $\mathcal H\gg L^{s h^{-b}}$. Together with (6) and (9) this proves the sieve lemma.

## 3. Arranging the consecutive shifts

Number the shifts by $l=0,\ldots,k-1$. There are $s$ prescriptions. Write $l(i)$ for the shift used by prescription $i$, and put
$$
 c_l=d+4l,\qquad
 (f_i,a_i)=(1,c_{l(i)})\ \text{or}\ (c_{l(i)},1)
$$
according as the prescribed denominator is $K_{c_{l(i)}}$ or $pL_{c_{l(i)}}$. We use each prescription at most once. The $-a_i/f_i$ are distinct if $d\ge3$.

First consider the quadratic assertion. Use $h=2$ and let $b$ be given by the sieve lemma. Choose an integer $P> 8k+2s+10$. For each $l$ choose $b$ primes $q_{lj}>P$ in the class
$$
 -1\bmod 8\prod_{3\le\ell\le P,\ \ell\ {\rm prime}}\ell,
$$
all distinct. Dirichlet's theorem supplies them. In particular $q_{lj}\equiv3\bmod4$, and every prime $\ell\le P$ is a square modulo each $q_{lj}$ by quadratic reciprocity and the supplement at two.

Use the Chinese remainder theorem to choose $d\equiv3\bmod4$ arbitrarily large subject to
$$
 q_{lj}\mid d+4l\qquad\text{for all }l,j .
$$
Let $Q$ be the product of all chosen primes. For a prescription $i$ use $Q_{ij}=q_{l(i)j}$ and let $H_{ij}$ be the squares. Let $s_i$ be the part of $(c_{l(i)}+1)/4$ supported on primes at most $P$. For every $i$ set $D_i=4s_i$. Take an integer $T$ supported on the primes at most $P$ with $840\mid T$ and
$$
 4s_i\prod_{\ell\le P,\ \ell\ {\rm prime}}\ell\mid T
 \quad\text{for every }i .
$$
Use $R=TQ$ and $p_0=1$.

We verify the lemma's hypotheses for $n_i=(f_i p+a_i)/D_i$. At $p=1$ the value $(c_{l(i)}+1)/(4s_i)$ is integral and has no prime factor up to $P$. At a prime $q_{lj}$, the numerator equals $1+4(l(i)-l)$ modulo that prime and is nonzero by its size. At any additional prime of $f_i$ the numerator is a unit since $(f_i,a_i)=1$. Thus $(n_{i0},M_i)=1$. The modulus $R$ is divisible by $D_i\operatorname{rad}(R)$, and $Q_{ij}\mid M_i$. At the primes belonging to its own shift, $n_{i0}\equiv(4s_i)^{-1}$ lies in $H_{ij}$ as required.

For every prime supplied by the lemma and every $i$, one of the chosen $q_{l(i)j}$ sees all factors of $n_i$ as squares. This is also true of all factors of $s_i$ and of $p\equiv1\bmod Q$. Since the corresponding $N$ in Section 1 is $p s_i n_i$ or $s_i n_i$, every signed product lies in the square subgroup and $-1$ does not. This proves failure at every prescription. The exponent in (3) gives $\delta=s\,2^{-b}$.


## 4. Requiring several characters simultaneously

Fix $r\ge2$ and replace $h=2$ by $h=2\cdot3^r$ in the lemma. The construction in Section 3 can be modified to make $r$ the minimum for the character test (1) at every prescription. We give details, including the treatment of prime factors of the shifts outside the chosen moduli.

Use the additive group $A=C_2\times\mathbb F_3^r$ of order $h$, with $\tau=(1,0)$. For every $l,j$ replace the prime $q_{lj}$ in Section 3 by a modulus $\widetilde Q_{lj}$, a product of the following $r+1$ large primes. All prime factors are distinct across the choices.

* One prime as in Section 3 gives the quadratic coordinate of a surjection $\pi_{lj}$ from the units of $\widetilde Q_{lj}$ to $A$.
* For each of the $r$ remaining coordinates take a prime $q>P$, $q\equiv1\bmod3$, at which every prime $\ell\le P$ is a cube. Use a discrete logarithm modulo three at $q$.

Such primes exist elementarily. Take a number field generated by a primitive cube root of unity and the cube roots of the primes up to $P$, and choose an integral primitive element. Its minimal polynomial has a root modulo infinitely many primes by Schur's theorem. For completeness, if the prime divisors of nonzero values of a nonconstant integral polynomial $F$ formed a finite set with product $B$, take $a$ with $F(a)\ne0$. Then $F(a+B F(a)n)/F(a)$ is integral, congruent to $1\bmod B$, and unbounded in absolute value, a contradiction. Away from the finitely many denominators, evaluating at a root of the minimal polynomial reduces all the chosen algebraic numbers to the prime field with their defining relations intact. For primes other than three the image of the primitive cube root is nontrivial. This supplies all required primes.

We have $\pi_{lj}(-1)=\tau$ and $\pi_{lj}(\ell)=0$ for every prime $\ell\le P$. Use these moduli to choose $d$ as before, and let $Q$ be their product. Set $Q_{ij}=\widetilde Q_{l(i)j}$, $H_{ij}=\ker\pi_{l(i)j}$. For a fixed $l$ the joint map
$$
 \pi_l:G_{c_l}\longrightarrow A^b
$$
is onto since the $\widetilde Q_{lj}$ are pairwise coprime divisors of $c_l$. Here $G_{c_l}$ denotes the full group of units modulo $c_l$.

### Forced factors

For each prescription $i$, with $l=l(i)$, we construct a squarefree $B_i$ such that
$$
 \pi_l(B_i)=-\pi_l(4),\qquad
 D_{c_l}(B_i)=\pi_l^{-1}\big((A\setminus\{\tau\})^b\big).
 \tag{10}
$$
All primes used can be distinct across all prescriptions, arbitrarily large, coprime to every shift and avoiding all nonzero determinants $a_i f_j-a_j f_i$.

For a standard basis vector $e$ of $\mathbb F_3^r$, take two elements of the form $(1,\pm e)$. With independent coefficients from $\{-1,0,1\}$ their sums on this axis give either nonzero vector coordinate with either parity in $C_2$, but the zero vector coordinate only with parity zero. Indeed use one nonzero coefficient for odd parity and two for even parity. In addition their ordinary sum with both coefficients $1$ can have second coordinate $0,e$ or $-e$ at will, by choosing the two original signs.

Consequently $2r$ such elements on the $r$ axes have signed sums exactly $A\setminus\{\tau\}$. In each component of $A^b$ use such a set, supported only there, choosing the signs so that the ordinary sum in that component is the desired component of $-\pi_l(4)$, whose first coordinate is zero. Realize these elements by distinct primes in classes modulo $c_l$ using surjectivity and Dirichlet's theorem. Also include in $B_i$ a separate prime representative of every element of $\ker\pi_l$ in $G_{c_l}$. These additional primes fill the entire kernel by signed products. This proves (10), since $D_c(UV)=D_c(U)D_c(V)$. In particular no restriction is needed on the rest of the factorization of $c_l$.

### The progression

Keep $s_i,T$ as in Section 3 and now take
$$
 D_i=4s_iB_i,\qquad R=TQ\prod_i B_i^2.
$$
Choose $p_0\equiv1\bmod TQ$ and, for every prime $\ell\mid B_i$, impose
$$
 f_i p_0+a_i\equiv4s_iB_i\bmod\ell^2 .
$$
These are compatible primitive classes since $B_i$ avoids all $f_i a_i$. This choice makes $n_{i0}$ a unit at $\ell$ and the determinant exclusion makes all other forms units there as well. At the remaining primes of $R$ the verification of Section 3 applies unchanged, using the factors of $\widetilde Q_{lj}$ separately. Any additional prime of $f_i$ is again harmless. At the selected moduli for its own shift,
$$
 \pi_l(n_{i0})=-\pi_l(4s_i B_i)=0.
$$
The first equality uses $f_i p_0+a_i\equiv1$ at these moduli. Thus all hypotheses of the sieve lemma hold.

For each prime supplied by (3), take at a given prescription a component $j$ in which all prime factors of $n_i$ lie in $H_{ij}$. The prime factors of $s_i$ also map to zero there and $p\equiv1\bmod Q$. Since $N=p s_i B_i n_i$ or $s_i B_i n_i$, its signed products in this component have image exactly $A\setminus\{\tau\}$. This proves failure detected by $r$ characters, as $A\cong C_6\times C_3^{r-1}$.

Finally take any tuple $\Phi$ of fewer than $r$ characters of the full group $G_{c_l}$. Its image is contained in a product of fewer than $r$ finite cyclic groups. Thus no quotient of that image can have $3$-primary rank $r$, by the structure theorem for finite abelian groups. For each $j$ restrict to the subgroup $G^{(j)}$ of $G_{c_l}$ projecting to zero in all other components of $A^b$. This subgroup maps onto the $j$th copy of $A$. The kernel of $\Phi$ on $G^{(j)}$ cannot be contained in the kernel of this projection, since that would make $A$ a quotient of $\Phi(G^{(j)})$. Choose $u_j$ in the former kernel with nonzero $j$th projection. Then
$$
 -\prod_j u_j\in D_{c_l}(B_i)\subseteq D_{c_l}(N)
$$
by (10), since every component differs from $\tau$. Yet its image under $\Phi$ equals $\Phi(-1)$. Thus (1) fails for every smaller tuple, completing the proof.
