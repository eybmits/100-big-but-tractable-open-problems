[Session](README.md) · [Technical notebook](notes.md) · [Witness check](filtered.py) · [Threshold check](threshold.py)

# The first failure of a filtered Erdős–Straus comparison

**Result.** The smallest cutoff at which the comparison below can fail is **31**. One counterexample is

$$
 p=12\,652\,397\,835\,823\,190\,028\,869,\qquad
 N_{\rm I}(31;p)=8,\qquad N_{\rm II}(31;p)=9.
$$

This is a statement about counting decompositions. The prime in the example has at least 17 decompositions. The result has no implication that a prime lacking a decomposition exists.

## The question

For a prime $p>5$ with $p\not\equiv1\bmod8$, count unordered solutions in positive integers of

$$
 \frac4p=\frac1x+\frac1y+\frac1z .
$$

Type I has exactly one denominator divisible by $p$. Take $x$ to be the smaller of the two others and put $\delta=4x-p$. Type II has exactly two denominators divisible by $p$. Write them as $pY,pZ$ with $Y\le Z$, and put $\delta=4Y-1$. In each type $N(X;p)$ counts those with $\delta\le X$.

[Xinyang Jiang, arXiv:2609.09204v1, §9.6, Conjecture 9.5](https://arxiv.org/pdf/2609.09204v1#page=28) asked whether $N_{\rm I}(X;p)\ge N_{\rm II}(X;p)$ for every such $p$ and every $X\ge1$. The author [withdrew the preprint on 13 September 2026](https://arxiv.org/abs/2609.09204) citing errors without identifying them there. We address the precise statement in version 1 as a standalone mathematical question. We do not infer why the paper was withdrawn or whether the author already knew of a failure. The **unfiltered** comparison of total counts in §1 is a different question.

## Two exact layer counts

For the divisor method see [Bradford, *Integers* 25 (2025), A54, Propositions 1 and 3](https://math.colgate.edu/~integers/z54/z54.pdf#page=2). In (I) below the complementary divisor $x^2/d$ corresponds to Bradford's choice. Formula (II) fixes the smaller multiple of $p$ instead. We give both derivations to make the filter and ordering explicit.

Suppose first $p>31$ and $0<c\le31$. Only $c\equiv-p\bmod4$ is possible for Type I. Put $x=(p+c)/4$. The exact count at $\delta=c$ is

$$
 \#\{d\mid x^2: 4d\equiv-1\bmod c\}.
 \tag{I}
$$

Indeed, write the other denominators as $y,z$, with $p\mid y$, $p\nmid z$. Then

$$
 (cy-px)(cz-px)=p^2x^2.
$$

Both factors are positive and the second is prime to $p$. The first must be $p^2d$ with $d\mid x^2$. Its congruence reduces to $4d\equiv-1\bmod c$ since $p\equiv4x\bmod c$ and $(p,c)=1$. Conversely, for each such $d$ take

$$
 y=\frac{px+p^2d}{c},\qquad z=\frac{px+x^2/d}{c}.
$$

The second numerator is divisible by $c$ as well, by the product identity and $(px,c)=1$. We have $p\mid y$, $p\nmid z$, and $z>x$ because $p>c$. Thus $x$ is the prescribed smaller denominator and this is a bijection.

For Type II put $c=4Y-1$. Its layer count is

$$
 \#\{d\mid Y^2: pd\equiv-Y\bmod c,\quad Y+pd\ge cY\}.
 \tag{II}
$$

In fact $(cx-pY)(cZ-Y)=pY^2$, where $x$ now denotes the denominator prime to $p$. Since $p\nmid x$, the second factor must be $pd$ with $d\mid Y^2$. Conversely, take

$$
 Z=\frac{Y+pd}{c},\qquad x=\frac{pY+Y^2/d}{c}.
$$

The congruence gives integrality of both, as $(Y,c)=1$. Here $Y<p$, so $p\nmid x$. The inequality is exactly $Z\ge Y$, and counts a tie once. It is automatic for $p>31^2$.

## An explicit reversal at 31

The displayed prime is $5\bmod8$, so both lists have the same possible layers. Each row gives the entire factorization of $x$ in the form $h$ times a prime $q$, and the count in each layer. The last column lists the divisors in (II).

| $c$ | $h$ | Prime $q$ | Type I | Type II | $d$ in (II) |
| ---: | ---: | ---: | ---: | ---: | --- |
| 3 | 2 | 1581549729477898753609 | 3 | 1 | 1 |
| 7 | 3 | 1054366486318599169073 | 0 | 1 | 1 |
| 11 | 20 | 158154972947789875361 | 3 | 1 | 3 |
| 15 | 1 | 3163099458955797507221 | 1 | 1 | 4 |
| 19 | 18 | 175727747719766528179 | 0 | 1 | 25 |
| 23 | 1463 | 2162063881719615521 | 0 | 1 | 4 |
| 27 | 104 | 30414417874574976031 | 1 | 1 | 7 |
| 31 | 75 | 42174659452743966763 | 0 | 2 | 2, 64 |
| **Total** | | | **8** | **9** | |

For example at $c=31$ we have $Y=8$, $p\equiv-4\bmod31$ and $Y^2=64$. The divisors $2$ and $64$ are both $2\bmod31$. In (I), $x=3\cdot5^2q$ and none of the $3\cdot5\cdot3=45$ divisors of $x^2$ is $23\bmod31$. This last layer takes the filtered difference from $+1$ to $-1$.

The [certificate](primality.json) gives a complete factorization of $n-1$ and a base $g$ for each prime used, recursively down to $2$. The [verifier](filtered.py) checks $g^{n-1}=1\bmod n$ and $g^{(n-1)/r}\ne1\bmod n$ for every prime $r\mid n-1$. Consequently $g$ has order $n-1$ and $n$ must be prime. It then enumerates all the divisors, reconstructs the triples and checks the cleared equations, types, filters and uniqueness. All integers are read exactly. No probable-prime assumption is involved.

## Why no smaller cutoff can fail

As $X$ increases the difference can only decrease at $X=4Y-1$. Below 31 these are $3,7,11,15,19,23,27$. At the $j$-th of these points Type I has accumulated the layers $c=4i-(p\bmod4)$ for $1\le i\le j$. We compare one such layer at a time with the Type II layer $f=4i-1$.

For $p>31$ set $x=(p+c)/4$, $h=(x,60)$ and $q=x/h$. If $q\nmid h^2$, all the integers

$$
 d q^k,\qquad d\mid h^2,\quad k=0,1,2
$$

are distinct divisors of $x^2$. A collision between two different exponents would force $q$ to divide one of the $d$'s. Restrict (I) to these divisors to obtain a lower bound. Drop the inequality in (II) for an upper bound.

For each of the 48 permitted unit classes $a$ modulo $240$, $h$ is fixed by $a,c$. The residue of $q$ modulo $c$ is determined by $p(4h)^{-1}$ since $(4h,c)=1$. For $c=1$ the congruence is automatic. To bound the difference of the two layer counts from below, minimize the restricted count in (I) minus the relaxed count in (II) over

$$
 r\bmod\operatorname{lcm}(240,c,f),\qquad r\equiv a\bmod240,\qquad (r,cf)=1
$$

using $r$ in place of $p$ in both congruences. We sum these minima up to each $j$. Allowing different minimizing residues in different layers can only lower the bound.

If $q\mid h^2$ in any layer, then $x\mid 60^3$. Thus it suffices to check additionally every eligible prime $p>31$ of the form $4x-c$ with $x\mid 60^3$ and $1\le c\le27$ odd. This gives 229 primes. Use all divisors in (I) and keep the relaxed (II). Finally, for the seven eligible primes through 31, enumerate the ordered-by-size denominators $u\le v\le w$ directly. We have $p/4<u\le3p/4$, $u\le v\le2/(4/p-1/u)$, and $w$ is then uniquely determined if it exists.

The [finite reduction](threshold.py) gives the following lower bounds on the running difference. Each entry is the minimum over the indicated row, so zero is sufficient.

| Inputs | 3 | 7 | 11 | 15 | 19 | 23 | 27 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Primes through 31 | 2 | 2 | 1 | 1 | 1 | 1 | 1 |
| $3\bmod8$, 16 classes | 3 | 9 | 8 | 8 | 8 | 7 | 7 |
| $5\bmod8$, 16 classes | 2 | 1 | 2 | 0 | 2 | 1 | 1 |
| $7\bmod8$, 16 classes | 9 | 10 | 12 | 11 | 11 | 10 | 10 |
| Exceptional primes | 2 | 1 | 2 | 1 | 2 | 2 | 2 |

This proves the assertion for every real $1\le X<31$. The example above establishes sharpness in $X$. We have not minimized $p$.

## How to verify and how the example was found

From this directory use Python 3.10 or later with assertions enabled.

~~~sh
python3 filtered.py --triples
python3 threshold.py
~~~

For discovery we first tested 1,392,974 eligible primes between 6,000 and 30 million up to filter 2,047 without finding a failure. The successful approach was to choose residues that make the small factors of each $x$ predictable, with one large prime cofactor remaining, and make (II) especially productive. In particular $p\equiv-4\bmod31$ gives the double hit in the last row. We found

$$
 a=118429949021669,\qquad M=144403552893600,\qquad p=a+Mt.
$$

Here $M=\operatorname{lcm}(1,\ldots,31)\cdot 2$. The linear forms $(p+c)/\gcd(a+c,M)$ for $c=0,3,7,\ldots,31$ are exactly $p$ and the eight cofactors in the table. The [optional search sieve](constellation.cpp) strikes out values of $t$ for which one of those nine forms has a prime divisor through 8,000. For example, compile with `c++ -O3 -std=c++17 constellation.cpp -o constellation` and run `./constellation 0 87618328` to include the hit $t=87\,618\,327$. Only the resulting certificate and finite comparison are needed for the proof.

## A conditional extension to arbitrarily large discrepancies

The counterexample and the minimum cutoff just proved are unconditional. An [unconditional construction](discrepancy.md) also gives an unbounded ratio in each of the three allowed classes. The argument here controls the individual layers much more closely. Assuming [Dickson's conjecture](conditional.md), **each** residue class $3,5,7\bmod8$ has infinitely many primes $p$ for each sufficiently large cutoff $K$ with

$$
 N_{\rm I}(K;p)\ll 1,\qquad N_{\rm II}(K;p)\gg K/\log K .
$$

The constants are independent of $K$. In fact we can make every Type I layer beyond an absolute constant vanish up to $K$ and prescribe a set of Type II layers near $K$. The ratio $N_{\rm II}/N_{\rm I}$ is unbounded on this hypothesis. The denominator of this ratio is positive by (I) at $c=1$ for $p\equiv3\bmod4$, and by $d=2$ at $c=3$ for $p\equiv5\bmod8$. We arrange simultaneous primes only after the finite set of layers is fixed. Here (I) and (II) apply verbatim throughout $c\le K$ since we choose $p>K^2$.

### Choosing the residues

Take a parameter $1\le\theta\le K$ of the indicated parity. Use a power of each prime $\ell\le K$ exceeding $16K^2$. The following table specifies the residue of $p$ at the power of two, the set $\mathcal R$ of selected primes $r$ in $(2K/3,K]$ and the residue of $p$ at the power of each selected prime. At all remaining odd prime powers use residue $1$.

| $p\bmod8$ | Residue at two | $\theta$ | Selected $r$ | Residue at $r$ | Type I shifts $c$ |
| --- | --- | --- | --- | --- | --- |
| 5 | $1+4\theta$ | odd | $7\bmod8$ | $-2$ | $4m-1$ |
| 3 | $3+4\theta$ | even | $15\bmod16$ | $-4$ | $2m-1$, $m$ odd |
| 7 | $3+4\theta$ | odd | $15\bmod16$ | $-4$ | $2m-1$, $m$ odd |

For $c\le K$ a Type I shift, no selected prime divides $p+c$. In the first row the first possible $c\equiv2\bmod r$ with $c\equiv3\bmod4$ is $2+3r>K$. In the other rows the first possible $c\equiv4\bmod r$ with $c\equiv1\bmod4$ is $4+3r>K$.

Every selected prime is greater than $m$, since $m\le(K+1)/2$. Thus for $x_c=(p+c)/4$ its full part supported at primes through $K$ is

$$
 h_c=2^k\frac m{2^{\operatorname{ord}_2 m}},
 \quad k=
 \begin{cases}
 \operatorname{ord}_2(m+\theta)&c=4m-1,\\
 \operatorname{ord}_2((m+1)/2+\theta)& c=2m-1.
 \end{cases}
$$

Write $p$ as a linear form in the progression parameter. Dickson's conjecture applies to $p$ and all $q_c=x_c/h_c$. These integral linear forms have positive slopes and distinct roots. No prime through $K$ divides any of the values. Each larger prime excludes at most one class per form, fewer in total than that prime. Choose simultaneous prime values with $p>K^2$ and all $q_c>K$.

In (II) at $c=4Y-1$ write $d/Y=u/v$ in lowest terms, so $uv\mid Y$. Off $\mathcal R$ we have $p\equiv1\bmod c$ since a selected prime cannot divide a different odd $c\le K$. This forces $c\mid u+v$, impossible since $u+v\le Y+1<c$. At a selected shift $r$ take $a=2$ in the first row and $a=4$ in the others. Here $au\equiv v\bmod r$. Since $au\le4Y=r+1$, one possibility is $au=v$, giving $(u,v)=(1,a)$ and $d=Y/a$. This always works since $a\mid Y$. The only other possibility is $a=4$, $u=Y$, $v=1$, giving $d=Y^2$. Thus $N_{\rm II}$ is exactly $|\mathcal R|$ in the first row and $2|\mathcal R|$ in the others. The prime number theorem for the two fixed progressions gives the lower bound. We can replace $\mathcal R$ by any subset of the prescribed primes if we just want the exact layer pattern.

### Removing even $m$

This case occurs only for $p\equiv5\bmod8$. Then $k=0$ and $h_c$ is odd. Every prime $\ell\mid h_c$ has Jacobi symbol $(\ell/c)=1$ by reciprocity since $-c\equiv1\bmod\ell$. If $c$ is not in $\mathcal R$, then $p\equiv1\bmod c$ since a selected prime cannot divide a different odd $c\le K$. Thus $(q_c/c)=1$ too, and (I) has no solution because $(-1/c)=-1$. At $c=r\in\mathcal R$ a divisor in (I) using an even exponent of $q_c$ is excluded by the same sign. An odd exponent would require $2d\equiv h_c\bmod r$ for some $d\mid h_c^2$. Writing $d/h_c=u/v$ in lowest terms gives $uv\mid h_c$, so $2u\equiv v\bmod r$. This is impossible since $u,v$ are odd and $2h_c<r$.

### A counting lemma

For fixed $b\in\{2,4\}$ and $A\ge1$ integral, consider all $m$ with

$$
 Au+v=t(bm-1),\qquad m=uvw
$$

for some positive integers $u,v,w,t$. For any $\eta>0$ there are $O_\eta(A^{2/5+\eta})$ such $m$, each $O(A^2)$.

Indeed, set $s=(v+t)/u=bvtw-A$, $h=uw$, $x=\min(v,t)$ and $y=\max(v,t)$. We have $vtw\le 2A$. For $b=4$ this follows from $s\le v+t\le2vtw$. For $b=2$ and $\max(v,t)\ge2$ use $v+t\le3vt/2$. When $v=t=1$, $2w\le A+2$ suffices. Thus

$$
 xsh=x(x+y)w\le 2vtw\le4A,\qquad m=hv\ll A^2 .
$$

Set $U=A^{2/5}$. If $s\le U$, fix $s$ and factor $vtw=(A+s)/b$. The value of $u$ follows. If $h\le U$, fix $h$, choose $u\mid h$ and factor

$$
 (bhv-1)(bht-1)=bhAu+1 .
$$

In the remaining case $x\min(u,w)\le x\sqrt h\le4A/(s\sqrt h)\le4U$. Thus fix either $(x,u)$ or $(x,w)$ with product at most $4U$. There are $O(U\log(2U))$ possible pairs. With $x,u$ fixed use

$$
 (buwx-1)y=Au+x
$$

to determine $y$ as a divisor and then $w$. With $x,w$ fixed the integer $buwx-1$ divides $A+bwx^2$, by multiplying the equation by $bwx$. This determines $u$ and then $y$ for each divisor. All integers being factored are polynomially bounded in $A$, so the usual divisor bound with any sufficiently small exponent proves the lemma.

### Choosing the power of two

For odd $m$, write $c=bm-1$ and $h_c=2^k m$. We have $p\equiv1\bmod c$ in all rows. In the first row $c\equiv3\bmod8$, so it is not selected. In the other rows $c\equiv1\bmod4$, also excluding selection. A selected prime has no other odd multiple up to $K$.

If $D\mid x_c^2$ satisfies (I), the complementary divisor does too since $4x_c\equiv1\bmod c$. We can therefore assume $D=d$ or $d q_c$ with $d\mid h_c^2$. Respectively $(4/b)d/m$ or $d/h_c$ is $-1\bmod c$. Reducing, and inverting the ratio when needed, gives

$$
 2^i u+v=t(bm-1),\qquad uv\mid m,\qquad 0\le i\le2k+1.
$$

Here $u,v$ are the numerator and denominator of the odd part of the ratio. This also applies at $c=1$, where the congruence is automatic.

Choose $\theta$ uniformly from the permitted parity. For each fixed $m$ and $j\ge0$ the probability of $k\ge j$ is $O(2^{-j})$, by counting one residue class and using $2^k\le2K$. Consequently

$$
 \mathbb E[(2k+1)\mathbf 1_{2k+1\ge i}]\ll (i+1)2^{-i/2}.
$$

Apply the lemma for each $A=2^i$ before choosing $\theta$. Each candidate $m$ contributes at most $3(2k+1)\tau(m^2)\ll_\eta(2k+1) A^\eta$ solutions by (I). Weight each contribution by $m^{1/100}\ll A^{1/50}$. Summing with the necessary condition $2k+1\ge i$, the expected upper bound for the **weighted** Type I count is

$$
 \ll_\eta \sum_{i\ge0}(i+1)2^{(2/5+2\eta+1/50-1/2)i}\ll1
$$

for $\eta=1/100$. This upper bound uses only the chosen congruences. There is therefore a choice of $\theta$ giving bounded weighted count for all the simultaneous primes furnished by Dickson's conjecture in that progression. In particular every contributing $m$ is bounded by an absolute constant. This proves the conditional extension.
