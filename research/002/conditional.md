[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Arbitrary finite prime-shift patterns under Dickson's conjecture

All assertions of infinitude in this note assume [Dickson's conjecture on linear forms](https://mathworld.wolfram.com/DicksonsConjecture.html). The conjecture says that finitely many distinct nonproportional integer linear forms of positive slope are simultaneously prime infinitely often if no prime divides their product for every integer input. The following conditional result concerns the limitations of bounded searches. It neither settles Erdős–Straus nor gives a growth rate for the first successful shift.

For a prime $p\equiv1\bmod24$, use two binary tests from [Dahan, §§2–3](https://arxiv.org/abs/2608.24035).

* A shift $c\equiv3\bmod4$, $c>0$, succeeds if $4/p$ has a three-term solution with denominator $(p+c)/4$.
* A pair $(a,u)$ of coprime positive integers succeeds if $ap+u$ has a divisor $s\equiv-1\bmod 4au$ or $s\equiv-p\bmod 4au$. These are the Type II and Type I tests respectively.

**Conditional theorem.** Prescribe success or failure for each of finitely many shifts and finitely many pairs. Fix any integer $M\ge1$. There are infinitely many primes $p\equiv1\bmod 24M$ realizing the prescriptions, subject only to the compatibility condition that success of $(1,c)$ requires success at $c$ whenever both tests were prescribed. Every prescribed pair success can be made simultaneous in the two tests. The primes may all be taken to have a three-term solution.

In particular, after any finite bound on the shifts and any independent finite bound on the pair coordinates, the prime can fail every test within both bounds and have a solution at the very next shift. Taking $M$ divisible by all odd numbers through any third bound excludes every Type II witness modulus $s$ through that bound. Indeed $4au\mid s+1$ and $s\mid ap+u$ would give $0<a+u\le2au<s$ and $s\mid a+u$.

## Proof

We construct primes $p$ congruent to $1$ modulo all the finitely many relevant $4au$ and $c$. For these primes, a pair $(1,c)$ that succeeds gives a divisor $s\equiv-1\bmod4c$ of $p+c$, so $s$ divides $x=(p+c)/4$. More generally any positive divisor $r\mid x$ with $r\equiv-1\bmod c$ gives
$$
\frac4p-\frac1x=\frac{c}{px}
=\frac1{px(r+1)/c}+\frac1{px(r+1)/(cr)}.
$$
This explains the compatibility condition for the prescribed congruences. Even without them, if $s\equiv-p\bmod4c$ the same conclusion follows from $s\mid x$ and $c\mid p+s$, by taking denominators $x(p+s)/c$ and $px(p+s)/(cs)$.

Adjoin a successful shift outside the finite list if necessary to ensure a solution. Enlarge the pair list to contain $(1,c)$ for all listed shifts, assigning failure to unspecified pairs. Let $L$ be a multiple of $24M$ and of every $4au(a+u)$ in the enlarged list. Set $p=1+Lt$.

To each pair $(a,u)$ assign a factor $r_{a,u}$ as follows.

1. For a successful pair, take a prime $r_{a,u}\equiv-1\bmod4au$.
2. For a failed pair $(1,c)$ whose shift must succeed, take a prime $r_{1,c}\equiv1\bmod4$, $r_{1,c}\equiv-1\bmod c$.
3. For every other failed pair use $r_{a,u}=1$.

By Dirichlet's theorem the primes in the first two rules may be chosen distinct, greater than $L$, and greater than all nonzero absolute determinants $|au'-a'u|$ of pairs in the list. Let $H$ be their product. Use the Chinese remainder theorem to impose $ap+u\equiv0\bmod r_{a,u}$ at each such prime. These are congruences on $t$ in distinct prime moduli. Thus $t=t_0+Hm$.

Apply Dickson's conjecture to the forms in $m$
$$
p,\qquad P_{a,u}=\frac{ap+u}{(a+u)r_{a,u}}
$$
for all pairs. The forms are integral with positive slopes and distinct roots over $\mathbb Q$. At a prime not dividing $H$, impose $t\equiv0$ modulo that prime. The expressions
$$
p=1+Lt,\qquad r_{a,u}P_{a,u}=1+\frac{aL}{a+u}t
$$
then give nonzero values for every form. At a prime $r=r_{a,u}$ dividing $H$, the prescribed $p\equiv-u/a$ is nonzero and the determinants ensure nonvanishing of all other pairs' forms. The remaining form $P_{a,u}$ has slope $aL(H/r)/(a+u)$, a unit modulo $r$, so its single root can be avoided. This verifies admissibility.

Choose arbitrarily large simultaneous prime values. All successful pairs and shifts are realized by the designated prime divisors. For a failed pair with $r_{a,u}=1$, we have $P_{a,u}\equiv1\bmod4au$. Every divisor of $ap+u$ therefore reduces to a divisor of $a+u$, bounded by $2au<4au-1$. Neither pair test can succeed.

For a failed pair of the second kind, write $r=r_{1,c}$. We have $r^2\equiv1\bmod4c$ and $P_{1,c}\equiv r\bmod4c$. A divisor of $p+c$ reduces to $e$ or $er$ with $e\mid c+1$. The first is too small to be $-1\bmod4c$. For the second, $er\equiv-1\bmod4c$ would require $e\equiv1\bmod c$ and $e\equiv3\bmod4$. Neither $1$ nor $c+1$ meets the latter test.

Finally, at a failed shift $c$ the construction gives
$$
x=\frac{p+c}{4}=\frac{c+1}{4}P_{1,c},\qquad P_{1,c}\equiv p\equiv1\bmod c.
$$
Each prime $r\mid(c+1)/4$ has Jacobi symbol $(r/c)=1$. For odd $r$ this follows by reciprocity from $-c\equiv1\bmod r$, and for $2$ from $c\equiv7\bmod8$. Thus all divisors of $(px)^2$ have positive symbol, whereas $(cy-px)(cz-px)=(px)^2$ would give a positive divisor $cy-px$ with symbol $-1$. This verifies every failure.

In the special case where only the first $k$ shifts are required to fail, one simply takes $p=1+Lt$ and the forms $p$, $1+Lt/(c+1)$ for those $k$ shifts, with $L$ a multiple of $24$ and each $c(c+1)$. Their common value at $t=0$ is $1$. No asserted failure depends merely on the size of that congruence modulus. The simultaneous primality assumption is essential to this proof.
