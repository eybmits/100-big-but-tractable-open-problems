[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Exact tests for failure at fixed Erdős–Straus shifts

This note gives pointwise obstructions, some exact criteria and upper bounds for the remaining failures. A failure at one shift leaves the other shifts open. Throughout, $c\equiv3\bmod4$ is positive, $p>c$ is a prime congruent to $1\bmod24$, and prime factors are counted with multiplicity.

We consider both of the following tests for decomposing $4/p$.

| Test | Identity | Binary equation to solve |
|---|---|---|
| Prescribe $K_c=(p+c)/4$ | $4/p=1/K_c+c/(pK_c)$ | $c/N=1/y+1/z$ with $N=pK_c$ |
| Prescribe $pL_c$, $L_c=(cp+1)/4$ | $4/p=1/(pL_c)+c/L_c$ | $c/N=1/y+1/z$ with $N=L_c$ |

Write $G=(\mathbb Z/c\mathbb Z)^\times$. For either test $N$ is a unit modulo $c$ and **its class is a square**. Indeed $N\equiv(p/2)^2$ and $N\equiv(1/2)^2$, respectively.

## Main statements

For a character $\chi$ on $G$, evaluate $\chi$ on the multiset of prime factors of $N$. An **odd** character has $\chi(-1)=-1$. Only the values different from $1$ are listed in the table below. A blank multiset means that every prime factor belongs to the kernel. A primitive value of order $d$ means a primitive $d$th root of unity.

**Theorem 1.** Each row of the table is a sufficient condition for failure of the indicated binary equation, for either choice of $N$. The character in each row is odd and has the indicated exact order. The table accounts for every failure whose set of signed products has stabilizer of index at most $10$ in $G$.

| Order | Nonidentity values |
|---|---|
| $2$ | None |
| $4$ | None |
| $6$ | Exactly two primitive sixth roots, repetitions allowed |
| $8$ | None, or exactly two values from $\{\zeta,\zeta^{-1}\}$ for some primitive eighth root $\zeta$ |
| $10$ | Exactly two arbitrary primitive tenth roots |
| $10$ | One primitive fifth root $w$ and exactly two values from $\{-w^2,-w^{-2}\}$ |
| $10$ | Exactly four values from $\{\zeta,\zeta^{-1}\}$ for some primitive tenth root $\zeta$ |

In particular if $c$ is prime only orders $2,6,10$ can occur among these rows. For $c=3,7,11$ the table is exhaustive. For $c=15$ one can use just order $2$ because $G$ has order $8$ and the forced prime $2$ already restricts the possibilities, as discussed below.

**Theorem 2.** Fix $c$. Write $\lambda=\log\log X$ for $X$ large. The number of primes $p\le X$ at which a given one of the two binary equations fails and **none** of the rows up to a stated order applies is bounded as follows. The constants may depend on $c$.

| Rows tested through order | All $c$ | Prime $c$ |
|---|---|---|
| $2$ | $O_c(X/(\log X)^{7/4})$ | $O_c(X\lambda^2/(\log X)^{11/6})$ |
| $4$ | $O_c(X\lambda^2/(\log X)^{11/6})$ | Same |
| $6$ | $O_c(X\lambda^2/(\log X)^{15/8})$ | $O_c(X\lambda^4/(\log X)^{19/10})$ |
| $8$ | $O_c(X\lambda^4/(\log X)^{19/10})$ | Same |
| $10$ | $O_c(X\lambda^4/(\log X)^{23/12})$ | $O_c(X\lambda^6/(\log X)^{27/14})$ |

For the first test with $c$ prime and $(p/c)=-1$, the powers of $\lambda$ in the prime column can each be reduced by one. The argument also gives estimates for simultaneous failures.

A stronger test uses every character of $G$, of any order. If $\chi(-1)\notin\chi(D(N))$ for some $\chi$, then the binary equation fails. Here $D(N)$ is the set of signed products defined in Section 1. Section 5 proves that the smallest stabilizer index at which **all** these tests can miss a genuine failure is exactly $16$. The example $c=51$, $p=18121$ already has this property for the prescribed denominator $(p+51)/4$. After testing all characters, the remaining failure count is
$$
 O_c\left(\frac{X(\log\log X)^4}{(\log X)^{31/16}}\right).
$$

**Theorem 3.** For $c=11,23$ the following simpler rules are exact. Put
$$
 M=\frac{p+c}{c+1},\qquad M'=\frac{cp+1}{c+1},
$$
and take the pair $(a,b)$ from the table.

| $c$ | $(a,b)$ |
|---|---|
| $11$ | $(2,6)$ |
| $23$ | $(5,14)$ |

The first test fails precisely when the prime factors of $M$ satisfy at least one of the following conditions modulo $c$.

1. Every factor is a square.
2. Exactly one factor has class $a$ or $b$, and all the rest have class $1$.
3. Exactly one factor has class $a$, exactly one has class $b$, and all the rest have class $1$.

The second test fails precisely when $M'$ satisfies condition 1 or 3. In particular, if $(p/c)=-1$ then the first test can fail only in case 2, and $p$ itself has class $a$ or $b$.

### Relation to previous work

The signed-product criterion is classical. See [Dahan, Theorem 2.6 and Corollary 2.7](https://arxiv.org/pdf/2608.24035). His [second paper, Theorem 2.9 and Section 9, especially (155)](https://arxiv.org/pdf/2611.08717) develops the stabilizer method, treats $3$ and $7$ exactly, and gives important sufficient criteria at $11$ and $23$ from the forced divisors $3$ and $6$. [Zhihaojiang](https://aixiv.online/pdf/2611.00588) gives exact criteria for the second test at $7,15,23,31$, including the second-test assertion at $23$ in Theorem 3. Marangoni's [fixed-denominator preprint](https://www.academia.edu/176400926/The_Erd%C5%91s_Straus_equation_with_a_fixed_denominator_Divisor_criteria_and_quadratic_obstructions_with_reproducible_finite_searches) discusses saturation at $3,7,15$.

Math Discoveries proved an [upper bound for simultaneous fixed shifts](https://mathdiscoveries.org/static/papers/erdos-straus-type-ii/2026-12-06-v5/erdos-straus-type-ii-2026-12-06-v5-paper.pdf). For the first test, [Odd quadratic characters explain almost all failures of a prescribed Erdős–Straus denominator, Corollary 1.2](https://hexagonmath.org/pdf/2612.00589v2) bounds the failures left after order $2$ by $O_{c,\epsilon}(X/(\log X)^{7/4-\epsilon})$, with exponent $11/6-\epsilon$ for prime $c$. That work also gives a matching lower bound for the full single-shift failure set of order $X/(\log X)^{3/2}$. The results here distinguish further cases by exact low-index tests, use the square class of $N$ to restrict the residual factors, and retain explicit powers of $\log\log X$ in the sieve. We do not obtain matching lower bounds for the successive remainders.


## 1. Signed products and the stabilizer

For a positive integer $n$ coprime to $c$ write
$$
 D(n)=\Big\{\prod_{\ell\mid n,\ \ell\ {\rm prime}}\ell^{j_\ell}:
                  -v_\ell(n)\le j_\ell\le v_\ell(n)\Big\}\subseteq G.
$$
This set is a product of the triples $\{g^{-1},1,g\}$ for the prime factors, including repeated occurrences. It is the set of residues $d/n$ for $d\mid n^2$. The equation $c/N=1/y+1/z$ is equivalent to
$$
 (cy-N)(cz-N)=N^2
$$
with positive factors. Hence it has a solution if and only if $-1\in D(N)$. A divisor $d\mid N^2$ with $d/N\equiv-1\bmod c$ gives
$$
 y=(N+d)/c,\qquad z=(N+N^2/d)/c.
$$

Suppose that the test fails. Put
$$
 H=\{h\in G:hD(N)=D(N)\},\qquad A=G/H.
$$
As $1\in D(N)$, we have $-1\notin H$. Use additive notation in $A$, which has even order $2t$, and let $\tau$ be the image of $-1$. The sum $S$ of the projected sets $\{-g,0,g\}$ misses $\tau$ because $D(N)$ is a union of $H$-cosets. This sum has trivial stabilizer. Every partial sum has trivial stabilizer too, since its stabilizer would persist under further additions.

Let $r$ be the number of nonzero projections $g$, with multiplicity. Each has order at least four, since for order two or three its triple would be an entire nontrivial subgroup. Each triple with $g\ne0$ increases the cardinality of a partial sum by at least two. To see this, arrange each coset of $\langle g\rangle$ in cyclic order. In any nonempty coset still incomplete after adjoining the two neighbors of each occupied site, at least two new sites are gained, one at each end of a gap of length at least three. Some such coset must exist, since otherwise the new sum is a union of whole cosets. Consequently
$$
 1+2r\le |S|\le 2t-1,\qquad r\le t-1.                  \tag{1}
$$
This is also the elementary instance of Kneser's theorem underlying Dahan's criterion.

There is a useful stronger pointwise inequality. Let $J$ be a subgroup of $A$, let $s$ count the nonzero projections lying in $J$, and suppose at least one projection lies outside $J$. Then
$$
 r+s\le t-1.                                             \tag{2}
$$
If some projection outside $J$ has $2g\notin J$, one even has $r+2s\le t-1$. Indeed add the $s$ inside triples first, giving a subset $T\subseteq J$ of cardinality at least $1+2s$. For an outside $g$, the two translates $T\pm g$ avoid $T$ and are distinct because $2g\ne0$ and $T$ has trivial stabilizer. Their union has size at least $|T|+1$, or $2|T|$ when $2g\notin J$. The other $r-s-1$ nonzero projections add at least two points each. This proves both inequalities. For prime $c$, $H$ has odd order since $G$ is cyclic and $-1\notin H$. Taking $J$ to be the image of the squares shows that, in a failure with any nonsquare factor,
$$
 \#\{\text{nonsquare factors of }N\}
 +2\#\{\text{square factors of }N\text{ outside }H\}
 \le \frac{c-1}{2|H|}-1.                               \tag{3}
$$

Finally the sum of *all* factor projections, including multiplicity, lies in $2A$ since $N$ is a square modulo $c$. This last constraint matters for the classification.

When $t$ is even we can improve (1) to $r\le t-2$. Otherwise $r=t-1$ and equality holds in both inequalities in (1). The factors then generate $A$, since the sum has cardinality $2t-1>t$. Take any subgroup $J$ of index two in $A$. Some projection lies outside $J$, so by (2) none of the $r$ nonzero projections lies inside $J$. Their sum maps to the nonzero class of $A/J$ because $r$ is odd, contradicting membership in $2A$.

## 2. Low-index classification

If the quotient $A$ is cyclic of order $d=2t$, identify it with $\mathbb Z/d\mathbb Z$. The image of $-1$ is $t$, and the quotient map followed by $a\mapsto\exp(2\pi i a/d)$ is an odd character of order $d$. Conversely, any odd character with the listed values that prevent the signed products from attaining $-1$ proves failure, without computing the stabilizer.

For index $2$, all factors lie in $H$. For index $4$, (1) allows at most one nonzero projection. Its order would have to be four, contradicting membership of the total sum in $2A$. If $A$ has exponent two, a character into $\{\pm1\}$ separating $\tau$ from zero suffices. Otherwise the cyclic quotient supplies the order-four row.

For index $6$, $A$ is cyclic and every nonzero projection must have order six. Since their number is even and at most two, either all factors are killed by an odd quadratic character or exactly two primitive sixth roots occur. The latter case excludes the target $3$ because the signed sums of two classes in $\{\pm1\}$ lie in $[-2,2]\bmod 6$.

For index $8$, first consider noncyclic $A$. The exponent-two case again reduces to a quadratic character. In $A=C_4\times C_2$ the only possible nonzero projections have order four. Modulo $2A$ they lie in two independent classes. Each class occurs evenly often, so by (1) either there are no such factors or two lie in the same class. In the latter case the two projections agree up to sign, and their triples sum to a full subgroup of order four, impossible. With no nonzero projections, a character of order two or four taking $\tau$ to $-1$ gives an earlier row.

Now let $A=C_8$. Write $a(n)$ for the image of a unit $n$. We have
$$
 a(2)\in 2A.
$$
Indeed, the fourth power of the corresponding order-eight character is a product of Legendre symbols at primes $\ell\equiv1\bmod8$. This follows by the Chinese remainder theorem and cyclicity of the unit groups at odd prime powers. Only groups whose order is divisible by eight can have a local character of order eight, and each such prime has $(2/\ell)=1$.

The allowed nonzero projections are odd classes and $\pm2$. Any two classes in $\{\pm2\}$ give the forbidden $4$, and two odd classes from distinct inverse pairs also give $4$. There are evenly many odd classes, at most two. If there are two, their signed sums include both $2$ and $-2$, excluding any further nonzero projection. If there are none, a single class $\pm2$ cannot occur. In fact $a(N)=2(a(p)-a(2))$ or $-2a(2)$ is then divisible by four, since $p$ itself is a factor of $N$ in the first case. This gives exactly the order-eight row. Two equal odd classes up to sign cannot produce $4$.

For index $10$ we have $A=C_{10}$. Write each root of unity as a sign times a fifth root. There are evenly many negative signs and $r\le4$. With no negative signs an odd quadratic character suffices. If there are two, the only way to form a negative product is to use precisely one negative factor with exponent $1$ or $-1$. Two nonidentity positive factors would already produce every fifth root, since the two triples of size three in a group of order five intersect after any translation. With just one positive factor $w$, the two negative factors must have fifth-root parts outside $\{1,w,w^{-1}\}$, giving the second order-ten row. With no positive factors any pair of primitive tenth roots works. Finally if all four factors have negative signs, their fifth-root parts must be equal up to inversion. Otherwise one inverse pair occurs at least twice and the other at least once. By choosing signs of the exponents we can give two of the fifth-root parts the same value $w$ and a third the value $w^{-2}$, thereby producing $-1$. Four factors from a single inverse pair do exclude $-1$, since an odd signed sum of at most four units $\pm1$ is never divisible by five. This proves Theorem 1.


## 3. Counting the residual failures

We give a simultaneous sieve statement. Choose any fixed finite list of distinct forms $F_i(p)$ from $K_c$ and $L_c$, allowing the shifts $c_i$ to vary. Fix subgroups $H_i$ of indices $d_i$ in their respective unit groups and nonnegative integers $b_i$. Suppose that at most $b_i$ prime factors of $F_i(p)$ lie outside $H_i$. Then the number of such primes $p\le X$ is
$$
 \ll \frac{X(\log\log X)^b}{(\log X)^\kappa},
 \qquad
 b=\sum_i b_i,\qquad
 \kappa=1+\sum_i (1-1/d_i),                              \tag{4}
$$
where the implied constant can depend on the fixed data.

To verify this, omit the finitely many primes $\ell$ dividing $2\prod_i c_i$ or at which the roots of $p$ and the forms $4F_i(p)$ coincide. Also omit all primes at most one more than the number of forms. The remaining roots are distinct because the rational roots $0,-c_i,-1/c_i$ of the respective linear polynomials are distinct. Take
$$
 Y=X^{1/(2(b+4))}.
$$
The primes $p\le Y$ may be counted trivially. For $p>Y$ and each $i$, record the product $h_i$ of all distinct nonomitted primes $\ell\le Y$ outside $H_i$ dividing $F_i(p)$. Then $h=\prod h_i$ is squarefree with at most $b$ factors, and $p$ belongs to a single residue class modulo $h$. For each nonomitted $\ell\le Y$ not dividing $h$, exclude the root $0$ and the roots of $4F_i$ for those $i$ with $\ell\notin H_i$. Thus the number of excluded classes is
$$
 \nu_\ell=1+\#\{i:\ell\bmod c_i\notin H_i\}<\ell.
$$
This remains the number of excluded classes in the variable parametrizing the progression modulo $h$.

Write $P$ for the product of the sieving primes and take
$$
 B(Y)=\sum_{\substack{d\le Y\\ d\mid P}}
               \prod_{\ell\mid d}\frac{\nu_\ell}{\ell-\nu_\ell}.
$$
The [Selberg upper-bound sieve, Lemma 29 and Theorem 30 in Tao's notes](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) bounds the count for the recorded tuple by
$$
 \frac{X/h+1}{B(Y)}+O(Y^4).
$$
Indeed the Selberg weights on $d\le Y$ have absolute value at most one. For each pair $d,e$ the counting error is at most $\prod_{\ell\mid [d,e]}\nu_\ell\le [d,e]\le Y^2$, where $[d,e]$ is the least common multiple.

For completeness $B(Y)\gg (\log Y)^\kappa$ uniformly in the records. Restrict its Euler product first to $\ell\le Y^\theta$ for a small fixed $\theta>0$. Normalizing the product to total mass one, the average $\log d$ is
$$
 \sum_{\substack{\ell\le Y^\theta\\\ell\mid P}}
                     \nu_\ell\frac{\log\ell}{\ell}
 \le (1+\#\{i\})(\theta\log Y+O(1)).
$$
Choose $\theta$ so this is at most $\tfrac12\log Y$ for large $Y$. At least half the mass then lies at $d\le Y$. The product itself is $\gg(\log Y)^\kappa$ by Mertens' theorem in fixed progressions, since each $H_i$ occupies a fraction $1/d_i$ of the units and removing the primes dividing $h$ costs only a bounded factor.

Summing $1/h$ over all records costs $O((\log\log Y)^b)$ by the harmonic sum over primes. There are $O(Y^b)$ records, so the summed error is $O(Y^{b+4})=O(X^{1/2})$. This proves (4).

For a failure take the stabilizer $H$ above, of index $d$. It is one of finitely many subgroups for fixed $c$. The factor bound for $F_i$ is at most $d/2-1$ by (1), improved to $d/2-2$ when $4\mid d$. Hence at index $d$ the denominator exponent in (4) is $2-1/d$, with the smallest remaining index giving the weakest saving. For prime $c$, the order of $G$ is $2\bmod4$, so the possible indices start at $2,6,10,14$. For the first test at a nonsquare $p$, the obligatory factor $p$ of $N$ lies outside $H$ and uses one of the exceptions. Applying (4) proves Theorem 2.

As a further consequence, if $c>3$ is prime and $s$ is the least prime divisor of $(c-1)/2$, then after the quadratic test the estimate for either shift is
$$
 O_c\left(\frac{X(\log\log X)^{s-1}}{(\log X)^{2-1/(2s)}}\right),
$$
since the next possible index is at least $2s$.


## 4. Two missing squares

Here is a general observation giving Theorem 3. Let $c\equiv3\bmod4$ be prime, let $Q$ denote the squares in $G$, and suppose for some $U$ that
$$
 D(U)=Q\setminus\{w,w^{-1}\}
$$
where $w$ has order at least five. Every nonsquare is the negative of a square. Let $V$ be coprime to $c$. Then $-1\notin D(UV)$ if and only if either every prime factor of $V$ lies in $Q$, or all nonidentity prime factors of $V$ lie in $\{-w,-w^{-1}\}$ and their number, with multiplicity, is one or two. Here and below a nonidentity factor means one with residue different from $1$.

Indeed if there is a nonsquare factor $-v$ then $v$ must be a missing square. A further nonidentity square factor $u$ would give three distinct values $v,vu,v/u$ since $Q$ has odd order. At least one of the three is not missing, giving the desired product $-1$. Three nonsquare factors would give $-w^3$ after choosing orientations, and $w^3$ is not missing. Conversely, with only one or two nonsquare factors in the stated pair and all other factors of $V$ equal to $1$ modulo $c$, the only possible nonsquare signed products from $V$ lie in that same pair. This proves the observation.

For $c=11,23$, put $U=(c+1)/4$. Direct multiplication gives the following table.

| $c$ | $U$ | $D(U)$ | Missing squares |
|---|---|---|---|
| $11$ | $3$ | $1,3,4$ | $5,9$ |
| $23$ | $6$ | $1,2,3,4,6,8,12,13,16$ | $9,18$ |

For the first test use $V=pM$ since $K_c=UM$. We have $p\equiv M\bmod c$. If $M$ has a single nonidentity factor, from the exceptional pair, then $p$ supplies a second copy of its class. If there are two factors from the pair then they must be inverse to each other, since $p$ must have class $1$ in this case. For the second test take $V=M'$, which is always $1\bmod c$. This forces two inverse factors in the exceptional case. Theorem 3 follows. In particular (4) bounds first-test failures outside the square condition by
$$
 O_c\left(\frac{X(\log\log X)^2}{(\log X)^{2-1/(c-1)}}\right)
$$
at these two shifts. The fixed factors of $U$ can be omitted from the sieve because there are only finitely many of them. A nonsquare $p$ allows the power of $\log\log X$ to be reduced to one.

For $c=15$ one can check the corresponding exact quadratic criterion directly. Both $K_c$ and $L_c$ are even. The subgroup $Q=\langle2\rangle=\{1,2,4,8\}$ has index two and avoids $-1$. Since $D(2)=Q\setminus\{4\}$, any failure with a prime factor outside $Q$ requires every outside factor to have residue $-4=11\bmod15$. Every remaining factor after removing one $2$ must then be $1$ or $11$ modulo $15$. Indeed any other element of $Q$ would supply the missing square in $D(2)$ by multiplication. Thus $N\equiv 2$ or $7\bmod15$, neither a square, a contradiction. Each test therefore fails exactly when all its corresponding factors lie in $Q$.

### Realizing the same criterion at larger prime shifts

For every prime $c\ge11$ congruent to $3\bmod4$ there is some $U$ coprime to $6c$ for which $4U\equiv1\bmod c$ and the two-missing-squares observation applies. Thus one may obtain the same classification for the first test on a progression $p\equiv-c\bmod 4U$, using $M=(p+c)/(4U)$, and for the second on $cp\equiv-1\bmod4U$, using $M'=(cp+1)/(4U)$. Both progressions are compatible with $p\equiv1\bmod24$ and contain infinitely many primes. These progressions need not realize all the exceptional patterns.

To construct $U$, let $m=(c-1)/2$, $r=(m-3)/2$ and let $d$ be the index of the subgroup generated by $1/4$ in the cyclic group $Q$ of order $m$. The order of $4$ is at least five, since it is odd and $c$ does not divide $4^3-1=63$. Therefore $d\le m/5$. Choose $e=d$ for $r$ odd and $e=2d$ for $r$ even. We have $e\le r$ when $m\ge15$. For the smaller possibilities $m=5,9,11$ the inequality follows directly since $d=1$. Also $\gcd(e,m)=d$. There exists a generator $g$ of $Q$ with $g^e=1/4$, since in a cyclic group the automorphisms act transitively on elements of the same order. Choose $r$ signs $\pm1$ adding to $e$ and choose $r$ corresponding primes in the classes $g^{\pm1}\bmod c$, avoiding $2,3$, by Dirichlet's theorem. For their product $U$ we have
$$
 U\equiv g^e,\qquad D(U)=\{g^i:-r\le i\le r\}.
$$
The only missing squares are $g^{\pm(m-1)/2}$, both of order $m$, proving the assertion.


## 5. The first failures invisible in every cyclic quotient

For any character $\chi$ of $G$, the inequality $\chi(-1)\notin\chi(D(N))$ certifies failure. Even characters can never certify, because $1\in D(N)$. This test allows every possible pattern in the character's image, including the low-order ones above. Equivalently it tests the projections onto every cyclic quotient of $G$.

**Theorem 4.** For either choice of $N$, the least possible index $[G:H]$ among failures missed by all such character tests is $16$. Each of the two minima is attained at $c=51$. For fixed $c$ the number of failures left after all these tests is
$$
 O_c\left(\frac{X(\log\log X)^4}{(\log X)^{31/16}}\right).
$$

**Proof.** If $A=G/H$ is cyclic the quotient map itself supplies a character detecting the failure. Theorem 1 treats the potentially noncyclic cases of order $4$ and $8$. The only other noncyclic case of even order below $16$ is
$$
 A=C_2^2\times C_3.
$$
Write $\tau=(v,0)$ where $0\ne v\in C_2^2$. Every nonzero projection has order six and hence is of the form $(a,\pm1)$ for some $a\ne0$. Both of the two possible $a$ outside $\{0,v\}$ cannot occur, since their sum is $v$ and signs could be chosen to cancel the $C_3$ coordinates. If $v$ does not occur as an $a$, a linear functional on $C_2^2$ taking $v$ to $1$ and killing all occurring $a$ gives an odd quadratic obstruction. Otherwise the occurring $a$ are $v$ and at most one other value $u$. Each occurs evenly often since their sum is zero in $C_2^2$. But three factors with $a=v$ would already give $\tau$, as would one factor with $a=v$ and two with $a=u$, by making all three $C_3$ signs agree. Thus there are just two nonzero projections, both with $a=v$. Projecting to $C_2\times C_3$ by sending $v$ to $1$ in the first component gives the order-six test. This proves the index lower bound.

For equality take $c=51$ and the following two examples.

| Test | $p$ | Prime factors of $N$ | Residues of the factors modulo $51$ |
|---|---|---|---|
| $N=pK_c$ | $18121$ | $7,11,59,18121$ | $7,11,8,16$ |
| $N=L_c$ | $93481$ | $7,11,23,673$ | $7,11,23,10$ |

All primality claims can be checked by trial division up to $305$. In both cases
$$
 G\setminus D(N)=\{35,50\}=-\{1,16\}.
$$
For an explicit verification of the signed products in the two rows, the following Python code uses only the listed small residues.

```python
from math import gcd

units = {i for i in range(51) if gcd(i, 51) == 1}
for factors in ((7, 11, 8, 16), (7, 11, 23, 10)):
    signed = {1}
    for a in factors:
        signed = {x * pow(a, j, 51) % 51
                  for x in signed for j in (-1, 0, 1)}
    assert units - signed == {35, 50}

```

Consequently $H=\{1,16\}$, of index $16$. The quotient is $C_2\times C_8$, since under reduction modulo $3$ and $17$ the class $16$ is $(1,-1)$. Any character certifying failure would have its kernel contained in $H$, as the entire negative of that kernel would need to avoid $D(N)$. Then $G/H$ would be a quotient of a cyclic group, which is impossible.

For the estimate only noncyclic $A$ of order $16$ needs further analysis. We show $r\le4$. If $r\ge5$, then $|S|\ge11$ by (1), so the projections generate $A$. Take any surjection $A\to C_2^2$, which exists by the structure theorem for finite abelian groups. Consider the three inverse images $J_i$ of the subgroups of order two. Write $s_i$ for the number of nonzero projections in each $J_i$. By (2), $s_i\le7-r$ and $r-s_i$ is even since the total projection belongs to $2A$. For $r\ge5$ this implies $s_i\le1$. Yet $\sum_i s_i\ge r$, a contradiction. Thus (4) gives the asserted estimate at index $16$, and all larger indices give strictly larger logarithmic exponents. This proves Theorem 4.
