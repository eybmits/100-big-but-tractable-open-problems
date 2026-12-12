# Modular common factors when the exponent set has small doubling

[Technical notebook](../notes.md)

This is an addendum to the [modular argument](../modular.md). Let $P$ be monic irreducible in $\mathbb Z[X]$ with nonzero constant coefficient, noncyclotomic and of degree $d$. Let $p$ be prime and $\bar U\in\mathbb F_p[X]$ nonzero of degree $N\ge1$ with $k$ terms. Assume
$$
  \deg\gcd(P\bmod p,\bar U)\ge\eta d,\qquad 0<\eta\le1 .
$$
Put $A=\operatorname{supp}\bar U\cup\{0\}$. For integer sumsets write $mA=A+\cdots+A$ with $m$ summands, $0A=\{0\}$, and define
$$
   L=\left\lceil |3A-2A|/|A|\right\rceil .
$$
**Claim.** With $h=\log M(P)$,
$$
 h\gg_{L,\eta}
 \frac{d}{N\, k(\log(2k))^{L}} .
 \tag{1}
$$
In particular the dependence on the number of terms is polynomial when the exponent set has bounded doubling. The prime, coefficients and exponents need no further bounds.

Indeed $|A+A|\le K|A|$ implies $L\le\lceil K^5\rceil$ by Plünnecke–Ruzsa, as in [Petridis, Theorem 1.2](https://arxiv.org/pdf/1101.3507). For completeness choose a nonempty $X\subseteq A$ minimizing $\lambda=|X+A|/|X|\le K$. For any finite $D$ one has $|D+X+A|\le\lambda|D+X|$. To see this add the translates $b+X$, $b\in D$, one by one. If $b+X_0$ is the portion of the new translate already in the preceding union, then $b+X_0+A$ is already covered after adding $A$. Thus the number of new elements after adding $A$ is at most $|X+A|-|X_0+A|\le\lambda(|X|-|X_0|)$. Summing proves the inequality, and iteration gives $|X+mA|\le K^m|X|$. Fix one representation $w=u-v$, $u\in3A,\ v\in2A$, for each $w\in3A-2A$. The pairs $(u+x,v+x)$ for $x\in X$ encode $w,x$ injectively, so $|3A-2A||X|\le |3A+X||2A+X|\le K^5 |X|^2$, as claimed. If doubling is initially bounded for the support alone, adjoining zero increases its doubling constant by at most two.

## 1. Growth of the sumsets

Let $C=A-A$. Choose a maximal set $Y\subseteq 2C$ such that the translates $y+A$ are disjoint. They lie in $2C+A=3A-2A$, so $1\le |Y|\le L$. Maximality gives $2C\subseteq Y+C$. Induction yields
$$
  S_m:=mC \ \subseteq\ (m-1)Y+C,\qquad
  |S_m|\le L(k+1)m^{L-1}\quad(m\ge1).
 \tag{2}
$$
Here $|C|\le L|A|\le L(k+1)$, and a sum of exactly $m-1$ elements of $Y$ is specified by the multiplicities of all but one of its members, each at most $m-1$.

We also have
$$
  |S_{2m}|\le J |S_m|,\qquad J=(8L+1)^L .
 \tag{3}
$$
Indeed $S_{2m}\subseteq(2m-1)Y+C$. Write each multiplicity in the sum of $2m-1$ elements as a quotient times
$B=1+\lfloor(m-1)/(2L)\rfloor$ plus a remainder in $[0,B-1]$. The total of the remainders is at most $(m-1)/2$. Since $Y\subseteq2C$ and $0\in C$, the sum corresponding to the remainders plus the last member of $C$ lies in $S_m$. Each quotient is at most $8L$, directly when $m=1$ and otherwise since $(2m-1)/B<4mL/(m-1)\le8L$. Hence $S_{2m}$ is covered by at most $J$ translates of $S_m$.

## 2. Auxiliary polynomial

Take $l=\lceil4\log(2J)/\eta\rceil$ and $j=\lceil C_{L,\eta}\log(2k)\rceil$. Choose the constant sufficiently large that
$$
   \log_2\big(L(k+1)(2lj)^{L-1}\big)\le j\eta/4
$$
for every $k\ge1$, possible since $\log j$ grows sublinearly in $j$ and $\log(k+1)\le j/C_{L,\eta}$. By (3), for some multiple $D$ of $j$ in $(lj,2lj]$ we have
$$
 |S_{D-j}|\ge(1-\eta/4)|S_D|.
$$
Otherwise growth over the $l$ steps exceeds $(1-\eta/4)^{-l}\ge e^{l\eta/4}>J$. By (2) we have
$$
  s=|S_D|\ll_{L,\eta} k(\log(2k))^{L-1},\qquad \log_2 s\le j\eta/4 .
$$
Lift $\bar U$ with the same support to $U\in\mathbb Z[X]$. As $A\subseteq C$, multiplication by $U^j$ takes Laurent polynomials supported on $S_{D-j}$ to ones supported on $S_D$. It is injective modulo $p^j$ by the unit leading coefficient. The image subgroup modulo $p^j$ has at most $p^{j\eta s/4}$ cosets. Put $B=\lfloor p^{j\eta/2}\rfloor$. Among all integer vectors on $S_D$ with entries in $[0,B]$, one coset contains at least
$$
 (B+1)^s p^{-j\eta s/4}\ge (B+1)^{s/2}
$$
points. Take the difference of any two distinct such points and multiply by $X^{DN}$ to clear the negative exponents. This gives
$$
  0\ne V=U^j W+p^j Z,\qquad
  \deg V\le2DN,\qquad
  \sum_i |V_i|\le s p^{j\eta/2}\le p^{3j\eta/4},
$$
with $W,Z$ ordinary integer polynomials since the original supports lie in $[-DN,DN]$. The shift preserves both the term count and coefficient length.

By [Sections 3 and 4 of the modular argument](../modular.md), if even one of these differences has $\operatorname{Res}(P,V)\ne0$ then
$$
  h\ge\frac dN\frac{j\eta\log p}{8D}\gg_{L,\eta} d/N .
$$
In the other case every such difference is divisible by $P$. Let $E\subseteq\mathbb R^s$ be their real span, using the $s$ positions in $DN+S_D$, and write $r=\dim E$. Projection onto some $r$ of the coordinates is injective on $E$ by a nonzero minor. All points from the chosen coset in our box belong to one translate of $E$, so their number is at most $(B+1)^r$. Thus $r\ge s/2$.

The orthogonal projection $\Pi$ onto $E$ has trace $r$, so some diagonal entry $\Pi_{ii}$ is at least $1/2$. The vector $w=\Pi e_i$ is nonzero and $w_i=\|w\|_2^2$, giving
$$
   \frac{\max |w_j|}{\sum |w_j|}
   \ge\frac{\|w\|_2}{\sqrt s}\ge (2s)^{-1/2}.
$$
This vector represents a real polynomial of degree at most $2DN$ divisible by $P$. The [characteristic-zero factor estimate](../bounds/factor.md) applies to arbitrary real or complex coefficients, so $h\gg d/(DNs)$. Inserting the bounds on $D,s$ proves (1).

This is a better term-count dependence for this structured class. It does not impose bounded doubling or produce a modular relation for a general polynomial.


## 3. A direct characteristic-zero consequence

Suppose $P$ divides a degree-$N$ polynomial $U$ over $\mathbb C$, with $k$ nonzero terms and support $A_0$ satisfying $|A_0+A_0|\le K k$. Then
$$
  h\gg\frac{d}{N K^2 k}.
$$
Indeed the $k$ multiples $X^a U$, $a\in A_0$, are linearly independent and supported in $A_0+A_0$. As above, orthogonal projection onto their complex span gives a vector with largest coefficient at least $\sqrt{k}/|A_0+A_0|$ times its coefficient length. This polynomial has degree at most $2N$ and remains divisible by $P$, so the characteristic-zero factor estimate proves the assertion.
