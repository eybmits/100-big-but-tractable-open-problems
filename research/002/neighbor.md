[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Failure of a one-denominator induction

The easy fraction $4/(p-1)$ suggests keeping two terms and changing the third to represent $4/p$. The following example rules out that step even when the initial representation is chosen freely.

**Proposition.** Put $q=98\,680\,457$, $m=6q$ and $p=4m+1=2\,368\,330\,969$. Both $p$ and $q$ are prime. The two fractions $1/m$ and $4/p$ admit decompositions into three positive unit fractions, but no pair of such decompositions has two terms in common, counting multiplicity.

Indeed, three copies of $1/(3m)$ give $1/m$. A triple for $4/p$ appears in the verification below. Suppose the changed denominator is $z_0$ in the first representation and $z$ in the second. Since
$$
 \frac1{z_0}-\frac1z=\frac1{pm},
$$
we have $pm+z\mid (pm)^2$. As $pm+z>m^2$, it must be divisible by $p$. Hence $z=pY$ with $d=m+Y\mid pm^2$. The remaining two fractions must sum to $(4Y-1)/(pY)$.

For a reduced fraction $A/N$, a binary split exists exactly when some two divisors of $N$ sum to $0$ modulo $A$. For necessity write the two denominators as $gu,gv$ with $\gcd(u,v)=1$. Clearing fractions gives $uv\mid N$ and $A\mid u+v$. For sufficiency, any common factor of the divisors is coprime to $A$, so we may first divide it out. Then take $g=N(u+v)/(Auv)$.

There are 54 divisors $d=j q^i p^e$ of $pm^2$, with $j\mid36$, $0\le i\le2$ and $0\le e\le1$. Fourteen have $d\le m$. The code checks 31 others. The nine remaining cases have $d=p j q^2$. Here
$$
 A=4j q^2-1,\qquad N=Y=\frac{Ap+1}{4}.
$$
If the split exists take $u\le v$ coprime, $uv\mid N$, $u+v=LA$, and write $s=N/v$. Then $u\mid s$ and $s\le 2N/A <12q+1$. We obtain
$$
 \lambda=4sL-p=\frac{1+4su}{A}\in(0,145),\qquad
 c=\frac{\lambda+1}{4}\in\{1,\ldots,36\}.
$$
Now $su=\lambda j q^2-c$ divides $s^2$, hence also $(sL)^2=(6q+c)^2$. The quotient $B=(6q+c)^2/(su)$ is a positive integer less than 37, using $q>10^4$. But then
$$
 0<(B\lambda j-36)q^2=12cq+c^2+cB<q^2,
$$
a contradiction.

## Reproducible verification

The following Python code checks primality, the remaining divisor cases, and a solution at $p$ with unrestricted denominators.

```python
"""One-term update obstruction, Python 3, exact arithmetic only."""
from math import gcd, isqrt

q = 98680457
m = 6*q
p = 4*m + 1
assert all(z % d for z in (p,q) for d in range(2, isqrt(z)+1))
def divs(n):
    return {e for i in range(1, isqrt(n)+1) if n%i == 0 for e in (i,n//i)}

tried = 0
for j in divs(36):
    for k in (1, q, q*q):
        for l in (1, p):
            d = j*k*l
            if d <= m or (l == p and k == q*q):
                continue
            Y = d-m
            g = gcd(4*Y-1, p*Y)
            A, N = (4*Y-1)//g, p*Y//g
            D = {1}
            for f in (p,q):
                while N%f == 0:
                    N //= f
                    D |= {f*x for x in D}
            R = {x*y % A for x in D for y in divs(N)}
            assert all((-r) % A not in R for r in R)
            tried += 1
assert tried == 31

# Large cases use the lemma in neighbor.md
assert q > 10000 and 12*36*q + 36**2 + 36*37 < q*q

# A solution to 4/p, independent of the update
x,y,z = 592082750, 45233937342415500, 15304133722871463361500
assert p == 2368330969 and 4*x*y*z == p*(x*y+y*z+z*x)
print("31 finite exclusions, 9 covered by the lemma. Witness checked.")

```

## Why the Type II branch cannot repair this induction

More generally, suppose $2\le M<p$, with $p$ an odd prime. A one-denominator update from $4/M$ to $4/p$ can give a Type II solution only when $M\equiv2\pmod4$.

Set $g=\gcd(4,M)$, $m=M/g$, $c=4/g$ and $s=cp-4m$. Then $s>0$ and $\gcd(s,pm)=1$. If $z_0$ changes to $z$, then $z_0=pmz/(pm+sz)$, hence $pm+sz\mid(pm)^2$. As before $z=pY$ and $d=m+sY\mid pm^2$. Put $S=4Y-1$. The sum of the unchanged terms is $S/(pY)$.

If $p\mid d$, the identity $4d=cp+sS$ gives $p\mid S$. The unchanged pair then has reduced denominator coprime to $p$, so either both terms have denominators divisible by $p$ or neither does. All three denominators cannot be divisible by $p$, since then their reciprocals sum to at most $3/p$. The solution is Type I.

If $p\nmid d$, then $p\nmid S$ and $d\mid m^2$. Since $d\mid(m-d)^2=s^2Y^2$ and $\gcd(s,d)=1$, we have $d\mid Y^2$. Every prime factor $r$ of $Y$ has Jacobi symbol $(r/S)=1$. For odd $r$ this follows by quadratic reciprocity from $S\equiv-1\pmod r$ and $S\equiv3\pmod4$. For $r=2$ use $S\equiv7\pmod8$. Thus $(cp/S)=(4d/S)=1$. If $c=1$ or $4$, then $(p/S)=1$, and every divisor of $pY$ has symbol $+1$. Two such divisors cannot sum to zero modulo $S$, because $(-1/S)=-1$. The binary criterion excludes the split. This leaves only $c=2$, i.e. $M\equiv2\pmod4$, and then $Y$ must be odd by the same argument.

## Exact classification of updates ending in Type II

**Theorem.** Let $p$ be an odd prime and $2\le M<p$. A one-denominator update from $4/M$ to a decomposition of $4/p$ with exactly two denominators divisible by $p$ exists if and only if
$$
 M=p-1,\qquad p=4a(a+r)-1,\qquad r^2-2a^2=-1
$$
for some positive integers $a,r$. In particular $p\equiv7\pmod8$. This rules out every such update for the primes $p\equiv1\pmod4$.

**Proof.** By the previous argument $M=2m$ with $m$ odd. Write $u=p-M>0$ and use the notation there. The changed denominator in the final triple is $pY$, where $Y$ is odd, $S=4Y-1$, and the positive integer $d$ satisfies
$$
 2d=p+uS,\qquad d\mid Y^2.
 \tag{1}
$$
Write the second multiple of $p$ as $pZ$, the remaining denominator as $x$, and $Y=La$, $Z=Lb$ with $(a,b)=1$. Then
$$
 pLab=(4Lab-a-b)x.
$$
Since $p\nmid x$, the integer $h=(4Lab-a-b)/p$ is positive, divides $Lab$, and is coprime to $ab$. Thus $L=ht$ with $t$ a positive integer. We have
$$
 Y=hta,\qquad hp+a=Sb,\qquad (h,a)=1.
$$
In particular $h,t,a$ are odd.

Set $e=Y^2/d$. By (1), $S\mid 2hd+a$, so multiplying by $8e$ and using $16Y^2\equiv1\pmod S$ gives $S\mid h+8ae$. Define
$$
 k=\frac{h+8ae}{S},\qquad v=\frac{h+k}{4a}=htk-2e.
$$
Both $k,v$ are odd positive integers. Since $e\mid(hta)^2$ and $htk\equiv v\pmod e$, we have $e\mid(av)^2$. Put $D=(av)^2/e$. Then
$$
 (h+k)^2=8D(htk-v),\qquad d=\frac{Dh^2t^2}{v^2}.
 \tag{2}
$$

To descend, put $g=(h,k)$. Since $(h,4a)=1$, we have $g\mid v$. Define $H=h/g$, $K=k/g$ and $V=v/g$. Then $H,K$ are coprime and $4V\mid H+K$. In particular $(V,H)=1$. The second identity in (2) now gives $V^2\mid Dt^2$, hence $V\mid G:=Dt$. Set $F=DV/g=GV/(gt)$. By (2),
$$
 (H+K)^2=8(GHK-F).
 \tag{3}
$$
Thus $F$ is a positive integer.

Hold $g,t,V,G,F$ fixed. For any positive coprime pair satisfying (3) and $4V\mid H+K$, order it as $H\ge K$. If $H>(4G-1)K$, replace $H$ by the other root
$$
 H'=(8G-2)K-H=\frac{K^2+8F}{H}.
$$
This is a positive integer smaller than $H$. It preserves coprimality and the sum condition, since $H'+K=8GK-(H+K)$ and $V\mid G$. Reorder and repeat. The sum decreases until
$$
 K\le H\le(4G-1)K.
$$
Both entries are odd. They cannot be equal since then they would both be one, contradicting $4V\mid H+K$. Thus $H-K\ge2$. The upper bound on $H$ gives
$$
 \frac{GK(H-K)}2\le GHK-\frac{(H+K)^2}{8}=F
 =\frac{GV}{gt}\le\frac{G(H+K)}{4gt}.
$$
It follows that
$$
 2gtK\le 1+\frac{2K}{H-K}\le1+K.
$$
Consequently $g=t=K=1$, $H=3$, $V=1$, and (3) gives $G=F=1$.

Returning to the original pair $h,k$, we have $D=v=t=1$. Thus
$$
 h+k=4a,\qquad (h+k)^2=8(hk-1),\qquad
 d=h^2,\qquad S=h(h+k)-1\ge h^2.
$$
By (1), $u=1$, so $M=p-1$ and $p=h^2-hk+1$. In particular $h>k$. Put $r=(h-k)/2$. The first two identities give $r^2-2a^2=-1$, and substitution yields $p=4a(a+r)-1$. Both $r,a$ are odd by reduction of the Pell equation modulo four, so $p\equiv7\pmod8$.

Conversely, suppose the displayed conditions hold. Put $b=a+r$ and $h=2a+r$. Then $p=4ab-1$ and $p-1=2rh$. There is an update
$$
 \begin{aligned}
 \frac4{p-1}&=\frac1{ab}+\frac1{phb}+\frac1{par},\\
 \frac4p&=\frac1{ab}+\frac1{phb}+\frac1{pah}.
 \end{aligned}
$$
Indeed $h=a+b$ gives the second identity and $1/(par)-1/(pah)=2/(prh)$ gives the first. The second triple has exactly two multiples of $p$. This proves the equivalence. $\square$

The initial examples $(a,r)=(1,1)$ and $(5,7)$ give $p=7$ and $239$. The theorem concerns a particular induction step. It leaves unrestricted Type II decompositions and general Type I updates open.

## Starting from a larger input

For primes of interest, a corresponding classification holds for a full interval above $p$.

**Theorem.** Suppose $p\ge41$ is a prime congruent to $1$ modulo four and $p<M\le7p/6$. Put $u=M-p$. There is a pair of three-term decompositions of $4/M$ and $4/p$ with two terms in common if and only if
$$
 p=2h^2+u(4ha-1),\qquad
 h=2a+r,\qquad a>0,\qquad r^2-2a^2=-1,
 \tag{4}
$$
where $a,r$ are integers and either sign of $r$ is allowed. In particular $p\equiv1\pmod8$ requires $u\equiv5\pmod8$.

**Proof.** Write $x_0,x$ for the changed denominators, in that order. Suppose first $p\nmid x$. Since
$$
 \frac1x-\frac1{x_0}=\frac{4u}{pM},
$$
we have $x_0=pK$. Clearing the denominators and reducing modulo $p$ gives $4K+1=pk$ for a positive integer $k\equiv1\pmod4$. Thus
$$
 x=\frac{M(pk-1)}{4(1+uk)}
 \ge\frac{p(p-1)}{4(1+p/6)}>p.
$$
The final triple must have a denominator divisible by $p$. It cannot have two, since then every denominator would be at least $p$. Write the unchanged terms as $1/y$ and $1/(pY)$, where $p\nmid y$. From the final triple, $p\mid4Y-1$, so $4Y=pA+1$ with $A\equiv3\pmod4$ positive. The initial triple gives
$$
 \frac4M-\frac1y=\frac1{pY}+\frac1{pK}=4T,\qquad
 T=\frac1p\left(\frac1{pA+1}+\frac1{pk-1}\right).
$$
The integer $d=4y-M$ is positive and satisfies
$$
 d=\frac{T M^2}{1-TM}.
$$
We have $p^2T<11/8$ and $TM<1/24$, so $d<(49/36)(11/8)(24/23)<2$. If $k=1$ then $p^2T>1$, giving $d>1$. If $k\ge5$, then $p^2T<3/5$ and $d<(49/36)(3/5)(24/23)<1$. Both possibilities are impossible.

Thus $x=pY$. Set $g_0=(4,M)$, $m=M/g_0$, $c=4/g_0$, $s=cp-4m=-cu$, and $S=4Y-1$. The old denominator is
$$
 x_0=\frac{pmY}{d},\qquad d=m+sY=\frac{p-uS}{g_0}.
$$
Here $0<d<p$, so $p\nmid S$, and the unchanged pair sums to $S/(pY)$. Exactly one denominator of that pair is divisible by $p$. Also $d\mid mY$, whence $d\mid Y^2$ since $m\equiv-sY\pmod d$ and $(s,d)=1$. The Jacobi argument above applies unchanged to $4d=cp+sS$. It gives $c=2$ and odd $Y$.

Now $2d=p-uS$ still gives $2d\equiv p\pmod S$. The preceding Vieta descent uses only this congruence, $d\mid Y^2$, and the Type II triple up to its conclusion $h+k=4a$, $(h+k)^2=8(hk-1)$, $d=h^2$ and $Y=ha$. It therefore gives $p=2h^2+u(4ha-1)$ and $r=(h-k)/2$ satisfies (4). Since $h,a$ are odd and $4ha-1=h^2+2a^2\equiv3\pmod8$, the stated restriction on $u$ follows.

Conversely, (4) gives $h>0$ and $4ha-1=h^2+2a^2$. Write $b=h(u+2)-a$. Then $4ab=p+u+2>0$ and $M=2h(h+2ua)$. Direct addition gives
$$
 \begin{aligned}
 \frac4M&=\frac1{ab}+\frac1{phb}+\frac1{pa(h+2ua)},\\
 \frac4p&=\frac1{ab}+\frac1{phb}+\frac1{pha}.
 \end{aligned}
$$
This proves the claim. $\square$

For example $p=73$, $M=78$ arise from $a=r=1$, $h=3$. The theorem shows that for every prime $p\ge41$ with $p\equiv1\pmod8$, the four inputs $p+1,\ldots,p+4$ all fail to share two terms with any decomposition at $p$.

## Frequency of updates from above

**Corollary.** Among primes $p\equiv1\pmod4$, the relative natural density $\Delta$ of those admitting a one-denominator update from some $M$ in $(p,7p/6]$ exists and satisfies
$$
 \frac{67}{580}\le\Delta<\frac18.
$$
The density can be approximated arbitrarily closely by finite unions of explicit progressions.

In (4) put $k=2a-r$. Then $h,k>0$, $4\mid h+k$, and $h^2+k^2+8=6hk$. They are odd and coprime since $r,a$ are coprime and odd. The descent of (3) with $G=F=1$ shows every such unordered pair lies on the sequence
$$
 (1,3),\ (3,17),\ (17,99),\ldots,\qquad
 (h,k)\longmapsto (k,6k-h)\quad(h<k).
$$
Indeed, the only other move by a root replacement decreases the larger entry, and the next pair above is the unique larger one. Conversely these pairs satisfy the equation and the divisibility condition, so $a=(h+k)/4$, $r=(h-k)/2$ recover (4) in either order.

For each pair list the two moduli $h(h+k)-1$ and $k(h+k)-1$. Simple substitution of the recurrence gives the sequence
$$
 S_0=3,\quad S_1=11,\quad S_{i+2}=6S_{i+1}-S_i-4.
$$
The next terms are $59,339,1971,11483$, and $S_{i+1}>5S_i$ for $i\ge1$. The modulus $3$ would require $u=(p-2)/3>p/6$. For each other modulus, using the corresponding ordered $h$, the condition is
$$
 p\equiv2h^2\pmod{S_i},\qquad p>2h^2.
$$
Indeed $u=(p-2h^2)/S_i$ then lies in $(0,p/6]$. Each progression is primitive and has relative density $1/\varphi(S_i)$ among the stated primes by the prime number theorem in arithmetic progressions.

For completeness the tail of their union has upper relative density tending to zero. For $S_i\le\sqrt X$, the [Brun–Titchmarsh inequality](https://math.dartmouth.edu/~carlp/aks240817.pdf#page=36) bounds the count up to $X$ by $4X/(\varphi(S_i)\log X)$. For $\sqrt X<S_i<X$ each progression contains at most $1+\sqrt X$ integers up to $X$, and there are $O(\log X)$ such moduli. Larger moduli cannot occur since $u\ge1$. Since $\varphi(s)\ge(4/5)s^{3/4}$ for odd $s$ by multiplication over prime powers, the reciprocal totient series converges. Thus the finite-union densities tend to $\Delta$.

The moduli $11,59$ give the lower bound by inclusion and exclusion. The union bound and $S_5>10^4$, $5^{3/4}>3$ give
$$
 \Delta\le\sum_{i\ge1}\frac1{\varphi(S_i)}
 \le \frac1{10}+\frac1{58}+\frac1{224}+\frac1{1296}+\frac3{1600}<\frac18.
$$
This proves the corollary.
