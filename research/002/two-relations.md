[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Two short-interval relations for unit fractions

This note strengthens the [eight-column argument](determinant.md). We use the [square-root algorithm](pointwise.md) and [lattice recovery method](lattice-recovery.md). The new step uses two relations quadratic in the second variable. Their smallness holds on a whole real neighborhood of the reciprocal curve. This rules out the common factor that could otherwise prevent elimination. An additional rational-function argument lets us keep all values of the parameter $a$ together. For the earlier baseline and the lift, see [abc1203, §§2–4](https://github.com/abc1203/lean-math-results/blob/main/erdos-148/below-3-16/WRITEUP.md).

**Theorem.** For coprime positive integers $m,n$, write $N=n/m$ and $u_*=m-(n\bmod m)$. Let $f_k(m,n)$ count representations of $m/n$ by $k$ positive unit fractions in nondecreasing order of denominators, allowing repetitions. For every $\varepsilon>0$,
$$
 f_3(m,n)\ll_\varepsilon n^\varepsilon
 \left(1+\frac{n^{31/48}}m\right),
 \qquad
 f_4(m,n)\ll_\varepsilon n^\varepsilon
 \left(N+\sqrt{nN/u_*}+\frac{(nN)^{31/48}}m\right).
$$
For arbitrary positive integers $m,n$,
$$
 f_5(m,n)\ll_\varepsilon n^\varepsilon(n^2/m)^{31/24}.
$$
The same bounds apply to the expected bit costs of listing all representations when $m\le kn$. The fixed- and varying-$k$ lifts then use $31/24$ as the five-term exponent, with $31/192$ in the asymptotic estimate relative to Vardi's constant.

## 1. Parameters

Write $\ll_*$ to allow a factor $O_\eta(n^\eta)$ for every $\eta>0$. Put
$$
 Z=n^{1/48},\qquad P=n^{2/3}/m=Z^{32}/m,\qquad X=\max(1,P/Z).
$$
The three-term target is $\ll_*X$. If $m\le Z^{14}$, the square-root estimate suffices since $\sqrt{n/m}\le P/Z$. Assume $m\ge Z^{14}$. We may take $m\le3n$ by rejecting impossible inputs.

Use the parametrization of §1 of the square-root algorithm in order of increasing denominators. For fixed $A,B,C\mid n$ with $(A,B,C)=1$ we have
$$
 mabcd=Ab+Bc+Ca,\quad Ab\ge Bc\ge Ca,\quad
 f=macd-A,\quad g=mabd-B,
$$
$$
 bf=Bc+Ca,\quad cg=Ab+Ca,\quad fg=AB+Cma^2d,
$$
with $(b,c)=1$ and $(a,AB)=(b,BC)=(c,AC)=1$. Put $R=(B,C)$, $S=(A,C)$, $T=(A,B)$. These three gcds are pairwise coprime. Write
$$
 B=RTb_0,\qquad C=RSc_0,\qquad n=AR b_0 c_0 d_0
$$
with $d_0$ integral since $ABC/(RST)=\operatorname{lcm}(A,B,C)\mid n$.

Restrict $a,b,c,d,f$ to dyadic ranges $[U,2U),[V,2V),[W,2W),[H,2H),[F,2F)$ respectively. The number of solutions and the expected cost of listing them in a box are
$$
 \ll_* 1+\min\{I,UH,K\},\qquad
 I=F/(mR),\qquad K=VWH/T .
$$
Indeed $R\mid f$ and $f\equiv-A\bmod m$ specify one class modulo $mR$. A fixed $f$ fixes $acd$ and then, for each factorization, $b$. For fixed $a,d$, factor the product $fg$ to recover $b,c$. Finally $\ell=mbcd-C$ has $a\ell=Ab+Bc$, so $T\mid\ell$ since $(a,T)=1$. Also $\ell\equiv-C\bmod m$ and $0<\ell\le8mVWH$. Each value fixes $bcd$ and hence leaves $\ll_*1$ possibilities. For these and subsequent factorizations use the expected-time method of §4 of the square-root algorithm.

Keep only boxes with $A/(8m)\le UWH\le3A/m$ and $BW/(4V)\le F\le4BW/V$, necessary by the ordering. Then
$$
 I\cdot UH\cdot K
 \asymp\frac{b_0 U W^2H^2}{m}
 \asymp\frac{P^3}{U R^2b_0c_0^2d_0^2}.
$$
Assume all three entries of the minimum are at least $X$, since otherwise the result follows. Set
$$
 \Gamma=I/X\ge1,\qquad L=I,\qquad
 \Lambda=\frac{AB}{mS F},\qquad
 \delta=\frac{8c_0U^2H}{m I}.
$$
Now $s=acd$ and $t=abd$ lie in fixed residue classes $s_0,t_0$ modulo $R,S$ respectively by $R\mid f$, $S\mid g$ and $(m,RS)=1$. Write
$$
 s=s_0+Ri,\qquad t=t_0+Sj,\qquad
 f=mR(i+\alpha),\qquad g=mS(j+\beta).
$$
Then the product $fg$ gives
$$
 L\le i+\alpha<2L,\qquad
 j+\beta=\frac{\Lambda L}{i+\alpha}+e,\qquad 0<e=\frac{Ca^2d}{Sf}\le\delta .
$$

Write
$$
 Y=L\delta,\quad T_*=X^2/Y,\quad
 E=\Lambda X^{-5}Y^2\Gamma^{11}.
$$
The product bound for $I\cdot UH\cdot K$ gives $U^2 c_0H\ll P^3/(\Gamma X^2)\le P Z^2/\Gamma$ and
$$
 \Gamma\ll (P/X)^3\le Z^3,\qquad
 \delta\ll \frac{Z^3}{m\Gamma^2},\qquad
 Y\ll\frac{P Z^2}{m\Gamma}.
$$
Consequently
$$
 T_*\gg Z^{28}\Gamma,\qquad
 T_*^2 E=\Lambda X^{-1}\Gamma^{11}\le Z^{34}\Gamma^{10},
 \qquad E\ll Z^{-22}\Gamma^8,
 \tag{1}
$$
where $X\ge P/Z$ and $\Lambda\le n^2/(m^2 I)$.

## 2. Short relations by lattice reduction

Take a short interval of length $D=\rho\Gamma$, where $\rho$ is a sufficiently small positive absolute constant. Start at its first eligible integer $i_0$ and use $v=i-i_0$, $\xi=i_0+\alpha\in[L,2L)$, $y=j+\beta$. Consider the entire real set
$$
 0\le v\le D,\qquad y=J(v)+e,\quad J(v)=\Lambda L/(\xi+v),\qquad |e|\le\delta.
 \tag{2}
$$
Take $n$ sufficiently large. We may use the geometric Taylor expansion since $D/\xi\le\rho/X\le\rho<1/2$. All constant-factor bounds on functions below apply on all of (2).

For each finite row $\mathbf x$ of monomials in $i,j$ below, our changes of columns have determinant one. If the transformed columns have positive upper bounds $b_1,\dots,b_h$ in absolute value, let $U_0$ be the column transformation matrix and let $W_0$ have these bounds on the diagonal. As in the lattice recovery note, reduce
$$
 W_0 U_0^{-1}\mathbb Z^h.
$$
By [Lenstra, Lenstra and Lovász, (1.8) and Proposition (1.26)](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=3), we obtain independent vectors with product of Euclidean lengths at most $2^{h(h-1)/4}\prod b_j$. Each vector $W_0 U_0^{-1}\mathbf z$ of length below $1/\sqrt h$ gives an integral polynomial $\mathbf x\mathbf z$ with absolute value strictly below one on (2), hence vanishing at every solution in the interval. We call this a short relation.

All the constructions are rational. Use dyadic $D$ between $\rho\Gamma/2$ and $\rho\Gamma$, and round bounds upward by bounded factors if necessary. Only a fixed number of matrix operations on numbers of polynomial height is used. As in the lattice recovery note, this gives polynomial height for all short relations and bit cost polynomial in $\log(2n)$. In particular the operation is independent of knowing any solutions. Throughout we use the indicated column bounds themselves, multiplied if needed by fixed constants to make them valid upper bounds.

### Relations linear in $j$

For $r=1,2,3$ use the columns $1,i,\ldots,i^4$ and $j,ij,\ldots,i^r j$. After translation to $v,y$, form
$$
 w=(\xi+v)y-\Lambda L=(\xi+v)e .
$$
Use the columns $1,v,\ldots,v^4,y,w,vw,\ldots,v^{r-1}w$. In the $y$ column subtract the degree-four Taylor polynomial of $J$, then subtract $w$ times the degree-$(r-1)$ Taylor polynomial of $1/(\xi+v)$. This gives the bound $O(\Lambda X^{-5}+\delta X^{-r})$ for that column. The product of column bounds is
$$
 \ll (\Lambda X^{-5}+\delta X^{-r})Y^r\Gamma^{10+r(r-1)/2}.
$$
The error contribution $\delta^{r+1}\Gamma^{10+r(r+1)/2}$ is $O(Z^{-1})$ in each case by $m\ge Z^{14}$ and $\Gamma\ll Z^3$. Thus unless a short linear relation has been found, the main terms must each be bounded below by a positive constant, by the product-of-lengths estimate. In particular
$$
 E\gg1,\qquad \frac1{E\Gamma^2}\ll Y\ll \frac E\Gamma .
 \tag{3}
$$
One may use a fixed interval size comparable to $\Gamma$ for these tests and subdivide for what follows. Alternatively all tests can use the same smaller $\rho$, since the estimates above used only $D\le\Gamma$. Thus (3) has constants independent of $\rho$.

## 3. Two quadratic relations

Use the fourteen columns
$$
 1,i,\ldots,i^5,\qquad j,ij,\ldots,i^4j,\qquad j^2,ij^2,i^2j^2 .
$$
From (1) and (3),
$$
 \frac{\delta X^4}{\Lambda}
 = \frac{Y^2\Gamma^{10}}{E T_*}
 \ll E\Gamma^7/Z^{28}\ll Z^{-5}.
 \tag{4}
$$
Translate as before and use the columns
$$
 1,v,\ldots,v^5,\quad y,w,vw,v^2w,v^3w,\quad y^2,wy,w^2 .
$$
This operation is triangular with unit diagonal in the given order. The following subtractions also have determinant one.

* First subtract $7J(0)y$ from $y^2$, then the degree-five Taylor polynomial of $J(v)^2-7J(0)J(v)$. Its coefficient of $v^6$ is zero by the geometric series. Subtract $w$ times the cubic Taylor polynomial of $(2J(v)-7J(0))/(\xi+v)$. The resulting column is bounded by $O(\Lambda^2 X^{-7}+\Lambda\delta X^{-4}+\delta^2)=O(\Lambda^2 X^{-7})$ by (4).
* In $wy$ subtract $w$ times the cubic Taylor polynomial of $J$. This gives $O(Y(\Lambda X^{-4}+\delta))=O(Y\Lambda X^{-4})$.
* In $y$ subtract the degree-five Taylor polynomial of $J$, then $w$ times the cubic Taylor polynomial of $1/(\xi+v)$. This gives $O(\Lambda X^{-6}+\delta X^{-4})=O(\Lambda X^{-6})$.

Use these bounds at the displayed scales, with absolute constant factors independent of $\rho$, and use $O(Y^2)$ for $w^2$. The final three scales are therefore
$$
 b_C=\Lambda^2 X^{-7},\qquad b_K=Y\Lambda X^{-4},\qquad b_M=Y^2 .
$$
For $v^k$ and $v^k w$ keep the sharper bounds $D^k$ and $3Y D^k$ respectively. The product of all fourteen bounds is at most an absolute constant times
$$
 \rho^{21}\mathcal D,\qquad
 \mathcal D=\Lambda X^{-6}Y^4\Gamma^{21} b_C b_K b_M.
$$

We claim $\mathcal D\ll\min(b_C,b_K,b_M)$. In fact
$$
 \frac{\mathcal D}{b_C}=\frac{E^2Y^3}{\Gamma}
 \ll \frac{E^5}{\Gamma^4}\ll Z^{-110}\Gamma^{36}\ll Z^{-2}.
$$
Also $X^2=T_*Y\ll Z^{17}\Gamma^4 E^{1/2}$ by (1),(3), so
$$
 \frac{\mathcal D}{b_K}=\frac{E^3 X^2}{\Gamma^{12}}
 \ll Z^{17}\Gamma^{-8}E^{7/2}\ll Z^{-60}\Gamma^{20}\ll1 .
$$
Finally $X^3/Y^3=(T_*/Y)^{3/2}\ll Z^{51/2}\Gamma^{21/2}E^{3/4}$, and
$$
 \frac{\mathcal D}{b_M}=\frac{E^4 X^3}{Y^3\Gamma^{23}}
 \ll Z^{51/2}\Gamma^{-25/2}E^{19/4}
 \ll Z^{-79}\Gamma^{51/2}\ll Z^{-5/2}.
$$

Every lattice vector whose polynomial has a nonzero $j^2$ part has norm at least a constant times $\min(b_C,b_K,b_M)$. Indeed the transformed last three columns have $j^2$ coefficients $1,\xi+v,(\xi+v)^2$ respectively, with no $j^2$ contribution from any earlier column. The highest nonzero coefficient in the integral polynomial multiplying $j^2$ therefore equals the corresponding transformed coefficient before diagonal scaling, and its magnitude is at least one.

The product-of-lengths bound now supplies a short linear relation or two independent short quadratic relations. Otherwise at most one reduced vector would be shorter than $1/\sqrt{14}$ and it would have to be quadratic. To include also the possibility of no such vector, observe that $b_M=Y^2\ll E^2/\Gamma^2\ll Z^{-44}\Gamma^{14}\ll Z^{-2}$. The product would thus be bounded below by a positive constant times $\min(b_C,b_K,b_M)$, contradicting the preceding upper bound for sufficiently small absolute $\rho$.

## 4. Excluding a common quadratic factor

Let $Q_1,Q_2$ be two independent short quadratic relations. Subtract their cross-products with their respective $j^2$ coefficients to get a linear relation. It remains to show that this polynomial cannot vanish identically.

If it did, Gauss's lemma gives $Q_\ell=K_\ell(i)Q(i,j)$ with $Q$ integral, quadratic in $j$, primitive over $\mathbb Z[i]$, and $K_\ell\in\mathbb Z[i]$. At least one multiplier is nonconstant by independence. Therefore in $v,y$ coordinates
$$
 Q=A_0(v)+B_0(v)y+C_0(v)y^2,\qquad
 \deg A_0\le4,\quad\deg B_0\le3,\quad\deg C_0\le1.
$$
Here $C_0$ is a nonzero polynomial with integer coefficients since $i_0$ is integral.

On all of (2) we have $|Q|\ll_\rho 1/\Gamma$. Indeed take the nonconstant $K_\ell$. Its supremum on $0\le v\le D$ is at least a fixed multiple of $D$ by integrality of its leading coefficient and bounded degree. For each fixed $e$, multiply $Q(v,J(v)+e)$ by $(\xi+v)^2$ to obtain a polynomial of bounded degree. On a real interval the supremum norm of the product of two bounded-degree polynomials dominates a fixed positive multiple of the product of the norms. This follows by rescaling to $[0,1]$ and compactness of the two unit spheres, since nonzero polynomials have nonzero product. Apply this to $K_\ell$ and the cleared polynomial, and use $\xi+v\asymp L$ and $|Q_\ell|<1$.

Write $M_0=1/\Gamma$, absorbing dependence on $\rho$ in constants in this section. Put $c=C_0(-\xi)$, $k=C_0'$, and $b=B_0(-\xi)+k\Lambda L$. At $e=0$ we have
$$
 Q(v,J(v))=A_*(v)+bJ(v)+cJ(v)^2
$$
for a polynomial $A_*$ of degree at most four. Multiplication by $(\xi+v)^2$ gives a polynomial of degree at most six and norm $O(M_0 L^2)$ on $[0,D]$. Evaluating it and its derivative at $-\xi$ yields
$$
 |c|\ll M_0 X^6/\Lambda^2,\qquad |b|\ll M_0 X^6/\Lambda .
 \tag{5}
$$
Indeed on rescaling to $[0,1]$ every coefficient is bounded by a constant times the interval norm. Evaluation at $-\xi/D=O_\rho(X)$ costs $O_\rho(X^6)$, and for the derivative $O_\rho(X^6/L)$.

Subtract the evaluations at $e=\delta$ and $e=-\delta$ and divide by $2\delta(\xi+v)$. We obtain
$$
 P_2(v)+\left(k+\frac b{\Lambda L}\right)J(v)
       +\frac{2cJ(v)}{\xi+v}\ll M_0/Y
$$
in absolute value, with $\deg P_2\le2$. The cubic finite difference at $0,D/3,2D/3,D$ kills $P_2$. On $J$ its absolute value is $\asymp_\rho\Lambda X^{-3}$, by the third derivative of the reciprocal. On $J/(\xi+v)$ it is $O_\rho(\Lambda X^{-3}/L)$. Thus
$$
 |k|\ll \frac{M_0 X^3}{Y\Lambda}+\frac{M_0 X^6}{L\Lambda^2}.
$$
But (1),(3) imply
$$
 \Lambda^2 X^{-6}=\frac{E^2 T_*^2}{Y^2\Gamma^{22}}
 \gg Z^{56}/\Gamma^{18}\gg Z^2,\qquad
 \Gamma Y\Lambda X^{-3}=\frac{E T_*}{\Gamma^{10}}
 \gg Z^{28}/\Gamma^9\gg Z .
$$
Consequently $k=o(1)$ and $c=o(1)$. Integrality first gives $k=0$, then $c=0$ since $C_0$ is now constant. This contradicts $C_0\ne0$, proving the cross-elimination valid.

## 5. Recovering a divisor with $a$ still variable

We have obtained a nonzero integral linear relation in $j$ of polynomial height, allowing also degree zero. Change variables to $s,t$ and clear denominators. Divide out their relation's largest common power of $s$ to get
$$
 P_0(s)+tQ_0(s)=0
$$
with at least one of $P_0(0),Q_0(0)$ nonzero. If $P_0(0)\ne0$, then $ad\mid P_0(0)$ since $s=acd$ and $t=abd$. For each of the $\ll_*1$ choices of $a,d$, factor $fg$ as above.

Otherwise $P_0=sP_1$ and $Q_0(0)\ne0$. Thus $cP_1(s)+bQ_0(s)=0$. Since $(b,c)=1$ we have $c\mid Q_0(s)$ and therefore $c\mid Q_0(0)$. There are $\ll_*1$ choices of $c$. For each such choice there are only boundedly many $s$ with $Q_0(s)=0$, and each $s$ fixes $f$. Elsewhere the equations force $b,d$ to be the values of two rational functions
$$
 b(s)=-cP_1(s)/Q_0(s),\qquad
 d(s)=\frac{Cs}{c((ms-A)b(s)-Bc)}.
$$
If the last denominator is identically zero there is no solution in this case, since $(ms-A)b-Bc=Ca>0$. At least one of these rational functions is nonpolynomial whenever a solution exists. In fact if both were polynomials, the identity
$$
 c\,d(s)((ms-A)b(s)-Bc)=Cs
$$
would force both to be constants by degree, since $b$ and $d$ take positive values. Then their positivity contradicts the zero constant term on the right.

A nonpolynomial rational function of bounded degree and polynomial height takes integral values at only $\ll_*1$ integers. Indeed, after cancellation write it as $U_1(s)/U_2(s)$ with coprime polynomials over $\mathbb Q$ cleared to integral coefficients. Then $U_2(s)$ divides the nonzero resultant of $U_1,U_2$. Each signed divisor fixes $s$ up to the bounded number of roots of a nonconstant polynomial. All coefficients and resultants are polynomially bounded in $2n$ since these operations have bounded degree. To find the integer roots of any of these polynomials, first remove powers of $s$, then test signed divisors of the nonzero constant term. Thus each interval yields $\ll_*1$ possibilities in expected time $\ll_*1$.

There are $O(1+L/\Gamma)=O(X)$ intervals in the box. All candidate triples are checked against the original equation and restrictions. As in §4 of the square-root algorithm, the coefficient divisors, dyadic scales and output sorting are absorbed by the factor $n^\varepsilon$. This proves the claimed three-term bound and expected listing cost.

## 6. Lifting

The four- and five-term lifts of §4 of the eight-column argument use the same summations. In a four-term representation with smallest denominator $N<x\le4N$, put $u=mx-n$, $h=(n,x)$ and $g=(u,nx)$. As in §5 of the square-root note $g\mid h^2$. For the at most one $x$ with $u<mh$ in each group $h$, apply the square-root estimate to the remainder $u/(nx)$, giving $\ll_* \sqrt{nN/u_*}$ per group. Otherwise the reduced remainder contributes
$$
 \ll_* 1+(nN)^{31/48} h^{17/24}/u.
$$
At fixed $h$ the values $u\ge mh$ have spacing at least $mh$ and are at most $3n$, so the sum of $h^{17/24}/u$ is $O(\log(2n)/(mh^{7/24}))$. There are at most $\tau(n)$ groups and $O(N)$ possible $x$.

For five terms first reduce the target, preserving $N$ and decreasing $n$ if necessary. With $N<x\le5N$, $j=mx-n$, $g=(j,nx)$ and $T_0=nN$, apply the four-term estimate to the reduced target $(j/g)/(nx/g)$. The three contributions are
$$
 \ll_* T_0/j,
 \qquad \ll_* T_0 j^{-1/2},
 \qquad \ll_* T_0^{31/24}g^{17/48} j^{-79/48},
$$
respectively. The first is dominated by the second and the third sums to $\ll_* T_0^{31/24}$ since $g\le j$. The second sums to $\ll_*T_0(1+\sqrt n/m)\ll_*T_0^{5/4}$, using the spacing $m$, $N\ge1/5$ whenever a solution exists and $\sqrt n/m\le T_0^{1/4}$. At both steps the listing algorithm discards any unordered result and skips impossible remainders. This completes the proof. $\square$
