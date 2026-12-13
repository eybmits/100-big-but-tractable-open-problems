[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Simultaneously prescribing prime-square shifts and prime Type II moduli

The least shift in the three-term problem at prime squares is unbounded, even on an explicit sparse family of primes which fail at shift three. The family has a solution at the prime as well. This disproves the bounded-shift conjecture for prime squares in the [solver repository](https://github.com/GUINEA-PIG-TRENCH/erdos-straus-solver/blob/master/CONJECTURE.md). It leaves the original Erdős–Straus question open.

## Statement

For an odd square $n$ and a positive $c\equiv3\pmod4$, say that $c$ works if $(n+c)/4$ is one of the three denominators for $4/n$. For a prime $p$, call $c$ a Type II witness modulus if

$$
at\mid(c+1)/4,\qquad c\mid pt+a
$$

for some positive $a,t$. This is [Dahan's divisor criterion](https://arxiv.org/abs/2608.24035), Theorem 3.9(ii), in the notation of [Murakami](https://hexagonmath.org/2612.00768v1). The modulus usually differs from the shift for $p$.

**Theorem.** Fix an integer $B\ge7$ and any subset $S$ of the primes $q\equiv3\pmod4$ with $q>3$ and $B/5<q\le B$. There are infinitely many primes $p>B$, $p\equiv1\pmod{24}$, with the following simultaneous properties.

1. For each integer $j\ge1$, the shifts $c\le B$ that work for $n=p^{2j}$ are exactly the members of $S$.
2. The Type II witness moduli $c\le B$ for $p$ are exactly the members of $S$.
3. The prime $p$ itself has a three-term solution. In fact one can require any prescribed finite list of shifts greater than $3$ to work at $p$ simultaneously.

One may additionally require that $(p+3)/4$ have only prime divisors $1\bmod 3$, so that shift three fails for $p$. With shift seven among the prescribed successes, the least shift for the prime is then exactly seven. With these restrictions there are $\gg X/(\log X)^{3/2}$ such primes up to $X$ for all sufficiently large $X$, with the constant allowed to depend on all fixed data.

Taking $B=q$ and $S=\{q\}$ prescribes the common least value as **any prime $q\equiv3\bmod4$, $q>3$**. In the case $S=\varnothing$, one can arrange that the common least value is any such prime larger than $B$.

## Proof

Use the Jacobi symbol with odd positive denominator. For $c\equiv3\bmod4$, $w$ odd, $(w,c)=1$, every prime $r$ dividing $(w^2+c)/4$ satisfies

$$
\left(\frac r c\right)=1.
$$

Indeed $r$ is coprime to $c$. For odd $r$, quadratic reciprocity gives $(r/c)=(-c/r)=(w^2/r)=1$. For $r=2$, the divisibility forces $c\equiv7\bmod8$. This argument includes $w=1$.

Suppose $n=p^{2j}$ with $p>B$, $c\le B$ and $x=(n+c)/4$. The residual fraction is $c/(nx)$, with $(c,nx)=1$. A completion would give $(cy-nx)(cz-nx)=(nx)^2$, both factors positive. But every divisor of $x$ has Jacobi symbol $+1$ modulo $c$, by the lemma with $w=p^j$. If $(p/c)=1$, every divisor of $(nx)^2$ has symbol $+1$, whereas $cy-nx$ has symbol $(-1/c)=-1$. Thus success requires $(p/c)=-1$.

The same necessary condition holds for Type II witness moduli, as in [Murakami, §2](https://hexagonmath.org/pdf/2612.00768v1). If $at\mid(c+1)/4$, the lemma with $w=1$ gives $(at/c)=1$, so $pt\equiv-a\bmod c$ implies $(p/c)=(-at/c)=-1$.

If $S$ is empty, choose a prime $Q>B$, $Q\equiv3\bmod4$, and put $T=\{Q\}$. Otherwise put $T=S$. Write $L=\max(B,\max T)$. Impose

$$
p\equiv1\pmod{24},\qquad
p\equiv
\begin{cases}
-1\pmod r & r\in T,\\
1\pmod r & r\notin T
\end{cases}
\qquad (5\le r\le L,\ r\text{ prime}).
$$

The Chinese remainder theorem and Dirichlet's theorem give infinitely many primes $p>L$ satisfying these conditions. Any $c\equiv3\bmod4$ with $c\le L$ divisible by $q\in T$ has $c/q\equiv1\bmod4$ and $c/q<5$, hence $c=q$. Every other $c$ in the range has $(p/c)=1$ by multiplicativity, excluding both kinds of success.

For $q\in T$, put $v=(p+1)/q$, $h=(q+1)/4$. The Type II criterion holds with $a=t=1$. The prime and all its even powers have the explicit solutions

$$
\frac4p=\frac1{hv}+\frac1{ph}+\frac1{phv},\qquad
\frac4{p^{2j}}=\frac1x+\frac1{p^{2j-1}xv}+\frac1{p^{2j}xv},
\qquad x=\frac{p^{2j}+q}4.
$$

For each prescribed shift $d>3$, $d\equiv3\bmod4$, take a distinct prime $r_d>\max(L,d)$ with $r_d\equiv-1\bmod d$. Impose $p\equiv-d\bmod r_d$ as well. This is compatible by the Chinese remainder theorem. Now $x_d=(p+d)/4$ is divisible by $r_d$, so $px_d(r_d+1)/d$ and $px_d(r_d+1)/(dr_d)$ complete the solution. Even when $d$ is smaller than every Type II witness modulus in the construction, this is a Type II solution at shift $d$.

The additional restriction follows from [Fuchs, Hsu, Rickards, Schindler and Stange, Theorem 1.1](https://arxiv.org/abs/2504.20289) applied to $f(X,Y)=X^2+XY+Y^2$, $D=-3$, $A=-3$, $B_{\rm form}=4$ and the progression modulo $m=\big(\prod_{5\le r\le L,\ r\ {\rm prime}} r\big)\prod_d r_d$ specified above. The leading coefficient is $1$, $2\mid AB_{\rm form}$, $(A,B_{\rm form})=1$, $(m,2DB_{\rm form})=1$, and the prescribed class $b$ has $(b(b+3),m)=1$ since $b$ is $1$ or $-1$ at every prime in $m$ up to $L$, and $b\equiv-d\bmod r_d$ with $3<d<r_d$. See also the [shift-three specialization, Theorem 1.3](https://hexagonmath.org/pdf/2612.00589v1). For primitive coordinates, $f$ is odd, and a prime divisor other than $3$ must admit a nontrivial cube root of unity, hence be $1\bmod3$. A divisor $3$ would imply $p=3$. Thus $f=(p+3)/4\equiv1\bmod6$ automatically forces $p\equiv1\bmod24$. To see why shift three fails for $p$, the divisor identity above would require a divisor of $(pf)^2$ congruent to $-1\bmod3$, which is impossible. This completes the proof.

## A reproducible example

Choose $q=163$ and
$$
p=1+8\cdot22189\prod_{3\le r<163,\ r\ {\rm prime}}r
=3139758321694389972075468143658245009285381740424122836105185541721.
$$

Both $p$ and $(p+3)/4$ are prime. The factor $22189$ is $21+136\cdot163$, found by searching the progression making $p\equiv-1\bmod163$. The [standalone checker](square_check.py) certifies the two primality claims by orders modulo each number using complete factorizations of their predecessors. It checks the symbols for every earlier shift, directly tests every earlier Type II modulus, and verifies both triples for $j=1$ by clearing denominators. Run `python3 square_check.py`. The first shift for $p^2$ is $163$, beyond $159$. For comparison, the prime itself admits shift $15$. The number $x=(p+15)/4$ is divisible by $2\cdot373$, and $2+373=25\cdot15$. The other two denominators $25px/2$ and $25px/373$ give the required residual $15/(px)$. No assertion of minimality among such primes $p$ is made.

## First shifts of the form $3\ell$

Every $3\ell$ with $\ell$ prime, $\ell\equiv1\bmod4$, also occurs as the least shift for $p^2$, even with the additional shift-three restriction on $p$. There are $\gg_{\ell} X/(\log X)^{3/2}$ examples up to $X$ for the base prime. The construction below does not prescribe a Type II modulus of $3\ell$.

Put $c=3\ell$ and take a prime $r>c+9$ with $r\equiv2\bmod3$ and $r$ a quadratic nonresidue modulo $\ell$, $r\not\equiv3\bmod\ell$. This is possible by Dirichlet's theorem since $\ell\ge5$ has at least two nonresidues. Then $(-c/r)=(r/c)=1$. Prescribe

$$
p\equiv1\bmod 24,\quad
p\equiv-r\bmod\ell,\quad
p^2\equiv-c\bmod r,\quad
p\equiv1\bmod s\quad(5\le s\le c,\ s\text{ prime},\ s\ne\ell).
$$

Choose either square root at $r$. To ensure a solution for the prime as well, prescribe $p\equiv-1\bmod Q$ at some further prime $Q>r$, $Q\equiv3\bmod4$. All these classes avoid $0$ and $-3$ at primes above $3$, so the preceding shifted-form argument applies. As before take $p>Q$.

Every smaller admissible shift has positive Jacobi symbol at $p$ in the sense $(p/c')=1$, since the least positive multiple of $\ell$ congruent to $3\bmod4$ is $3\ell$. At $c$, the integer $x=(p^2+c)/4$ is divisible by $r$, and $p+r\equiv0\bmod c$. Hence the remaining two denominators can be taken as
$$
y=\frac{p^2x(p+r)}{cr},\qquad z=\frac{px(p+r)}c.
$$
This includes $123=3\cdot41$, a shift absent from the finite list in the solver repository.

## The skipped shift $119$

For the base prime
$$
p=220856454395651922487314409884160159935572640422928361,
$$
the numbers $k=(p+3)/4$ and $b=(p^2+51)/52$ are primes congruent to $1\bmod3$. Of the shifts through $119$, only $51$ and $119$ have $(p/c)=-1$. At $51$, all prime divisors of $p^2(p^2+51)/4=13p^2b$ are $1\bmod3$, so the divisor identity excludes a solution modulo $3$. At $119$, take $r=167$ in the preceding formula. At the prime itself the first shift is $7$. Here $x=(p+7)/4$ is divisible by $2\cdot131$ and $2+131=19\cdot7$, so the remaining denominators can be taken as $19px/2$ and $19px/131$. The [checker](shift119.py) uses the elementary order test with a factored part $F>\sqrt N$ of $N-1$. For any prime divisor of $N$, the order of the certified base modulo that divisor must be a multiple of $F$, so the divisor exceeds $\sqrt N$. Run `python3 -B shift119.py` alongside the first checker. This is an existence example, with no search for the smallest $p$.

## Exact list through $159$ for prime squares

Take primes $p\equiv1\bmod12$ such that $(p+3)/4$ has no prime divisor $2\bmod3$. This is Tier 3 in the linked repository. Necessarily $p\equiv1\bmod24$. Among $3,7,11,\ldots,159$, the possible first shifts at $p^2$ are exactly

* primes $q>3$ congruent to $3\bmod4$,
* $3\ell$ for primes $\ell\equiv1\bmod4$,
* $95$ and $119$.

The two infinite constructions and the example at $119$ give all but one existence claim. For $95$, the solver repository reports $p=38409121$. The [finite checker](small_shifts.py) independently verifies that example using only integer arithmetic. The same checker verifies the small residue tables used below. Run `python3 -B small_shifts.py`.

For $p>159$, write $x=(p^2+c)/4$ and $t=p^2x$. The exact success criterion is that some $d\mid t^2$ has $d\equiv-t\bmod c$. Necessity was proved above. Conversely the complementary divisor $t^2/d$ has the same residue since $(t,c)=1$. Set $y=(t+d)/c$ and $z=(t+t^2/d)/c$.

In the following columns a negative Jacobi symbol $(p/c)$ suffices for success, with the final column assuming that shift $15$ failed.

| $c$ | 7 | 11 | 15 | 23 | 31 | 39 |
|---|---:|---:|---:|---:|---:|---:|
| $D$ dividing $x$ | 2 | 3 | 2 | 6 | 4 | 10 |

For the first five columns the displayed divisibility follows from $p\equiv1\bmod24$. In the last column, failure at $15$ implies $(p/5)=1$ since $(p/3)=1$, so $p^2\equiv1\bmod5$. This and oddness give $10\mid x$. For the finite residue verification, set $L=x/D$. For each residue $u\bmod c$ with $(u/c)=-1$ and $u\equiv1\bmod(c,24)$ the checker finds
$$
0\le i\le4,\qquad 0\le j\le2,\qquad e\mid D^2,\qquad
u^i e\left(\frac{u^2}{4D}\right)^j\equiv-\frac{u^4}4\pmod c .
$$
Here the fractions denote multiplication by modular inverses. Thus $p^i e L^j$ is a suitable divisor.

After these six failures $p$ has positive symbol at each of $3,5,7,11,13,23,31$. Multiplicativity excludes later shifts with all prime factors in that set, and indeed any later shift whose squarefree part is supported there. Before the sixth failure the same argument applies with the earlier columns already failed. In the range in question this excludes precisely
$$
3,27,35,55,63,75,91,99,115,135,143,147,155.
$$
The only Tier 3 prime $p\le159$ is $73$, for which the first shift is $7$ by the Jacobi obstruction at $3$ and the table at $7$.
