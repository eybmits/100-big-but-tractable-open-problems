[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# A cube-root bound for Type II at primes

**Theorem.** Let $p$ be prime, $m\ge3$ an integer and $p\nmid m$. Count the positive solutions of
$$
 \frac mp=\frac1x+\frac1y+\frac1z
$$
in which exactly two denominators are divisible by $p$. For each $\varepsilon>0$ the count, even with all orders included, is
$$
 \ll_\varepsilon p^\varepsilon\left(1+(p/m^2)^{1/3}\right).
$$
When $m\le3p$ the same bound holds for the expected bit cost of listing every such solution. In particular at $m=4$ the exponent is $1/3$, improving $2/5$ in [Elsholtz and Tao, Proposition 1.7](https://arxiv.org/abs/1107.1010).

The key is to impose a linear congruence before fitting a line to the reciprocal graph. The congruence divides the vertical scale by a factor $a$. The divisor argument on a line is as in the [lattice-line estimate](lines.md).

## 1. Parameters and elementary estimates

Order the denominators as $x\le y\le z$. We have $x\le3p/m\le p$ with equality at $p$ only if $m=3$ and all three are $p$. Thus $x$ is the exceptional denominator coprime to $p$, and we may write
$$
 x=acd,\quad y=pabd,\quad z=pbcd,\qquad
 mabcd=pb+c+a,\quad pb\ge c\ge a .
$$
Here $a,b,c$ are pairwise coprime and $p\nmid acd$. For completeness, divide $y,z$ by $p$ and clear the denominators in $m=p/x+1/(y/p)+1/(z/p)$. The largest prime-power exponent in $x,y/p,z/p$ is attained at least twice, as otherwise reduction modulo that prime after multiplication by the least common multiple is impossible. At $p$ the unique largest exponent could not occur in $x$, since $p\nmid x$. Remove the common gcd $d$ and assign each remaining prime power to its pair to obtain the displayed parametrization.

Set
$$
 f=macd-p,\qquad g=mabd-1 .
$$
Then $bf=a+c$, $cg=pb+a$, and
$$
 fg=p+ma^2d.
 \tag{1}
$$
All parameters are polynomially bounded in $2p$, since $x\le p$, $y\le2px$ and $z\le pxy$ by clearing the positive residual fractions.

Use $\ll_*$ to allow a factor $O_\eta(p^\eta)$ for each $\eta>0$. It absorbs the dyadic decompositions and divisor estimates on all nonzero integers of polynomial size. Use dyadic intervals $a\sim U,b\sim V,c\sim W,d\sim H,f\sim F$, each of the form $[U,2U)$. Keep only boxes with
$$
 p/(8m)\le UWH\le3p/m,\qquad W/(4V)\le F\le4W/V.
$$
These are necessary by $pb\ge c\ge a$.

For a box count $M$,
$$
 M\ll_* 1+\min\{F/m,UV,VH\}.
 \tag{2}
$$
Indeed $f\equiv-p\bmod m$, and a fixed $f$ fixes $acd$, then $b$ for each factorization. For fixed $a,b$ use $c\mid pb+a$. For fixed $b,d$ use
$$
 (mbda-1)(mbdc-1)=mpb^2 d+1.
$$

## 2. A line in each short interval

Fix $a$ with $p\nmid a$. Set $s=cd$, $t=bd$, so $f=ma s-p$ and $g=ma t-1$. The equation reads
$$
 ma s t=pt+s+ad .
$$
Choose $0\le q<a$ with $pq\equiv-1\bmod a$. Thus $t=qs+aj$ for an integer $j$. By (1),
$$
 j=\Phi(s)+d/f,\qquad
 \Phi(s)=\frac p{ma^2(ma s-p)}+\frac1{ma^2}-\frac q a s .
$$
The variable $s$ lies in an interval of length $F/(ma)$, and
$$
 0<\Phi''(s)=\frac{2pm}{(ma s-p)^3}\le\frac{2pm}{F^3}.
$$

Partition that interval into pieces of length at most
$$
 D=\rho F\min\{(pm)^{-1/3},H^{-1}\}
$$
for a sufficiently small absolute $\rho>0$. On a piece the deviation of $j$ from the tangent line to $\Phi$ at its left endpoint is at most
$$
 B_*=pmD^2/F^3+2H/F.
$$
For any three solutions in the piece the determinant with rows $(1,s,j)$ is integral. Translate $s$ to start at zero and subtract the tangent line from $j$. The determinant has magnitude at most
$$
 6D B_*\le6(\rho^3+2\rho)<1.
$$
It therefore vanishes. All solutions in a piece lie on a single affine line of polynomial height, since the rank of the rows is at most two and their entries are polynomially bounded.

Change variables from $s,j$ back to $s,t$ and clear denominators. If the constant term of the line is nonzero, then $d$ divides it since $s=cd,t=bd$. For each divisor choice, factor (1) to obtain $f,g$ and then $c,b$. If the line goes through the origin, the ratio $b/c=t/s$ is fixed, so coprimality determines $b,c$ and the equation determines $d$. Thus each piece contains $\ll_*1$ solutions.

There are $O(1+F/(maD))$ pieces at this $a$. Summation over $a\sim U$ gives
$$
 M\ll_* U+(p/m^2)^{1/3}+H/m .
 \tag{3}
$$

## 3. Combining the estimates

Put $P=(p/m^2)^{1/3}$. By (2) assume $F/m, UV, VH\ge P$. Then $W\gg m P V$, so $UWH\le3p/m$ gives $U V H\ll p/(m^2P)=P^2$. The lower bounds on $UV,VH$ now give $U,H\ll P$. Formula (3) proves the theorem.

## 4. Finding the line before finding any solutions

The elementary bounds (2) are constructive using the expected-time factorization method in [§4 of the square-root algorithm](pointwise.md). We give an explicit way of finding a line for (3).

Use a dyadic length within a factor two below $D$ and call the new length $D$. Take $\rho=2^{-10}$. Write $s_0$ for the left endpoint of the piece, and let $E$ be the determinant-one rational matrix sending the row $\mathbf x=(1,s,j)$ to
$$
 \mathbf x E=(1,s-s_0,j-\Phi(s_0)-\Phi'(s_0)(s-s_0)).
$$
Set $W_0=\operatorname{diag}(1,D,B_*)$. By [Lenstra, Lenstra and Lovász, (1.9) and Proposition (1.26)](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=3), lattice reduction on $W_0 E^{-1}\mathbb Z^3$ gives a nonzero vector $\mathbf v=W_0 E^{-1}\mathbf z$ with
$$
 \|\mathbf v\|_2\le\sqrt2(D B_*)^{1/3}.
$$
Clear a common denominator for the reduction and undo the scaling afterwards. Every solution satisfies $\|\mathbf x E W_0^{-1}\|_\infty\le1$, so
$$
 |\mathbf x\mathbf z|\le\sqrt3\,\|\mathbf v\|_2<1.
$$
Thus the integral linear expression $\mathbf x\mathbf z$ is zero for every solution. If this is a nonzero constant the piece is empty. Otherwise use this line for the divisor argument in §2.

The matrices and their inverses have entries of polynomial height, and so does $\mathbf z=E W_0^{-1}\mathbf v$. Reduction in fixed dimension costs polynomial time in $\log(2p)$. Checking all restrictions, sorting, removing duplicate outputs and returning all requested orders preserve the stated bound. $\square$

## 5. Divisibility by a general denominator

**Corollary.** For any positive integers $m,n$, the number of ordered positive triples representing $m/n$ in which at least two denominators are divisible by $n$ is
$$
 \ll_\varepsilon n^\varepsilon\left(1+(n/m^2)^{1/3}\right).
$$
The same bound applies to the expected bit cost of listing the triples when $m\le3n$. There is no coprimality assumption on $m,n$.

Choose two denominators divisible by $n$, write them as $nu,nv$ with $u\le v$, and call the remaining denominator $x$. Put
$$
 h=(n,x),\qquad A=n/h,\qquad X=x/h .
$$
Then $(A,X)=1$ and
$$
 m=A/X+1/u+1/v .
$$
There are $\tau(n)$ possible values of $h$. For each one, reject $m>A+2$ immediately.

If $X\le3A/m$, use §§1–4 with $p,x,y/p,z/p$ replaced by $A,X,u,v$. Indeed the largest-exponent argument uses only $(A,X)=1$, so $X=acd$, $u=abd$, $v=bcd$ with $a,b,c$ pairwise coprime. The relation $mabcd=Ab+c+a$ and $u\le v$ give $c\ge a$, hence $c\le bf\le2c$ where $f=macd-A$. Also $A<macd\le3A$. These are all the size bounds required for the box tests. The congruence for the line argument needs only $(A,a)=1$. All parameters have polynomial size, since
$$
 u\le\frac{2X}{mX-A}\le2X,\qquad v\le Xu
$$
by the remaining positive fractions. Thus the estimate and algorithm give $\ll_\varepsilon A^\varepsilon(1+(A/m^2)^{1/3})$ for this case.

If $X>3A/m$, then $1/u+1/v>2m/3$, so $u<3/m$. There are at most two choices. For each of them $r=mu-1$ is positive and
$$
 (rX-Au)(rv-u)=Au^2.
$$
Both factors are positive by the equation. Factoring $Au^2$ therefore recovers all candidates in expected cost $\ll_\varepsilon A^\varepsilon$.

Summing over $h\mid n$ with a smaller input exponent absorbs $\tau(n)$. Restore every permutation, check all restrictions and sort to remove duplicates, including choices made when all three denominators are divisible by $n$. The extra logarithmic cost is absorbed by the same adjustment. $\square$
