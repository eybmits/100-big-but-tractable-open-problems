[Technical notebook](../notes.md) · [Session report](../README.md)

# Arbitrarily high replacements in a dilated initial segment

Write $P_g(q)=g\{1,\ldots,q-1\}$. Call $V$ a strict cover if for every real time $t$ some $v\in V$ has $\|vt\|<1/q$.

**Working draft.** The argument has not undergone independent proof review. It applies only to the proposed structural restriction, and does not resolve the conjecture.

**Claim under study.** There is an absolute $c>0$ such that every strict cover by $q-1$ distinct positive integers satisfies

$$
  |V\setminus P_g(q)|\ge c q \qquad\text{for every integer }g\ge1.
$$

There is no upper bound hypothesis on $g$ or $\max V$.

**Conditional consequence.** For some absolute $\delta>0$ and all sufficiently large $q$, there is no such cover with at most $\delta q$ speeds outside $g\{1,\ldots,2q\}$, for any $g\ge1$. Indeed, otherwise take $q\to\infty$ with $o(q)$ speeds outside that set. Divide the speeds in the set by $g$ and fill arbitrarily with distinct unused speeds in $[1,2q]$ to size $q-1$. The set of strictly lonely times for this new set has measure $o(1)$, since multiplication by $g$ preserves Haar measure and the exceptional speeds in $V$ cover measure at most $2o(q)/q$. [Dumitru and Nacu, Theorem 1.2](https://hexagonmath.org/pdf/2612.01658v1) gives distance $o(q)$ to $P_1(q)$ or $P_2(q)$. Back in the original problem this gives distance $o(q)$ to $P_g(q)$ or $P_{2g}(q)$, contradicting the proposition.

This argument began with the case $g=1$. The extra issue for a general dilation is handling replacement speeds with nonintegral ratios to $g$.

## Lifted tests

Assume to the contrary that there are strict covers with $d=|V\setminus P_g(q)|=o(q)$. The time $1/(gq)$ rules out $d=0$, so $q\to\infty$. Let

$$
  R=\{1,\ldots,q-1\}\setminus(V/g),\qquad W=(V/g)\setminus\{1,\ldots,q-1\}.
$$

Both sets have size $d$. Write each member of $W$ as $A/b$ in lowest terms, where $b\mid g$.

Fix $r\in R$, $h=q-r$, $\beta=r/q$. For each of some $B$ integers $u\in[h,q)$ coprime to $r$, choose $a$ modulo $r$ with $au\equiv-1\bmod r$. The residues $a$ are distinct. Test

$$
  t=\frac1g\left(z+\frac ar+\frac{s}{qr}\right)
$$

for integers $z$ modulo $g$ and $s\in[s_0,s_1]$ with $0<s_0<s_1\le1$, $s_1 u\le h$ and $s_0\ge1/2$ if $r\le q/2$.

Every unchanged speed is safe. For $w\in[1,q-1]\setminus\{r\}$ a violation would need $|aw+sw/q-jr|<\beta$. If $r\nmid w$, necessarily $aw\equiv-1\bmod r$ and $sw>h$, impossible since $w\equiv u\bmod r$ gives $w\le u$. If $r\mid w$, then $w\ge2r$ and $\beta\le sw/q\le(q-1)/q\le r-\beta$.

For a real cutoff $D\ge1$ sample $z$ uniformly conditional on $a+rz$ avoiding each prime $p\le D$ dividing $g$. This event has probability at least
$\rho_D=\prod_{p\le D}(1-1/p)$, since primes dividing $r$ are automatically avoided. The choice $D=1$ is unconditional.

A violation by $A/b$ needs

$$
 |sA/q-y|< b\beta,\qquad
 y\equiv-A(a+rz)\pmod{rb}.

$$

For $y=0$ we need $r\mid A$, $k=A/r<b/s_0$, and $b\mid a+rz$. The last condition is impossible if some prime $p\le D$ divides $b$, and otherwise has conditional probability $1/b$ by the Chinese remainder theorem since $(b,r)=1$ when $r\mid A$. Thus each nonintegral speed contributes to this case at most

$$

 M_r(A/b;D)=\frac1b\,\mathbf 1_{b>D}\,\mathbf 1_{r\mid A}\,\mathbf 1_{A/r<b/s_0}.
\qquad (1)
$$

An integral replacement contributes zero if $r\nmid A$ or $A/r\ge1/s_0$.

For $y\ne0$, one speed contributes total bad length in the $s$ variable, summed over $u$ and averaged over $z$ under the above conditioning, at most

$$
  8\beta s_1/\rho_D .
\qquad (2)
$$

Indeed, put $m=(A,r)$ and $X=s_1 A/q$. Possible $y$ are nonzero multiples of $m$ with $|y|<X+b\beta$. For each $y$ the congruence permits at most $m$ residues of $a+rz$ modulo $rb$, and before conditioning each residue has total mass at most $1/b$ in the sum over $u$. If $X\ge b\beta$ there are at most $4X/m$ choices of $y$, each costing length $\le 2 b\beta q/A$. Otherwise at most $4b\beta/m$ choices cost length at most $s_1$. Multiply by $m/b$ and divide by $\rho_D$.

In particular if integral replacements cannot hit with $y=0$ and the sum of (1) is at most $1/2$, the cover requires

$$
 B(s_1-s_0)\le16 d\beta s_1/\rho_D.
\qquad (3)
$$

## Suppressing fractional hits at the center

Set $H=q/d\to\infty$, $D=2H$. We will always take $1/s_0=2$ if $r\le q/2$, and $1/s_0\le q/h$ otherwise. Thus the possible $k=A/r$ in (1) lie in

$$
 (0,2b) \quad\text{or}\quad (A/q,A/q+b)
\qquad (4)
$$

respectively. The second assertion follows from $k-A/q=kh/q$.

**Claim.** For all but $o(d)$ of the missing $r$, the sum of (1) over $W$ is at most $1/2$. When $d\le\sqrt q$ this holds for every $r$.

The small-$d$ assertion follows at once from $D\ge2d$. To prove the general assertion let $L=(\log H)^2$, $U=H^{1/4}$, and $\mathcal P$ the primes in $[L,U]$. Write

$$
 S=\sum_{p\in\mathcal P}1/p,\qquad \sigma(n)=\sum_{\substack{p\in\mathcal P\\p\mid n}}1/p.
$$

We have $S\to\infty$ and $S=O(\log H)$. For the lower bound note that $\prod_{p\le X}(1-1/p)^{-1}\gg\log X$ by expanding the product, and the same product is $O(X^{1/3})$ by summing $1/p$ over integers coprime to $6$ plus $2,3$ and using convergence of $\sum 1/p^2$. The ratio of the products at $U,L$ therefore tends to infinity.

There are only $o(d)$ integers $1\le r\le q$ with $\sigma(r)>1$, since

$$
 \sum_{r\le q}\exp(L\sigma(r))
 \le\sum_{r\le q}\prod_{\substack{p\in\mathcal P\\p\mid r}} e
 \le q\prod_{p\in\mathcal P}(1+(e-1)/p)
 \le q\exp((e-1)S).
$$

Here the second inequality follows by expanding the product of $1+(e-1)\mathbf 1_{p\mid r}$.

For any $A/b\in W$ with $b>D$, either interval in (4) contains $o(b)$ integers $k\mid A$ such that $\sigma(A/k)\le1$, uniformly in $A,b$. To see this, enlarge it to $2b$ consecutive integers. The mean of $\sigma(k)$ is $\le S/L+S/(2b)=o(1)$, so discard the $o(b)$ integers with $\sigma(k)>1$. Any remaining candidate gives $\sigma(A)\le2$. Thus the primes of $\mathcal P$ not dividing $A$ have reciprocal sum $S'\ge S-2$. The mean square deviation from $S'$ of the number of these primes dividing a uniformly chosen $k$ is $\le S'+O(U^2/b)$, by expanding the square and counting multiples of $p$ and $pp'$ with error at most one. Since $S'\to\infty$, the proportion with none of these primes dividing $k$ is $o(1)$. This proves the interval assertion.

It follows that each such replacement contributes $o(1)$ to the sum of (1) over all $r$ with $\sigma(r)\le1$. Sum over $d$ replacements and apply Markov's inequality to prove the claim.

## Forcing integral replacements

Use $f(r)=r/\varphi(r)$. We will use the estimates

$$
  2^{\omega(r)}\ll r^{1/4},\quad f(r)\ll r^{1/4},\qquad
  \sum_{r\in I}f(r)^2\ll |I|+q^{1/4}
\qquad (5)
$$

for intervals $I\subset[1,q]$. The first two follow prime by prime, allowing an absolute factor for the small primes. For the third, expand $f(r)^2=\sum_{m\mid r} c(m)$ with $c$ multiplicative, supported on squarefree integers and $c(p)=(p/(p-1))^2-1\ll1/p$. The sums of $c(m)/m$ and $c(m)/m^{1/4}$ converge by their Euler products. Counting multiples of $m$ in $I$ proves (5).

For $r\le q/2$ use $s\in[1/2,2/3]$, all units $u\in[h,q)$ if $r\le q/3$, and those in $[h,q-r/2]$ otherwise. We have $s_1u\le h$ and at least $\varphi(r)/3$ choices for large $q$, by inclusion-exclusion with error $O(2^{\omega(r)})$ in the second case. Integral replacements are at least $q$ and cannot hit with $y=0$. Hence outside the exceptional set in the claim,

$$
 q\ll d f(r)/\rho_D .

$$

For $r>q/2$ let $k_r$ be the least integer $k$ with $kr\in W$, taking $+\infty$ when none exists. Put $K_r=\min(k_r,q/h)\ge2$. Use

$$

  s\in[1/K_r,4/(3K_r)],\qquad u\in[h,3K_rh/4].

$$

The number of units $u$ here is at least $K_rh/(4f(r))-O(q^{1/4})$, and integral replacements cannot hit with $y=0$. Thus setting $K_r=q/h$ for the earlier case $r\le q/2$, we have

$$

 K_rh\ll (d/\rho_D+q^{1/4})f(r)
\qquad (6)
$$

outside the exceptional set.

If every $r\in R$ satisfied $K_rh<q$, then $r>q/2$ and $k_rr\in W$ would be $d$ distinct integers, none divisible by $q$. Indeed for $r<r'\le q$,

$$
 \operatorname{lcm}(r,r')\ge rr'/(r'-r)\ge rq/(q-r)>k_rr .
$$

This would contradict the test $t=1/(gq)$. So some $K_rh=q$. If $d\le\sqrt q$, (6) holds for this $r$ by the claim, giving
$q\ll (d H^{1/3}+q^{1/4})q^{1/4}\ll q^{11/12}$,
impossible. Here $\rho_D^{-1}\ll H^{1/3}$ as above.

Consequently $d>\sqrt q$. For those $r$ satisfying (6) and $K_rh=q$ we have $f(r)\gg H^{2/3}$. By (5) there are $O(q/H^{4/3})=o(d)$ such $r$. Hence all but $o(d)$ of $W$ are integral by the same least common multiple argument.

Repeat the tests with $D=1$. Every nonintegral replacement contributes $O(1)$ to the sum of (1) over all $r$ by (4). Since there are only $o(d)$ such replacements, outside a set of $o(d)$ missing $r$ we obtain both

$$
 \sum_{A/b\in W,\,b>1}M_r(A/b;1)\le1/2,\qquad K_rh\ll df(r).
\qquad (7)
$$

Here the sum denotes the bounds in (1), with $s_0=1/2$ or $1/K_r$ as appropriate.

## A surviving test

Fix a large integer $K$ independent of $q$. Among the $r$ satisfying (7), at most $O(d/K)$ have $h>Kd$. On each dyadic interval $T\le h<2T$ starting at $Kd$, (7) forces $f(r)\gg T/d$, giving $O(d^2/T)$ choices by (5). Similarly at most $O(d/K)$ have $K_r>K$. Discard $h<d/K$, then sum $O(d^2/(K^2T))$ over dyadic intervals starting at $d/K$ by using $f(r)\gg KT/d$. In both cases $T>q^{1/4}$ for large $q$ and constants in the bounds are absolute.

For every remaining $r$ we have $K_r h\le K^2d<q$ for large $q$. Thus, except for $O(d/K)+o(d)$ elements, $W$ consists of speeds

$$
 k(q-h'),\qquad 2\le k\le K,\qquad 1\le h'\le Kd.
\qquad (8)
$$

Choose $r$ satisfying (7) with $d/4\le h\le C d$ and $f(r)\le C'$ for absolute constants $C,C'$. Such a choice follows by the first dyadic estimate with a sufficiently large $C$, then by (5) on the interval of length $Cd$. In particular $r>q/2$ for large $q$. Let $P$ be the product of primes $\le K$. Take $u\in[h,3h/2]$ coprime to $rP$ and $s\in[1/2,2/3]$. The earlier bound on $y=0$ in (7) still applies since $1/K_r\le1/2$, and no integral replacement hits that way. By inclusion-exclusion the number of these $u$ is

$$
 B\ge (h/2)\varphi(rP)/(rP)-O(2^{\omega(rP)})\gg d/K^{1/3}
$$

for all sufficiently large $q$ depending on $K$, with an absolute lower constant.

No speed (8) can violate any of these tests. A violation needs a positive $y\le K+1$ satisfying

$$
  yu\equiv k(h-h')\pmod r.

$$

Both sides are $O_K(d)=o(q)$, so equality holds. As $(k,u)=1$, we obtain $k\mid y$ and $yu\ge kh>k(h-h')$, impossible. Applying (2) to the remaining $O(d/K)+o(d)$ speeds with $D=1$ and using (7), we need

$$

 B/2\le 32\beta \big(O(d/K)+o(d)\big).
$$

This contradicts the preceding lower bound for $K$ large enough and then $q$ large enough. This proves the proposition.

**Scope.** The argument does not prove that an arbitrary hypothetical strict cover must be close to a dilated initial segment. This structural step is still missing.
