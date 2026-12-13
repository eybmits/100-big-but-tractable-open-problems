[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# An elementary bound for five unit fractions

Let $f_k(m,n)$ count the representations of $m/n$ by $k$ positive unit fractions with denominators in nondecreasing order. Equal denominators are allowed. Write $N=n/m$ and $u_*=m-(n\bmod m)$.

**Theorem.** For coprime positive integers $m,n$ and each $\varepsilon>0$,
$$
 f_3(m,n)\ll_\varepsilon n^\varepsilon
 \left(n^{5/34}+\frac{n^{11/17}}m\right),
 \tag{1}
$$
$$
 f_4(m,n)\ll_\varepsilon n^\varepsilon
 \left(N(nN)^{5/34}+\sqrt{nN/u_*}+
                  \frac{(nN)^{11/17}}m\right).
 \tag{2}
$$
For all positive integers $m,n$,
$$
 f_5(m,n)\ll_\varepsilon n^\varepsilon(n^2/m)^{22/17}.
 \tag{3}
$$

The square-root bound of the companion note is used below. The earlier baseline $n^{2/3}/m$ and the lift are related to [abc1203, §§2–3](https://github.com/abc1203/lean-math-results/blob/main/erdos-148/below-3-16/WRITEUP.md). The argument here uses small integer determinants to find a polynomial relation in each short interval. The relation is linear in one variable, which allows the two gcd arguments in §3.

## 1. Localization

As in the pointwise note write $\ll_*$ for an allowed factor $O_\eta(n^\eta)$ for every $\eta>0$. Put
$$
 Z=n^{1/51},\qquad P=n^{2/3}/m=Z^{34}/m.
$$
The desired terms in (1) are $Z^{15/2}$ and $P/Z$. If $m\le Z^{15}$, the square-root bound suffices since $\sqrt{n/m}\le P/Z$. We take $m\ge Z^{15}$.

Use the parametrization of §1 of the pointwise note in the order $x\le y\le z$. Thus
$$
 mabcd=Ab+Bc+Ca,\qquad Ab\ge Bc\ge Ca,
 \qquad f=macd-A,\qquad g=mabd-B,
$$
$$
 bf=Bc+Ca,\qquad cg=Ab+Ca,\qquad fg=AB+Cma^2d.
 \tag{4}
$$
Recall that $a,b,c$ are pairwise coprime. Put $R=(B,C)$, $S=(A,C)$, $T=(A,B)$. These are pairwise coprime since $(A,B,C)=1$, so we may write
$$
 B=RTb_0,\qquad C=RSc_0,\qquad n=AR b_0 c_0 d_0
$$
with $d_0$ integral since $ABC/(RST)=\operatorname{lcm}(A,B,C)\mid n$.

Restrict $a,b,c,d,f,g$ to dyadic ranges $[U,2U),[V,2V),[W,2W),[H,2H),[F,2F),[G,2G)$ respectively. For the count $M$ in this box,
$$
 M\ll_*1+\min\{I,UH,K\},\qquad
 I=\frac F{mR},\qquad K=\frac{VWH}T.
 \tag{5}
$$
Indeed $R\mid f$ and $f\equiv-A\bmod m$ specify one class modulo $mR$. A fixed $f$ fixes $acd$ and then, for each factorization, $b$. For fixed $a,d$, factor the product (4) to recover $b,c$. Finally $\ell=mbcd-C$ has $a\ell=Ab+Bc$, so $T\mid\ell$ since $(a,T)=1$. Also $\ell\equiv-C\bmod m$ and $0<\ell\le8mVWH$. Each value fixes $bcd$ and hence leaves $\ll_*1$ possibilities.

In a nonempty box, $UWH\asymp A/m$ and $F\asymp BW/V$ by the ordering. Consequently
$$
 I\cdot UH\cdot K
 \asymp\frac{b_0 U W^2H^2}{m}
 \asymp\frac{P^3}{U R^2b_0c_0^2d_0^2}.
 \tag{6}
$$
This gives $M\ll_*1+P$, so suppose $P\ge Z^{15/2}$ and all three entries of (5) are at least $P/Z$. Set
$$
 \Gamma=IZ/P\ge1 .
$$
Substituting $I=P\Gamma/Z$ and $K\ge P/Z$ in (6) gives
$$
 U^2 R^2 b_0c_0^2d_0^2 H \ll P Z^2/\Gamma .
$$
Thus $UH\ge P/Z$ gives, uniformly for represented $a$,
$$
 a\Gamma\ll Z^3,\qquad
 c_0 H\ll\frac{P Z^2}{a^2\Gamma}.
 \tag{7}
$$

## 2. Small integer determinants

Fix such an $a$. Set $s=cd$, $t=bd$. The conditions $R\mid f$, $S\mid g$ and $(ma,RS)=1$ give fixed residues $s_0,t_0$ modulo $R,S$ respectively. Write
$$
 s=s_0+Ri,\qquad t=t_0+Sj,\qquad
 f=maR(i+\alpha),\qquad g=maS(j+\beta)
$$
with fixed real offsets. Define
$$
 L=\frac F{maR}=\frac{P\Gamma}{Za},\qquad
 \Lambda=\frac{AB}{maS F},\qquad
 \delta=\frac{2c_0 a H}{m I}.
$$
By (4),
$$
 L\le i+\alpha<2L,\qquad
 j+\beta=\frac{\Lambda L}{i+\alpha}+e,\qquad
 0<e=\frac{Ca d}{Sf}\le\delta .
 \tag{8}
$$
Using (7), $AB\le n^2$, and $I=P\Gamma/Z$ we obtain
$$
 L\gg Z^{7/2}\Gamma^2,\quad
 \delta\ll\frac{Z^3}{ma\Gamma^2},\quad
 \delta L\ll\frac{P Z^2}{ma^2\Gamma},\quad
 \lambda:=\frac{\Lambda}{L^5}
 \le\frac{n^2a^4}{m^2I^6}
 =\frac{Z^{40}a^4}{P^4\Gamma^6}.
 \tag{9}
$$

Take an interval of length $D=\rho\Gamma$, where $\rho\in(0,1)$ is a sufficiently small absolute constant. Form the rows
$$
 (1,i,i^2,i^3,i^4,j,ij,i^2j)
$$
of the solutions with $i$ in the interval. Any eight rows give an integer determinant $\Delta$. We claim
$$
 |\Delta|\ll \lambda(\delta L)^2 D^{16}+\delta^3D^{13}.
 \tag{10}
$$

To see this, translate $i$ to $v=i-i_0$ where $i_0$ is any fixed point of the interval with $L\le i_0+\alpha<2L$ and replace $j$ by $y=j+\beta$. These are triangular column operations with diagonal one. Put $X=i_0+\alpha$. Before changing the $y$ column, replace $v^2y$ by $v(v+X)y-\Lambda L v$ and then replace $vy$ by $(v+X)y-\Lambda L$. By (8) the new columns are $(v+X)e$ and $v(v+X)e$ respectively in the order of the columns. Subtract from the $y$ column the quartic Taylor polynomial at zero of $\Lambda L/(v+X)$. Since $v+X$ and $X$ belong to $[L,2L)$, the remaining entries are $r(v)+e$ with $|r(v)|\ll\lambda D^5$.

Finally subtract $1/X$ times the seventh column from the sixth and add $1/X^2$ times the eighth column to it. Its entries are now
$$
 r(v)+e-\frac{(v+X)e}{X}+\frac{v(v+X)e}{X^2}
 =r(v)+\frac{v^2e}{X^2}.
$$
The first five columns have a product of bounds $D^{10}$, and the final three have respective bounds $O(\lambda D^5+\delta D^2/L^2)$, $2\delta L$ and $2D\delta L$. This proves (10).

At $D=\Gamma$ the two terms in (10) satisfy
$$
 \lambda(\delta L)^2\Gamma^{16}
 \ll \frac{Z^{44}\Gamma^8}{m^2P^2}
 = Z^{-24}\Gamma^8\ll1,\qquad
 \delta^3\Gamma^{13}
 \ll\frac{Z^9\Gamma^7}{m^3a^3}\ll\frac{Z^{30}}{m^3}\le1,
$$
where $\Gamma\ll Z^3$ by (7) and $m\ge Z^{15}$. Thus a sufficiently small fixed $\rho$ makes all these integer determinants vanish. The estimates use absolute constants only.

## 3. Recovering a divisor

The rows in the interval have rank strictly smaller than their number of columns. A nonzero integer vector orthogonal to all rows can be chosen with entries polynomially bounded in $2n$, by taking minors of any maximal independent set of rows. There are only eight columns and all entries are polynomially bounded. Using $i=(s-s_0)/R$, $j=(t-t_0)/S$ and clearing denominators gives
$$
 \mathcal A(s)+t\mathcal B(s)=0
$$
with integer polynomials of bounded degree and polynomially bounded coefficients, not both identically zero. This change of coordinates is invertible. Divide out the largest common power of $s$ because $s>0$.

If $\mathcal A(0)\ne0$, then $d\mid\mathcal A(0)$ since $s=cd$ and $t=bd$. For each of the $\ll_*1$ choices of $d$, factor (4). Otherwise $\mathcal B(0)\ne0$. Now $s\mid t\mathcal B(s)$, so $c\mid b\mathcal B(s)$ and hence $c\mid\mathcal B(0)$ since $(b,c)=1$. For each of the $\ll_*1$ choices of $c$, the identity $bf=Bc+Ca$ fixes $b$ up to a divisor choice, then $d$ follows. This proves the claimed $\ll_*1$ bound in each interval.

By (9) the number of intervals at fixed $a$ is $O(L/\Gamma)$. Summing over the represented $a$ gives
$$
 M\ll_*\sum_{a\sim U}\frac{I}{a\Gamma}\ll I/\Gamma=P/Z.
$$
This proves (1), including the dyadic and coefficient choices. The determinant proof establishes a counting bound. A constructive version can use lattice reduction.

## 4. Lifting

In a four-term representation with smallest denominator $N<x\le4N$, put $u=mx-n$, $h=(n,x)$ and $g=(u,nx)$. As in the companion note, $g\mid h^2$. For the at most one $x$ with $u<mh$ in each group $h$, apply the square-root bound to the remainder $u/(nx)$. Its contribution is $\ll_* \sqrt{nN/u_*}$ per group. Otherwise use (1) on the reduced remainder, giving at most
$$
 \ll_* (nN)^{5/34}+\frac{(nN)^{11/17}h^{12/17}}u .
$$
At fixed $h$ the values $u$ are separated by at least $mh$ and bounded by $3n$, so the sum of $h^{12/17}/u$ over $u\ge mh$ in that group is $O(\log(2n)/(mh^{5/17}))$. There are at most $\tau(n)$ groups and $O(N)$ possible $x$. This gives (2).

For five terms first reduce the target, since reducing it leaves $N$ unchanged and decreases $n$. With $N<x\le5N$, $j=mx-n$, $g=(j,nx)$ and $T_0=nN$, apply (2) to $j/g$ over $nx/g$. The three terms, up to $\ll_*$, are at most
$$
 \frac{T_0^{22/17}}{j^{39/34}},\qquad
 \frac{T_0}{\sqrt j},\qquad
 \frac{T_0^{22/17}g^{6/17}}{j^{28/17}} .
$$
Since $g\le j$, the last summand is at most $T_0^{22/17}/j^{22/17}$. The first and last sums converge upon extending $j$ to all positive integers. The middle term costs $O(T_0(1+\sqrt n/m))=O(T_0^{5/4})$ because the $j$ are spaced by $m$, $N\ge1/5$ whenever there is a solution, and $\sqrt n/m\le T_0^{1/4}$. This proves (3). The uniform lift can use $22/17$ in place of $133/100$ and gives $11/68$ in the asymptotic estimate relative to Vardi's constant.

## Corollary for large numerators

For reduced inputs, the bounds (1) and (2) admit the refinements
$$
 f_3(m,n)\ll_\varepsilon n^\varepsilon
 \left(1+P^{3/4}+\frac{n^{11/17}}m\right),\qquad P=n^{2/3}/m,
$$
$$
 f_4(m,n)\ll_\varepsilon n^\varepsilon
 \left(N+\sqrt{nN/u_*}+\frac{n^{1/4}\sqrt{nN}}m
             +\frac{(nN)^{11/17}}m\right).
$$

**Proof.** The bound $M\ll_*1+P$ from (5)–(6) suffices for $P\le1$, and the square-root bound suffices for $m\le Z^{15}$ as before. In the remaining range replace $Z$ in the localization by
$$
 Y=\min(Z,P^{1/4}),\qquad Z=n^{1/51}.
$$
If any entry of (5) is less than $P/Y$, the desired estimate follows. Otherwise put $\Gamma=IY/P$. The calculation of (7) gives $a\Gamma\ll Y^3$ and $c_0H\ll P Y^2/(a^2\Gamma)$. In particular
$$
 L\gg P\Gamma^2/Y^4\ge\Gamma^2,\qquad
 \delta\ll\frac{Y^3}{ma\Gamma^2},\qquad
 \delta L\ll\frac{P Y^2}{ma^2\Gamma},\qquad
 \lambda\le\frac{n^{2/3}Y^6 a^4}{P^4\Gamma^6}.
$$
The two quantities controlling (10) at $D=\Gamma$ satisfy
$$
 \lambda(\delta L)^2\Gamma^{16}
 \ll \frac{Y^{10}\Gamma^8}{n^{2/3}}\ll\frac{Y^{34}}{n^{2/3}}\le1,
 \qquad
 \delta^3\Gamma^{13}\ll\frac{Y^{30}}{m^3}\le1 .
$$
Thus the same determinant and divisor arguments give $M\ll_*I/\Gamma=P/Y=\max(P/Z,P^{3/4})$, proving the first bound.

For four terms keep the exceptional groups of §4 unchanged. For $u\ge mh$, the new contribution from $P^{3/4}$ on reducing $u/(nx)$ is at most a constant times $\sqrt{nN}\,h^{1/2}/u^{3/4}$ since $g\mid h^2$. In each group $h$ the values $u$ have spacing at least $mh$ and are at most $3n$. Summing gives
$$
 \sum_{\substack{N<x\le4N,\ (n,x)=h\\u=mx-n\ge mh}}
 \frac{h^{1/2}}{u^{3/4}}
 \ll \frac{h^{1/2}}{(mh)^{3/4}}
 \left(\frac{3n}{mh}\right)^{1/4}
 \ll\frac{n^{1/4}}{mh^{1/2}} .
$$
The constant term contributes $O(N)$ in total, and the remaining term was already estimated in §4. This proves the second bound. $\square$
