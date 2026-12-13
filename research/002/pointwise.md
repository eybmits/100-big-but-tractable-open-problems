[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# A square-root upper bound for three unit fractions

Let $f_3(m,n)$ denote the number of triples $x\le y\le z$ of positive integers with $m/n=1/x+1/y+1/z$. Equal denominators are allowed. All constants in the following bound are uniform in the positive integers $m,n$.

**Theorem.** For every $\varepsilon>0$,

$$
 f_3(m,n)\ll_\varepsilon n^\varepsilon (n/m)^{1/2}.
 \tag{1}
$$

In particular no prime input $p$ has more than $O_\varepsilon(p^{1/2+\varepsilon})$ Erdős–Straus decompositions. This is an upper bound and does not establish that even one decomposition exists.

The starting points are the relative greatest common divisors in [Elsholtz–Planitzer, Theorem 1 and §§4–5](https://arxiv.org/abs/1805.02945) and the complementary factors in [Elsholtz–Tao, §§2–3](https://arxiv.org/abs/1107.1010). Theorem 1 and Corollary 2 of the former give $n^\varepsilon(n^3/m^2)^{1/5}$ for the count and expected enumeration time. For a fixed numerator the exponent here is $1/2$ in place of $3/5$, up to $\varepsilon$. The separate Type II estimate of Elsholtz–Tao, Proposition 1.7, has the smaller exponent $2/5$ and remains preferable for that type. We compare **two** factorizations at the same parameter. Their differences satisfy a linear divisibility condition, so we can count those differences before counting the possible parameter values.

## 1. The parameters

Reduce $m/n$ first. This leaves $n/m$ unchanged and can only strengthen the bound. If $m>3n$ there are no solutions, so suppose $m\le3n$ and write $N=n/m\ge1/3$. All quantities below are polynomially bounded in $2n$. Indeed the ordered denominators satisfy $x\le3N$, $y\le2nx$, $z\le nxy$ by clearing the positive residual fractions.

Write the denominators as $g_i u_i$, where $g_i$ is their respective greatest common divisor with $n$. Put $A=n/g_1$, $B=n/g_2$, $C=n/g_3$. There are at most $\tau(n)^3$ choices for these coefficients. We have

$$
 m=A/u_1+B/u_2+C/u_3,\qquad
 (A,u_1)=(B,u_2)=(C,u_3)=1,\qquad (A,B,C)=1 .
$$

Indeed a prime dividing all three coefficients would be coprime to every $u_i$ and divide $m$, contradicting $(m,n)=1$.

At each prime the highest exponent among the three $u_i$ is attained at least twice. Otherwise multiply by their least common multiple and reduce at that prime. Exactly one summand on the right would be nonzero. Taking $d=(u_1,u_2,u_3)$, and assigning each remaining prime power to the pair that shares it, gives

$$
 u_1=acd,\quad u_2=abd,\quad u_3=bcd,\qquad
 mabcd=Ab+Bc+Ca .
 \tag{2}
$$

In particular $(a,AB)=(b,BC)=(c,AC)=1$. By permuting the indices let $Ab$ be a largest summand. Thus $acd\le3A/m$.

We may restrict each of $a,b,c,d$ to a dyadic interval of scale $U,V,W,H$, respectively, using $U\le a<2U$ and so on. Write $\ll_* $ to allow a factor $O_\eta(n^\eta)$ for every $\eta>0$. This absorbs any fixed number of divisor bounds on nonzero integers polynomial in $2n$, the $O((\log(2n))^4)$ boxes and the choices of coefficients.

## 2. Comparing factorizations with the same $a$

Put $R=(B,C)$, $S=(A,C)$ and $T=(A,B)$. Define

$$
 f=macd-A,\qquad g=mabd-B.
$$

By (2) we have $bf=Bc+Ca$ and $cg=Ab+Ca$. Both factors are positive. As $(b,BC)=(c,AC)=1$, we obtain $R\mid f$, $S\mid g$. Multiplication gives

$$
 fg=AB+Cma^2d.
 \tag{3}
$$

We claim that the count in this box is

$$
 \ll_* U+\frac{AB}{m^2 RS U^2}+\frac{CH}{mRS}.
 \tag{4}
$$

Further subdivide into dyadic ranges for $f,g$ of scales $F,G$. For a fixed $a$ represented in the box choose a single reference solution with factors $f_0,g_0$. Every other solution at this $a$ gives signed integers $i,j$ with

$$
 f-f_0=maR i,\qquad g-g_0=maS j.
$$

Indeed $(ma,RS)=1$, and the differences are multiples of $ma$ by definition. Subtract the two identities (3), divide by $ma$ and reduce modulo $a$, using $g_0\equiv-B$ and $f\equiv-A\bmod a$. This gives

$$
 a\mid BR i+AS j .
 \tag{5}
$$

First take $ij\ne0$ and $BR i+AS j\ne0$. There are $O(FG/(m^2 RS U^2))$ possible signed pairs by their ranges, with no additive rounding term needed for nonzero integers. Each such pair permits only $\ll_*1$ choices of $a$ by (5). For that $a$ the reference is fixed, so $f,g$ are determined. Then (3) recovers $d$, and $f,g$ recover $c,b$. Since a nonempty box has $FG\ll AB+CmU^2H$, these pairs contribute at most the last two terms of (4), up to the allowed factors.

When $i=0$, the product $cd=(f_0+A)/(ma)$ is fixed at this $a$, so there are $\ll_*1$ choices and $b$ is determined by $bf=Bc+Ca$. Likewise $j=0$ fixes $bd$. Finally, if $BR i+AS j=0$, then $Bf+Ag$ has the fixed value $Bf_0+Ag_0$. But

$$
 Bf+Ag+2AB=mad(Bc+Ab)>0 .
$$

Thus there are $\ll_*1$ possibilities for $d$ at this $a$. The weighted sum and the product (3) then determine the two factors in at most two ways. These three exceptional cases contribute $\ll_* U$, proving (4).

## 3. Choosing which parameter to hold fixed

Two elementary alternatives suffice for the small products. For fixed $a,c$ the number of possibilities is $\ll_*1$ since $b$ divides $Bc+Ca$, and $d$ follows. For fixed $a,d$, factor (3) and recover $c,b$. For fixed $c,d$ interchange $a,c$ and simultaneously $B,C$. It therefore suffices to handle

$$
 UW>\sqrt N,\qquad UH>\sqrt N,\qquad WH>\sqrt N.
 \tag{6}
$$

Since $UWH\le3A/m$, each of $U,W,H$ is at most $3A/(m\sqrt N)\le3\sqrt N$. In (4) the last term is bounded by

$$
 \frac{CH}{mRS}\le\frac{n H}{mA}\le\frac{3\sqrt N}{m},
$$

using $AC/S\mid n$. The same bound holds in the interchanged argument, whose corresponding term is $BH/(mRT)$.

To control the middle term of (4), take the better of that argument and its interchanged version. Since $(A,B,C)=1$, we have $ABC/(RST)=\operatorname{lcm}(A,B,C)\mid n$. Thus the product of the two middle terms is

$$
 \frac{AB}{m^2 RS U^2}\cdot\frac{AC}{m^2 RT W^2}
 = \frac{A}{m^4 R(UW)^2}\cdot\frac{ABC}{RST}
 \le \frac{n^2}{m^4 N}=\frac{N}{m^2}.
$$

At least one is at most $\sqrt N/m$. In either orientation the other terms are already bounded by $O(\sqrt N)$. This proves (1) after absorbing the finitely many divisor and logarithmic factors.

## 4. Listing all triples in the same expected time

**Corollary.** For reduced $m,n$ with $m\le3n$, all triples can be listed in expected $O_\varepsilon(n^\varepsilon\sqrt{n/m})$ bit operations. The expectation is over the algorithm's random bits for each fixed input. The output is exact.

Use [Lenstra–Pomerance's expected-time factoring theorem](https://www.cs.umd.edu/~gasarch/TOPICS/factoring/rigorous.pdf#page=1) on polynomially bounded integers. Each such factorization, including enumeration of the divisors, costs $\ll_*1$ in expectation. Hence all the small-product cases of §3 are constructive. For example, for fixed $a,c$ factor $Bc+Ca$ to enumerate $b$. For fixed $a,d$ use (3). Check the original equation and the box restrictions on every candidate.

In a remaining box choose the better orientation of §3 before subdividing into the $F,G$ ranges. Skip any box with $UWH>3A/m$ or $FG>AB+8CmU^2 H$. The first inequality uses the choice of largest summand and the second uses (3). Loop over the restricted $a$'s with $(a,AB)=1$. Compute by the Chinese remainder theorem the least nonnegative representatives $f_*,g_*$ with

$$
 f_*\equiv-A\bmod ma,\quad R\mid f_*,
 \qquad
 g_*\equiv-B\bmod ma,\quad S\mid g_* .
$$

Write $f=f_*+maR i$, $g=g_*+maS j$. The dyadic ranges give an integer rectangle in $i,j$. Equation (3) implies

$$
 BR i+AS j\equiv (f_*g_*-AB)/(ma)\pmod a.
 \tag{7}
$$

Find **any** point of (7) in the rectangle, or discard the empty rectangle. It need not be a solution to (2). Take its $f,g$ as the reference $f_0,g_0$. The three lines through this point with $f=f_0$, $g=g_0$, or $Bf+Ag=Bf_0+Ag_0$ are handled by the exceptional cases in §2. For the last line factor $Bf_0+Ag_0+2AB$ to list possible $d$, then use the quadratic equation for $f,g$. All three arguments work for any reference satisfying the stated congruences.

List the remaining lattice points of (7) by recursive bisection of the rectangle, pruning every subrectangle with zero such points outside the three lines. Subtracting the reference now gives exactly the nonzero differences counted in (5), even for points that do not yield a solution. Hence the number of these points over all $a$ in the box is bounded by the last two terms of (4), up to a factor $\ll_*1$. Test each by recovering $d$ from (3) and checking all original conditions. The depth of bisection is logarithmic, so the number of visited rectangles is at most a logarithmic multiple of the number of listed points plus the number of initial rectangles.

For completeness, the count in each subrectangle takes polynomial time in $\log(2n)$. Since $(AS,a)=1$, reduce (7) to $j\equiv \alpha i+\beta\bmod a$. Summing the number of such $j$ in an interval over consecutive $i$ reduces to two sums of the form

$$
 \sum_{i=0}^{k-1}\left\lfloor\frac{u i+v}{w}\right\rfloor.
$$

Extract quotients to make $0\le u,v<w$. For $k>0$ put $h=\lfloor(u(k-1)+v)/w\rfloor$. If $h=0$ the reduced sum vanishes. Otherwise count levels $1$ to $h$ to write it as $kh-\sum_{j=1}^h\lfloor(wj-v+u-1)/u\rfloor$. This is Euclidean recursion on $w,u$. The two axis lines are single progressions, and on the third line (7) is automatic. Its integer points are a one-dimensional progression found by dividing the direction vector $(AS,-BR)$ by the gcd of its entries. All intersections are the reference point. This gives the subtraction by inclusion-exclusion. The same count without line removal finds the initial reference by bisection.

Every integer used outside the factorization subroutine has $O(\log(2n))$ bits, and sorting and removing repeated triples costs at most an additional logarithmic factor in the number of candidates. This proves the claimed time bound.

## 5. A second bound and the consequence for four terms

The following argument adapts the three choices of parameters in [abc1203's December 2026 four-term write-up, §2](https://github.com/abc1203/lean-math-results/blob/main/erdos-148/below-3-16/WRITEUP.md) to three terms. That source reports a Lean proof for a related problem on sums with many terms. We prove the statements used here directly. No Lean check is claimed for this note.

For three terms with $(m,n)=1$ we also have

$$
 f_3(m,n)\ll_\varepsilon n^\varepsilon(1+n^{2/3}/m).
 \tag{8}
$$

Assume $(m,n)=1$ and suppose $x\le y\le z$. Define

$$
 D=(x,y),\quad L=\operatorname{lcm}(x,y),\quad
 \eta=(z,n),\quad \pi=z/(z,L),\quad
 Q=\lfloor z/(\eta\pi)\rfloor,\quad W=x-\lfloor n/m\rfloor.
$$

Each of $D,Q,W$ alone leaves only $\ll_*1$ possibilities for the triple.

* For $D$, take $x,y$ first in the parameterization (2). The product $ad=(u_1,u_2)$ divides $D$. Enumerate these factors and use (3).
* For $Q$, let $L'=L/(z,L)$, so $(L',\pi)=1$. Clearing denominators gives
  $L'(mz-n)=n\pi(x+y)/D$. Thus $\pi\mid n$ and $n/\eta\mid L'$. Dividing by $\eta$ gives $m(z/\eta)\equiv n/\eta\bmod\pi$. Since $(m,\pi)=1$, given $\eta,\pi\mid n$ and $Q$ this fixes $z$. The remaining two-term split of a fixed positive fraction $r/s$ has $\ll_*1$ choices by $(rx-s)(ry-s)=s^2$.
* For $W$, we know $x$ and use the same two-term argument.

If $Q=0$ or $W=1$ the result follows for those triples. Otherwise $W\le2(mx-n)/m$ and $DQ\le xy/n$ since $n/\eta\mid L'$. Hence

$$
 WDQ\le\frac{2(mx-n)xy}{mn}\le\frac{4x^2}m\le\frac{36n^2}{m^3}.
$$

One of the three parameters is at most the cube root of the final bound. Enumerating its possibilities proves (8) for reduced inputs, also with the corresponding expected running time.

**Nonreduced inputs.** If the common factor is $g$, substituting the reduced numerator and denominator into (8) gives the bound $O_\varepsilon(n^\varepsilon(1+g^{1/3}n^{2/3}/m))$. Thus (8) as displayed is a **reduced-input bound**. In applications the factor $g^{1/3}$ must be accounted for.

### Four terms

Let $f_4$ have the analogous meaning for four positive unit fractions. Suppose $(m,n)=1$, $m\le4n$, and set $N=n/m$ and $u_*=m-(n\bmod m)$, the least positive value of $mx-n$ for integral $x>N$. Then

$$
 f_4(m,n)\ll_\varepsilon n^\varepsilon
 \left(N+\sqrt{nN/u_*}+(nN)^{2/3}/m\right).
 \tag{9}
$$

For a fixed smallest denominator $x$ we have $N<x\le4N$. The remaining fraction is $u/(nx)$, where $u=mx-n$. Group these $x$ by $h=(n,x)$. For fixed $h\mid n$, distinct $u$ are separated by at least $mh$. If $u<mh$ there is at most one such $x$ in this group. Apply (1) there, giving $O_\varepsilon(n^\varepsilon\sqrt{nN/u_*})$ choices since $u\ge u_*$. For the rest, $u\ge mh$. Then $(u,nx)\mid h^2$. Indeed after dividing $u$ by $h$, the result is coprime to both $n/h$ and $x/h$. Thus (8) gives at most a constant times

$$
 n^\varepsilon\left(1+\frac{h^{2/3}(nN)^{2/3}}u\right)
$$

possibilities, after adjusting $\varepsilon$.

Summing the nonconstant part at fixed $h$ uses

$$
 \sum_{\substack{N<x\le4N,\ (n,x)=h\\u=mx-n\ge mh}}\frac{h^{2/3}}u\ll\frac{\log(2n)}{mh^{1/3}}.
$$

There are $\tau(n)$ possible groups and $O(N)$ possible $x$ in total, so (9) follows. To list the solutions use the same choice between (1) and (8) in each group and discard triples whose smallest denominator is below $x$. If the remainder exceeds three it is skipped. This gives the same expected running time.

For comparison, the [December write-up, equation (★)](https://github.com/abc1203/lean-math-results/blob/main/erdos-148/below-3-16/WRITEUP.md) gives $n^\varepsilon(1+(nN)^{2/3}/u_*^{1/3})$. At fixed $m$ both estimates have exponent $4/3$. For example, take $m=n+1$ so $u_*=1$. Then (9) gives exponent $1/2$ compared to $2/3$ there. See also [Elsholtz–Planitzer, Corollaries 1 and 2](https://arxiv.org/pdf/2012.05984#page=3).

## Computational checks

Run `python3 factor-checks/lattice.py` from this directory. The [residual enumeration](factor-checks/check.py) and [lattice checks](factor-checks/lattice.py) use integer arithmetic. For all 8,418 reduced pairs with $1\le n\le96$ and $1\le m\le3n$, residual enumeration found 67,679 triples. Of these, 4,325 have ties. Both orientations passed the parameter and box checks. The congruence and exceptional-line algorithm recovered all 2,828 triples in 2,814 nonempty boxes satisfying (6). The rectangle counts agreed with direct enumeration on 3,000 seeded synthetic rectangles. These experiments test components of the proof in §§1–4. The estimates for larger inputs follow from the argument above.
