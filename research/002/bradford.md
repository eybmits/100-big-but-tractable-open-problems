[Technical notebook](notes.md) · [Divisor searches](endpoint.md) · [Sieve weights](prime-weight.md)

# Matching bounds for the two Bradford progressions

Let $A=4k+3$ with $k\ge0$, and let $1\le\ell\le2A$ with $(\ell,A)=1$. The two progressions in [Bradford, Lemmas 1 and 2](https://arxiv.org/pdf/2602.11774v1#page=2) are

$$
 \mathrm{I}:\quad Ap\equiv-1\pmod m,\qquad
 \mathrm{II}:\quad p\equiv-A\pmod m,\qquad
 m=\frac{4\ell(4A-\ell)}{\gcd(4,\ell)^2}.
$$

Let $E(X,K)$ count the primes $X/2<p\le X$ with $p\equiv1\bmod840$ for which neither progression holds for any such $A\le K$ and $\ell$.

**Partial theorem.** There are absolute constants $b_0,c_1,c_2,K_0>0$ such that, for all sufficiently large $X$ and integers $K$ with

$$
 K_0\le K,\qquad \log(2K)\le b_0(\log X)^{1/3},
$$

we have

$$
 \frac X{\log X}\exp\!\big(-c_2(\log(2K))^2\big)
 \ \le E(X,K)\le\
 \frac X{\log X}\exp\!\big(-c_1(\log(2K))^2\big).
$$

The same estimates hold for failures of either progression separately. The cutoff here is on $A$. This leaves open whether every prime $1\bmod4$ is covered when $A$ is unrestricted.

## 1. Upper bound

Use the construction in [the moment argument](moments.md) with one small parameter. Set

$$
 t=\tfrac12\log(2K),\qquad Z=e^t,\qquad
 U=Z^{1/20},\qquad V=Z^{1/16},\qquad Q=Z^{1/100}.
$$

Let $U<a\le V$ be even, $1\le q\le Q$ with $(q,4a)=1$, and $\lambda$ a prime in $(Z^{9/10},Z]$. Put $b=\lambda q$. We will use $A=a+b$ and $\ell=4a$. We have $a<b$, $(a,b)=1$ and $A\le V+ZQ\le K$ for $K$ large. Whenever $A\equiv3\bmod4$ these parameters are admissible with $m=4ab$.

Discard each $a$ for which $4a$ is divisible by a member of the bounded exceptional list in [Alford–Granville–Pomerance, Theorem 2.1](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf), with parameters as in [§2 of the moment argument](moments.md). This application uses $4a\le4Z^{1/16}<Z^{11/60}$. Every exceptional integer exceeds $t$. Just as in (4) there, for every retained $a$ and each reduced class $v\bmod 4a$,

$$
 \sum_{\substack{Z^{9/10}<\lambda\le Z\\\lambda\equiv v\bmod 4a}}\frac1\lambda
 \asymp \frac1{\varphi(4a)}
$$

with the sum over primes.

Fix one progression. In the following table let $B_{\lambda,a,q}(n)$ indicate that both conditions in the middle column hold. Denote the last condition by $H_{\lambda,a}(n)$, also viewed as an indicator.

| Progression | Conditions at small primes | Condition at $\lambda$ |
| --- | --- | --- |
| I | $(a+\lambda q)n\equiv-1\bmod4a$, $q\mid an+1$ | $\lambda\mid an+1$ |
| II | $n\equiv-a-\lambda q\bmod4a$, $q\mid n+a$ | $\lambda\mid n+a$ |

For $p\equiv1\bmod4$ the condition modulo $4a$ forces $A\equiv3\bmod4$. All three conditions together give the required progression by the Chinese remainder theorem. Define

$$
 S(n)=\sum_{\lambda,a,q}\frac{\varphi(4a)}{4a} B_{\lambda,a,q}(n)H_{\lambda,a}(n),
 \qquad
 M(n)=\sum_{\lambda,a,q}\frac{\varphi(4a)}{4a\lambda} B_{\lambda,a,q}(n).
$$

For fixed $a,q,n$, the condition modulo $4a$ selects a single reduced class of $\lambda$ or has no large primes. For I this follows by inverting $n$ when it is a unit. For primes $p>Z^2$ the selected class is always reduced, since $a$ is even and $(a,p)=1$. Thus, for these primes, $M(p)$ is comparable to the sum of $1/a$ over the retained pairs satisfying the condition at $q$. For arbitrary $n$ we have the corresponding upper bound.

For each odd $q$, the condition at $q$ selects one class of $a\bmod q$ or is impossible. It always selects a unit class when $n=p>Z^2$. In a full dyadic interval $(D,2D]\subseteq(U,V]$, the number of even $a$ in this class before discarding is $D/(2q)+O(1)$. For an exceptional integer $d$, put $d'=d/(d,4)>t/4$. The additional condition $d\mid4a$ requires $d'\mid a$. For a unit class modulo $q$ this is impossible if $(d',q)>1$, and otherwise costs $O(D/(qd')+1)$. There are boundedly many $d$, and $Q=o(U)$. Consequently $\gg D/q$ choices remain. The upper bound $O(D/q+1)$ holds without discarding in any interval at this scale. Summing over the $\asymp t$ full intervals and odd $q\le Q$, whose reciprocal sum is $\asymp t$, gives

$$
 M(n)\ll t^2\quad\text{for all integers }n,\qquad
 M(p)\gg t^2\quad\text{for primes }p>Z^2.
$$

Condition on $n$ modulo the least common multiple of the $4aq$. The large prime coordinates remain independent and uniform since $4VQ<Z^{9/10}$. For a fixed $\lambda$, at most one pair $(a,q)$ contributes to $S(n)$. Indeed the condition at $\lambda$ fixes $a$ modulo $\lambda$ or is impossible, and $a<\lambda$. The condition modulo $4a$ then fixes $q$ modulo $4a$, and $Q<4a$. Thus each summand grouped by $\lambda$ lies in $[0,1]$ and has conditional mean equal to its contribution to $M(n)$.

The exponential moment calculation in [§4 of the moment argument](moments.md) now gives the conditional bound $(Cjt^2)^j$ for the $2j$-th moment of $S-M$ when $1\le j\le t^2$. Every $B$ and $BH$ is zero or an indicator of a single residue class. Their coefficients in $S-M$ have absolute sum at most $2ZVQ\le Z^2$. For all sufficiently large $X$ we have $X/2>Z^2$. Failure of the chosen progression implies $S(p)=0$ and hence $|S(p)-M(p)|\gg t^2$. Applying [the prime-weighted transfer](prime-weight.md) with $d=2$ proves the upper bound.

## 2. The classes for the lower bound

Now allow all admissible $A,\ell$, with no cutoff on $A$. Write

$$
 g=(4,\ell),\qquad h=4/g,\qquad a=\ell/g,\qquad b=(4A-\ell)/g .
$$

Then $h\in\{1,2,4\}$, $a+b=hA$, $(a,b)=1$ and $(A,4ab)=1$. Indeed $(a,h)=1$ and $(a,A)=1$. The modulus is $m=4ab\le(a+b)^2\le16A^2$. The progression classes are in rows I.4 and II.1 of [Elsholtz–Tao, Proposition 1.9](https://arxiv.org/pdf/1107.1010#page=8) with $e=A$. In particular no class is a square unit.

Set $B=16K^2$, $L=\log(2B)$. Avoiding all these classes at $m\le B$ suffices for the lower bound. Let $\mathcal W_m$ denote their union at modulus $m$. Even counting repetitions, we have $\rho(m)\le6\tau(m)$ since each ordered factorization $ab=m/4$ and choice of $h$ determines $A,\ell$.

Use the notation of [§2 of the divisor-search proof](endpoint.md), with

$$
 y=C_*L^2,\quad Y=L^{20},\quad T=\exp((\log L)^3).
$$

Thus $P=\operatorname{lcm}(1,\ldots,B)=MN$, with all prime powers above primes $\le y$ in $M$, and $z$ is a uniform square unit modulo $M$ that is $1\bmod840$. For an integer $m$ let $s,v$ be its parts supported on primes $\le y$ and $y<\lambda\le Y$ respectively. Put $w=sv$, $r=m/s$. Use the weights

$$
 x_m(z)=\frac{2^{1+\omega(v)}}{\varphi(r)}
 \#\{u\in\mathcal W_m:u\equiv z\bmod s\},\qquad
 A_q(z)=\sum_{\substack{m\le B\\q\mid r}}x_m(z).
$$

Here $q=1$ or $q>y$ is prime. We will prove, with probability $1-o(1)$ as $L\to\infty$,

$$
 A_1\le CL^2,\qquad
 A_q\le CL^2/q\quad(y<q\le Y),\qquad
 A_q\le L^{-2}\quad(q>Y).
 \tag{1}
$$

The constant $C$ is independent of fixed $C_*\ge1$ for sufficiently large $L$ depending on $C_*$. We have $r/\varphi(r)\le2$ for large $L$ since $\omega(r)\le L/\log 2$ and all its primes exceed $y$. Also $\log Y/\log y\le10$.

## 3. Estimating the weights

For $w>T$ the contribution to $A_1$ is at most $L^{-30}$ with probability tending to one, by the smooth-part estimate in [§2 of the divisor-search proof](endpoint.md). Indeed the same expectation bound applies with $\rho(m)\le6\tau(m)$.

Call a pair regular if $a,b>T^{10}$. For $w\le T$ consider regular pairs in a dyadic box of scales $D,E$ starting at $T^{10}$. Split $a=w_a a'$, $b=w_b b'$, where $w_i=s_i v_i$ is the part of $i$ supported at primes up to $Y$. We have $s=4s_as_b$, $w=4w_aw_b$. For a compatible pair,

$$
 a+b\equiv-hu\pmod s,\qquad
 u=z^{-1}\text{ in I},\quad u=z\text{ in II}.
$$

Consequently $a'$ is restricted to one class modulo $s_b$ and $b'$ to one modulo $s_a$ because $(a,b)=1$. Both classes are reduced whenever a pair exists. The remaining factors $a',b'$ must avoid all primes $\le Y$. Applying the elementary sieve estimate (3) in [§2 of the divisor-search proof](endpoint.md) gives at most

$$
O\!\left(\frac{D}{w_a\varphi(s_b)\log Y}
       \frac{E}{w_b\varphi(s_a)\log Y}\right)
$$

pairs for fixed $w_a,w_b,h$ and choice of progression. The lengths in the progression parameters are at least a constant times $T^8$. Each pair costs at most $4\cdot2^{\omega(v)}s/m$ in the weight. Since $m\asymp DE$, the total in this box for $q=1$ or $y<q\le Y$ is at most

$$
 \frac{O(1)}{(\log Y)^2}
 \sum_{\substack{w_a,w_b\\q\mid v_a v_b}}
 \frac{2^{\omega(v_a)+\omega(v_b)}}{\varphi(w_a)\varphi(w_b)}
 \ll 1/q .
$$

The sum was enlarged after estimating the box. Each $s_i$ contributes $O(\log y)$ by the Euler product, each $v_i$ contributes $O(1)$ since $\log Y/\log y\le10$, and requiring $q>1$ to divide either one gains $O(1/q)$. There are $O(L^2)$ boxes.

Keep $w\le T$. For $q=1$ or $y<q\le Y$ let $A'_q$ count only irregular pairs, and for $q>Y$ let it count all pairs. We allow multiplicity. Write $\rho'(m)$ for the corresponding count before testing compatibility. For $n\le B$ put

$$
 J(n)=\sum_{t'\le B/n}\frac{2^{\omega(v(t'))}\rho'(nt')}{t'},
$$

where $v(j)$ is the part of $j$ at primes in $(y,Y]$. The moment expansion (4) of [the divisor-search proof](endpoint.md) applies unchanged to these nonnegative counts. For each fixed $j\ge1$,

$$
 \mathbb E (A'_q)^j\le L^{o(1)}q^{-j}
 \sum_{\substack{s\mid M\\sq\le B}}
 \frac{\tau(s)^{j+1}}{s} J(sq)^j .
$$

Here we can bound $J$ directly. Distribute $n$ between the factors $4a,b$ of $nt'$ in at most $\tau(n)$ ways. The remaining factors have product $t'$, and $2^{\omega(v(t'))}$ is at most the product of their respective weights. For any $H\ge1$ we have

$$
 \sum_{i\le H}\frac{2^{\omega(v(i))}}i
 \le (1+\log H)\prod_{y<\lambda\le Y,\ \lambda\ \mathrm{prime}}(1+1/\lambda)
 \ll 1+\log H
$$

by expanding over squarefree divisors of $v(i)$. For irregular pairs one remaining factor is at most $4T^{10}$. Hence

$$
 J(n)\ll \tau(n)
 \begin{cases}
 L\log T & (q=1\ \text{or}\ y<q\le Y),\\
 L^2 & (q>Y).
 \end{cases}
$$

Using $\tau(sq)\le2\tau(s)$ and the bound $\sum_{s\mid M}\tau(s)^{2j+1}/s\le(\log(2y))^{O_j(1)}$ gives $\mathbb E (A'_q)^j\le q^{-j}L^{dj+o(1)}$ with $d=1,2$ respectively. In the first range take $j=24$. The probability that any $A'_q>L^2/q$ is bounded by $L^{20-24+o(1)}$. In the second take $j=2$. The probability that any $A'_q>L^{-2}/2$ is at most $L^{8+o(1)}/Y$. Together these estimates prove (1).

## 4. Producing the primes

Choose $C_*$ so large that $C/C_*<1/32$. The [local lemma and weighted approximation in §§3–4 of the divisor-search proof](endpoint.md) now apply with $CL^2$ as the total weight bound. Indeed each nonempty event has neighbor weight at most $\omega(v)/32+O(1/L)$, and when $r=1$ the square obstruction forces $x_m=0$. The free avoidance probability is at least $\exp(-2CL^2)$. The good classes $z$ have mass at least $\exp(-O(y))$ among all units modulo $M$.

Take approximation error $\xi=\exp(-10(C+1)L^2)$ and coordinate budget $4L$. There are at most $B^2$ distinct events. The weighted minorant, at the cost stated by [Murakami, §7](https://hexagonmath.org/pdf/2612.00878v1#page=9), uses total cost $O(L^3)$ per summand. Since $\log M\le yL$, all conductors are at most $D=\exp(C_3 L^3)$ for some absolute $C_3$. The constant coefficient is at least $\exp(-O(L^2))$. As in that argument, real characters with a component above $y$ have coefficient at most one third of the constant coefficient in absolute value. All remaining real characters have conductor at most $8\prod_{\lambda\le y,\ \lambda\ \mathrm{prime}}\lambda\le\exp(O(y))$ and coefficient at most the constant coefficient in absolute value.

Use [§5 of the divisor-search proof](endpoint.md) at height $D^{10}$. We can make $\log(D^{10})\le\kappa\log X$ for any sufficiently small absolute $\kappa$ by reducing $b_0$, since $L=\log(32K^2)$. The normalized zero integral can therefore be made arbitrarily small. For clarity about fixed cutoffs, the other errors after division by the constant coefficient times $X\eta$ are

$$
 O\!\left(D^{12}X^{-1/2}\log^2 X+D^{-18}
          +X^{-(1-C_4\kappa)/2}\right)
$$

in the notation of that proof. The first and last terms tend to zero uniformly and $D^{-18}$ is as small as needed on choosing $K_0$ large. A possible exceptional character supported only at the small primes costs at worst $\exp(-O(y))$ in the lower bound. Thus the number of avoiding primes is at least $(X/\log X)\exp(-O(L^2))$, proving the theorem.

The lower bound also holds when one allows any fixed finite set of positive integers $h=(a+b)/A$ in rows I.4 and II.1 with $e=A$. Replace $16$ in $B$ by a constant at least the largest $h^2$. Here $(a,b)$ divides $h$ since $(A,4ab)=1$. The two congruences for the remaining factors in §3 now use moduli $s_b/(s_b,w_a)$ and $s_a/(s_a,w_b)$, each reduced by a factor at most $h$. This changes only the constants.
