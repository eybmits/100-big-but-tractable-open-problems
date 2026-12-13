[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Large denominators with the least quadratic nonresidue fixed

Call $c$ short for a prime $p$ when $1<c<p$ and the negative continued fraction of $p/c$ has length at most three. Equivalently, writing $r$ for the least positive residue of $-p$ modulo $c$, we require $r\mid c+1$. The preceding character test asks for a short $c$ with $(c/p)=-1$. This note bounds how far one may have to search even after finding a quadratic nonresidue.

**Theorem.** Count primes $p\in(X/2,X]$ with $p\equiv1\pmod{840}$, $p\equiv2\pmod{11}$ and any one of the following restrictions.

* No short $c$ with $4\le c\le B$.
* No short quadratic nonresidue $c\le B$.
* No short $c\le B$ divisible by four.

For each of these counts $E(X,B)$ there are absolute positive constants $b,c_1,c_2,B_0$ such that
$$
 \frac X{\log X}\exp(-c_2 L^2)
 \le E(X,B)\le
 \frac X{\log X}\exp(-c_1 L^2),
 \qquad L=\log(2B)\le b(\log X)^{1/3},
$$
for all sufficiently large $X$ and integers $B\ge B_0$. The least quadratic nonresidue at every one of these primes is $11$. The third restriction is absence of [Ventas's strict Grid hits](https://arxiv.org/pdf/2610.41027) in this range. In the lower bound one may prescribe the first short quadratic nonresidue to be any given prime $R\equiv3\pmod4$ in $(B,2B]$.

The character test in *A quadratic character test for three elementary families* gives the inclusions in the indicated order, since $2,3$ are residues and a short multiple of four has negative character. We prove the first lower bound and the third upper bound. The proof uses the centered moment, prime-weighted transfer and bounded-cost approximation of the companion estimates. The specific ingredients of the lower bound are a single prescribed class at small primes, a parametrization of compatible witnesses, and a sieve for the large remaining variable.

## Upper bound

Use the notation of the centered moment argument with $t=L/2$, $Z=e^t$, $U=Z^{1/20}$, $V=Z^{1/16}$, $Q_0=Z^{1/100}$. Take $U<a\le V$, $a\equiv3\pmod4$, and odd $1\le q\le Q_0$ coprime to $a$. Retain the pairs for which $a$ avoids the bounded list of exceptional divisors in Section 2 of that argument. For each prime $Z^{9/10}<\ell\le Z$ use the tests
$$
 B_{\ell,a,q}(n)=\mathbf1_{q\mid n+a}\,\mathbf1_{a\mid4\ell q+1},
 \qquad H_{\ell,a,q}(n)=\mathbf1_{\ell\mid n+a}.
$$
A joint hit at $n=p$ gives $c=4\ell q<B$ with $r=a$ because $4\mid p+a$, $a<c$, and $q<\ell$. Thus $c$ is short.

Put $w_a=\varphi(a)/a$, $S(n)=\sum w_a B_{\ell,a,q}(n)H_{\ell,a,q}(n)$ and $J(n)=\sum w_a B_{\ell,a,q}(n)/\ell$. By the prime reciprocal sum (4) of the moment argument, $J(n)$ is comparable to the sum of $1/a$ over retained pairs with $q\mid n+a$. In each dyadic interval of scale $A$ for $a$, there are $O(A/q)$ such integers before exclusions. For prime input the required class modulo $4q$ is a unit class, containing $\gg A/q$ integers in a full interval. An excluded divisor $D>t$ removes none if $(D,4q)>1$, otherwise $O(A/(qD)+1)$, a negligible loss. Summing over the intervals and then over odd $q\le Q_0$ gives $J(n)\ll t^2$ for all $n$ and $J(p)\gg t^2$.

At fixed $\ell$ a joint hit determines $a<\ell$ and then $q$ by the congruence modulo $a$, since $Q_0<a$. Conditioning on the small coordinates leaves independent contributions in $[0,1]$ at the large primes, with sum of conditional means $J(n)$. As in Section 4 of the centered moment argument the conditional $2k$th moment of $S-J$ is at most $(Ckt^2)^k$ for $1\le k\le t^2$. The absolute coefficient sum in its residue class expansion is at most $2ZVQ_0\le Z^2$. The prime-weighted transfer with exponent $2$ now proves the upper bound since the third restriction forces $S(p)=0$.

## A finite obstruction

Let $M$ be divisible by $840$ and $11$. Take the class $z$ equal to $2$ modulo the full power of $11$ in $M$ and $1$ modulo the remaining part of $M$. Suppose $p\equiv z\pmod M$. If $4\le c<p$ and $c\mid M$, then $c$ is not short.

Indeed, write $c=Q s$ with $Q$ the $11$-part. If $Q=1$ then $r=c-1$ and $r\nmid c+1$. Otherwise $Q\ge11$. A short $c$ gives $rd=c+1$, $r\equiv-2\pmod Q$, $2d\equiv-1\pmod Q$ and $r\equiv-1\pmod s$. Hence $r\ge Q-2$, $d\ge(Q-1)/2$ and the positive integer
$$
 j=\frac{r+1}{s}=\frac{Q(r+1)}{dr-1}
 \le\frac{2(Q-1)}{Q-3}<3.
$$
But $r\mid Q+j$ by multiplying $rd=Qs+1$ by $j$. Since $r\equiv-2\pmod Q$ this requires $r=Q-2$, giving $Q-2\mid j+2\le4$, impossible.

For any fixed cutoff take $M$ divisible by every integer up to it. Dirichlet's theorem supplies infinitely many primes in the class. By reciprocity $2,3,5,7$ are quadratic residues at these primes and $11$ is a nonresidue.

## Free digits and parameters

Choose constants $K,J_0,C_*$ sufficiently large in that order. Write $y=C_*L^2$, $Y=L^{J_0}$ and use
$$
 P=\operatorname{lcm}(1,\ldots,B),\qquad
 M=\prod_{q\le y}q^{k_q},\qquad k_q=\left\lceil\frac{K\log y}{\log q}\right\rceil,
$$
where $q$ denotes a prime. Then $M\mid P$ for large $B$ and $\log M\ll_K y$ by the elementary prime counting bound. Fix $p\equiv z\pmod M$ as above. The higher digits at these primes and the full unit components at primes above $y$ are free and independent for a uniform unit modulo $P$ in this class.

For $4\le c\le B$ put $\gcd(c,M)=Qs$, where $Q$ is the $11$-part, and $c=Qsm$. Consider candidates $r\mid c+1$ with $1\le r<c$ consistent with $-z$ modulo $Qs$. With $d=(c+1)/r$ we obtain
$$
 r=su-1,\quad d=sw-1,\quad
 Qm=suw-u-w,\qquad
 su\equiv-1,\quad 2sw\equiv1\pmod Q.
 \tag{1}
$$
In particular $u+2w\equiv0\pmod Q$. The finite obstruction excludes $m=1$. The event $p\equiv-r\pmod c$ has conditional probability at most $1/\varphi(m)$ and uses only free primes dividing $m$, including any prime $q\le y$ whose exponent in $c$ exceeds $k_q$.

For estimates allow either order of the last two variables in (1). We write $w\ge u$, remembering which congruence goes with each. Each variable then occupies one unit class modulo $Q$ for fixed $s$, and either variable determines $s$ and the other variable modulo $Q$. Uniformly,
$$
 w\ge Q/3,\quad 2su\ge Q-1,\quad
 \frac{suw}{6Q}\le m\le\frac{suw}{Q}.
 \tag{2}
$$
The last inequalities follow from $rd\ge5$, $su,sw\ge2$. The variable $s$ is $y$-smooth. All variables $s,u,w$ are at most $2B$.

## Unweighted sums

Let $T_1$ be the sum of $1/m$ over all these candidates and $T_q$ its restriction to $q\mid m$. We prove
$$
 T_1\ll L^2(\log(2y))^2,\qquad
 T_q\ll \frac{L^2(\log(2y))^2+L(\log(2q))^2}q
       +q^{-1/16}(\log(2q))^4\quad(q>y).
 \tag{3}
$$

For fixed $Q,s$ the sum of $1/w$ is $O(L/Q)$ by $w\ge Q/3$ and its prescribed class. The sum of $1/u$ is $O(L/Q+\min(1,s/Q))$ by $2su\ge Q-1$. Thus summing over powers $Q$ gives a bound
$$
 \ll L\sum_{s\ \mathrm{smooth}}\frac{L+\log(2s)}{s}
 \ll L^2(\log(2y))^2.
$$
Here and below the smooth harmonic sum is $O(\log(2y))$ by Mertens' estimate, and we may keep $s\le 2B$.

If $q\le y$, $q\ne11$ and $q\mid m$, then $q^{k_q}\mid s$. The last bound therefore gains a factor $q^{-k_q}\le y^{-K}$, using $\log(2s)\ll L$. If $q=11$ divides $m$, then $Q=11^{k_{11}}\ge y^K$ is fixed. The $L/Q$ part of the $u$-sum gives $O(L^2\log(2y)/Q)$. For the least representative $u_0$ of its class, $2su_0\ge Q-1$. The sum of $1/(s u_0)$ for $s<\sqrt Q$ is $O(1/\sqrt Q)$. For $s\ge\sqrt Q$ sum first over $1\le u_0\le Q$, then over $s$ in the determined class modulo $Q$, dropping smoothness. This costs $O(\log(2Q)(L/Q+1/\sqrt Q))$. Multiplication by $L$ gives a bound arbitrarily small in powers of $L$ by taking $K$ large.

Now take $q>y$.
* For $w\ge qQ$, the divisibility $q\mid m$ fixes $w$ modulo $q$ for given $s,u$. Indeed $su-1$ is coprime to $m$ since it divides $c+1$. The harmonic sum over $w$ is $O(L/(qQ))$, giving the bound for $T_1$ divided by $q$.
* For $w<qQ$ and $s\ge qQ$, first suppose $q\nmid uw$. Then $s$ occupies a single class modulo $qQ$ and its harmonic sum is $O(L/(qQ))$, ignoring smoothness. Sum $1/u$ up to $qQ$, and $1/w$ in its class determined by $u$ modulo $Q$ over $Q/3\le w<qQ$. This costs $O(\log(2qQ)\log(2q)/Q)$ before the factor $Q$ from (2) and the $s$-sum. Summing over $Q$ gives $O(L(\log(2q))^2/q)$. If $q\mid uw$ then $q\mid u,w$ by (1). The harmonic sums over $u$, then $w$, then $s$ are respectively $O(\log(2Q)/q)$, $O(1/Q)$ and $O(L/Q)$. Here $w$ occupies one class modulo $qQ$. The total is $O(L/q)$.
* It remains that $s,w<qQ$. Divide $s,u,w$ into dyadic intervals of scales $S,U,W$. For fixed $Q$ there are $O((\log(2qQ))^3)$ boxes. Even ignoring $q\mid m$ and smoothness, the sum of $1/m$ in a box is $O(Q^{-1/2})$. Indeed the number of pairs $(s,u)$ is $O(SU/Q+\min(S,U))$ by the congruence on $su$, and for each pair the number of $w$ is $O(W/Q)$. Apply (2), noting $\max(S,U)\gg\sqrt Q$. Thus $Q\ge q^{1/8}$ contributes $O(q^{-1/16}(\log(2q))^3)$.
* For $Q<q^{1/8}$ in these boxes, $\max(S,W)\gg q^{1/3}$ since $m\ge q$. If $W\ge S$, the congruence on $w$ modulo $q$ improves the bound $O(W/Q)$ for its count to $O(W/(qQ)+1)$, a relative factor $O(1/q+Q/W)$. The same applies whenever $q\mid uw$, since then $w\ge q$. Otherwise $S>W$ and $q\nmid uw$. The number of pairs $(u,w)$ is $O(UW/Q)$, and $s$ is fixed modulo $qQ$. Hence the box costs $O(1/(qQ)+1/S)$. The total over the small $Q$ boxes is $O(q^{-5/24}(\log(2q))^4)$.

These bounds prove (3).

## Divisor weights

We also need the crude bound $\sum \tau(m)^4/m\ll L^C$ for an absolute $C$, independent of the choices of $K,J_0,C_*$. Use the same dyadic boxes and put $V=\max(S,W)$. When $V\le Q^{10}$, (2) gives $m\ll Q^{30}$ and $\tau(m)^4\ll m^{1/100}$, so the bound $O(Q^{-1/2})$ for each box suffices. For $V>Q^{10}$ we use the elementary divisor estimate (4) of Section 1 of the seven-family argument. A positive linear progression of length $O(V/Q)$ with coprime coefficients and values $O(V^3)$ has total fourth divisor moment $O((V/Q)L^C)$. The same proof applies to any subinterval with positive values, since each divisor requires one residue class. The polynomial range condition holds since $Q<V^{1/10}$.

If $W\ge S$, fix $s,u$ and vary $w$ in its class modulo $Q$. Then $m$ is a linear progression of step $su-1$, coprime to each value. The ordinary count $O(W/Q)$ above thus costs at most an extra power of $L$. If $S>W$, fix $u,w$ and vary $s$ in its class. The step is $uw$ and the common factor $g$ of the step and any value divides $\gcd(uw,u+w)$, hence $u^2$, by (1). Divide out $g$, costing at most $\tau(u)^8$. For each $u$ there are $O(W/Q)$ choices of $w$, and $\sum_{u\sim U}\tau(u)^8\ll UL^C$. Thus (2) again gives at most a power of $L$ per box. There are $O(L^4)$ boxes including the choice of $Q$.

## Endpoint estimates

Let $v$ be the part of $m$ supported on primes at most $Y$, and give this event the weight
$$
 x=\frac{2^{1+\omega(v)}}{\varphi(m)}.
$$
Write $A_1$ for the sum of all weights and $A_q$ for the sum with $q\mid m$. We prove
$$
 A_1\ll L^2,\qquad
 A_q\ll L^2/q+o(1)\quad(y<q\le Y),\qquad
 A_q\le L^{-2}\quad(q\le y\text{ or }q>Y).
 \tag{4}
$$
In the middle estimate the implicit constant is independent of $C_*$.

First, $x\le2\tau(m)^2/m$. Thus Cauchy–Schwarz bounds the sum over any subcollection by twice the square root of the product of its unweighted sum of $1/m$ and the fourth divisor moment just proved. By taking $K$ large we can make the contribution of **all** events with any prime $q\le y$ dividing $m$ at most $L^{-3}$, by summing the small-prime estimates above. For $q>Y$, (3) and a sufficiently large $J_0$ give the last estimate in (4). The estimates use the same fixed exponent $C$ in the fourth divisor moment at every choice of $K,J_0$.

It remains to consider $m$ having only prime factors above $y$. We have $m/\varphi(m)\le2$ for large $L$ since $\omega(m)=O(L)$, and $Q\le y^{K+1}$. Put $T_0=\exp((\log L)^3)$, $T_1^*=\exp((\log L)^4)$. The contribution from $s>T_0$ is smaller than any inverse power of $L$. Indeed in the first estimate in (3) the corresponding harmonic sum over smooth $s$ is at most
$$
 \exp(-\log T_0/\log y)(\log(2y))^{O(1)}
$$
by inserting $(s/T_0)^{1/\log y}$ and using the Euler product. Apply Cauchy–Schwarz as above. If $s\le T_0$ and $w<T_1^*$ then $c\le s^2uw\le T_0^2(T_1^*)^2$. Both (3) and the fourth divisor moment apply with $L$ replaced by $O((\log L)^4)$, since their box arguments use only the upper bound on the variables. Thus these events have total weight $L^{o(1)}$ and weight $o(1)$ at each $q>y$, uniformly by (3).

For $s\le T_0$ and $w\ge T_1^*$ fix $s,Q,u$ and restrict $w$ to a dyadic interval $W\le w<2W$. Let $q=1$ for the total or $y<q\le Y$ prime, and set $b_1=su-1$. The integer $m'=m/q$ occupies a single reduced residue class modulo $b_1$, since
$$
 qQm'=b_1w-u,\qquad (b_1,u)=1.
$$
If $(b_1,qQ)>1$ there is no event. As $w$ varies the values of $m'$ are distinct. They satisfy $m'\asymp N:=2b_1W/(qQ)$ and $m'\le N$. Since $b_1\le2T_0 W$ and $qQ$ is polynomially bounded in $L$, we have $b_1<N^{3/4}$ for sufficiently large $L$.

Use the nonnegative multiplicative function
$$
 F(j)=\mathbf1_{\ell\mid j\,\Rightarrow\,\ell>y\text{ for every prime }\ell}
        2^{\#\{\ell\mid j:\ \ell\text{ prime},\ y<\ell\le Y\}}.
$$
Then $x\ll F(m')/(q m')$. Apply [Shiu's theorem, as stated by Pollack, Theorem A](https://www.pollack-math.net/brunmultiplicative4.pdf#page=1) on the full interval up to $N$, with both exponents $1/4$. The uniform growth assumptions follow from $F(\ell^j)\le2$ and $F(n)\le\tau(n)$. Also
$$
 \sum_{\ell\le N\ {\rm prime}}\frac{F(\ell)}\ell
 \le\log\log N-\log\log y+O_{J_0}(1)
$$
by Mertens' estimate and the bounded ratio $\log Y/\log y$. Thus the weights for these fixed data sum to
$$
 \ll\frac1{q\varphi(b_1)\log y}.
$$
Summing over the $O(L)$ intervals for $w$, it remains to show
$$
 \sum_{s\le T_0\ {\rm smooth}}
 \sum_{Q\le y^{K+1}\ \text{power of }11}
 \sum_{u\le2B\ \text{in its class modulo }Q,\ su\ge2}
 \frac1{\varphi(su-1)}
 \ll L\log y.
 \tag{5}
$$
For $u<T_1^*$ the crude estimate $1/\varphi(su-1)\ll\log(2L)/(su)$ and the smooth harmonic sum give only a fixed power of $\log(2L)$, even ignoring the congruence. For $u\sim U\ge T_1^*/2$ expand
$$
 \frac{su-1}{\varphi(su-1)}=\sum_{j\mid su-1}\frac{\mu^2(j)}{\varphi(j)}.
$$
A contributing $j$ is coprime to $sQ$ by (1), so there are at most $U/(Qj)+1$ choices for $u$. Using $\sum_{j\ge1}1/(j\varphi(j))<\infty$ and $\sum_{j\le R}1/\varphi(j)\ll\log(2R)$ gives
$$
 \sum_{u\sim U\ \text{in its class}}\frac1{\varphi(su-1)}
 \ll \frac1{sQ}+\frac{\log(2sU)}{sU}.
$$
The second elementary totient sum follows by the same expansion and the first, which follows by the Euler product. Summation over the $O(L)$ intervals for $u$, the powers $Q$, and the smooth $s$ proves (5). This gives $O(L^2/q)$ in the large range. All constants here can be taken independently of fixed $C_*$ for sufficiently large $L$ depending on it. This proves (4).

## Simultaneous avoidance and transfer

Choose $C_*$ large enough that $A_q\le1/16$ for every $q\le Y$. Join events that share a prime of their free parts $m$. Each nonzero weight is $\le1/16$ and the total neighboring weight is at most
$$
 \omega(v)/16+L^{-2}\omega(m).
$$
Hence the product of one minus each neighbor's weight is at least $2^{-1-\omega(v)}$ for large $L$, which gives the asymmetric local lemma inequality. As in Section 3 of the seven-family argument, the conditional probability of avoiding all events is therefore $\mu\ge e^{-2A_1}\ge\exp(-C_2 L^2)$ for a fixed constant $C_2$. For a character nontrivial at any prime $q>y$, the absolute character mean on the avoidance event, with respect to the same conditional probability space, is at most $(e^{1/8}-1)\mu$. Indeed, dropping the events involving $q$ makes that character mean zero by independence, and the conditional local lemma bounds the increase in mass by this amount.

Use the weighted pointwise lower approximation from the endpoint argument with error $\xi=\exp(-(2C_2+10)L^2)$ on the independent free digits. Group digits at small primes starting at position $k_q+1$, charge only the additional exponents and double all digit costs so they are at least one. A single event costs $O(L)$ and there are at most $B^2$ events. Extending the minorant by zero outside our chosen class costs a further $\log M=O(L^2)$ in the logarithm of its Fourier conductors. This follows by factoring each summand through the required initial digits, including the fixed ones. There is no need for $M$ and $P/M$ to be coprime. Thus the conductor cutoff is $D=\exp(C_3 L^3)$ with an absolute constant $C_3$.

The constant coefficient $a_0$ is at least $(\mu-\xi)/\varphi(M)\ge\exp(-C_4 L^2)$. Every coefficient has absolute value at most $2a_0$, and one involving any prime above $y$ is bounded by $a_0/3$ by the character estimate. Real characters supported at primes up to $y$ are constant on the chosen class, since their conductors divide $8\prod_{q\le y}q$. Their coefficients have absolute value $a_0$.

For clarity, the possible exceptional zero requires the relative error in the endpoint transfer. Use the zero estimates and explicit formula of Section 5 of the seven-family argument with $T=D^{10}$. If there is an exceptional zero $\beta_*$, let $\eta=\min(1,(1-\beta_*)\log T)$, otherwise put $\eta=1$. The nonexceptional error is at most $a_0 X\eta/10$ by choosing $b$ sufficiently small and $B_0$ sufficiently large. Indeed $\log T\le\kappa\log X$ for arbitrarily small fixed $\kappa$ with this choice. The normalized integral over zeros is bounded as in the endpoint proof by a constant times
$$
 X^{-(1-C_5\kappa)/2}
 +\frac{\exp(-c_0(1/\kappa-C_5))}{1-C_5\kappa},
$$
where $C_5,c_0$ are absolute zero-density and zero-free constants. The truncated tails and explicit errors are smaller by increasing $B_0$ and the minimum $X$.

If the exceptional character occurs and is supported at primes up to $y$, its conductor is at most $\exp(O(y))$. The effective lower bound on $1-\beta_*$ gives $\eta\ge\exp(-O(y))$. The main terms in the smoothed count are at least
$$
 a_0X(1-(X/2)^{\beta_*-1})\ge a_0 X\eta/2,
$$
since $X/2\ge T$. In every other case the main terms are at least $2a_0X/3$. Thus the lower bound follows after dividing by a constant times $\log X$.

Finally, to prescribe $R$ replace the cutoff by $R-1$, changing $L$ by $O(1)$, and impose $p\equiv-1\pmod R$ independently as in [§6 of the seven-family argument](quarter.md). Choose $b$ with enough slack for the new value of $L$, at most $L+\log 2$. The one-third coefficient estimate still applies if the character is nontrivial at an originally free prime above $y$. Otherwise a real exceptional character can have conductor at most $R\exp(O(y))$, and $\eta\ge\exp(-O(y+L))$ suffices by the same calculation. The extra cost is $O(L)$ in the logarithm of the conductor and in the logarithmic loss. Then $R$ is short with remainder one, and $(R/p)=(-1/R)=-1$. This proves the theorem.
