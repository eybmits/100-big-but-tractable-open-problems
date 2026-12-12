# A smoothed angular-energy obstruction

[Technical notebook](../notes.md)

Let $P$ be monic, irreducible in $\mathbb Z[X]$, of degree $d$, with $m=\log M(P)>0$. Assume that for every prime $p$, the numbers $\alpha_i^p$ are pairwise distinct as $\alpha_i$ ranges over the conjugates of a root $\alpha$ of $P$. This is a legitimate reduction for pursuing a gap. Whenever $\alpha$ loses degree on passing to $\alpha^p$, write $r=[\mathbb Q(\alpha):\mathbb Q(\alpha^p)]>1$. If $r=p$, pass to $\alpha^p$ with unchanged logarithmic measure. If $r<p$, the norm of $\alpha$ down to $\mathbb Q(\alpha^p)$ equals $\zeta\alpha^r$ for a root of unity $\zeta$. Bézout's identity gives a root-of-unity multiple of $\alpha$ in the smaller field. This is an algebraic integer and has strictly smaller logarithmic measure by invariance of absolute height under multiplication by roots of unity. Repeating this step terminates by strict degree descent.

For the conjugates $\alpha_i$ put
$$
z_i=\alpha_i/\max(1,|\alpha_i|)^2,\qquad
S_n=\sum_i z_i^n,\qquad
x=\frac1d\sum_{n\ge1}e^{-n/d}\frac{|S_n|^2}{n}.
$$
This energy stays finite even under collisions of the projected points.

**Estimate.** Along any such sequence with $m\to0$, writing $Y=m^{-1/3}$, one has
$$
\liminf\frac{x}{Y\log Y}\ge(3/4)^{2/3}.
$$
In particular this proves a gap for bounded $x$. Equivalently, as $m\to0$, $m\ge(9/16-o(1))(\log x/x)^3$. We make no priority claim. Compare Matveev's discriminant variant of Dobrowolski's bound, summarized in [Smyth, §9.1, equation (34)](https://arxiv.org/pdf/math/0701397). This is no improvement of the best general degree bound.

## 1. Inner products and arithmetic

Define the vectors $V_a(s)=(e^{-sn/(2d)}S_{an}/\sqrt{dn})_{n\ge1}$, their squared norms $E_a(s)$, and the real Hilbert inner product. Thus $E_1(1)=x$. For positive distinct integers $a,b$, the integer
$$
R_{ab}=\prod_{i,j}(\alpha_i^a-\alpha_j^b)
$$
does not vanish. Equality of a pair of conjugate powers would give $a h(\alpha)=b h(\alpha)$ at positive absolute height. For $a=1,b=p$ prime its absolute value is at least $p^d$ because $P(\alpha^p)\equiv P(\alpha)^p\equiv0\pmod{p\mathbb Z[\alpha]}$ and one can take norms.

For $F(u)=u/\max(1,|u|)^2$, direct expansion gives
$$
|1-F(u)\overline{F(v)}|\ge\frac{|u-v|}{\max(1,|u|)\max(1,|v|)}.
$$
There is equality for opposite sides of the unit circle. Also $|1-\rho w|\ge\sqrt\rho |1-w|$ for $|w|\le1,\ 0<\rho<1$ by squaring. Expanding the logarithm and applying these inequalities to the pairs yields
$$
\langle V_a(s),V_b(t)\rangle\le (a+b)m+(s+t)/4-\frac1d\log|R_{ab}|.
\tag{1}
$$
For a prime $p$ such that $\alpha_i^p$ are distinct, use $1-w^p=\prod_{\zeta^p=1}(1-\zeta w)$ with $w=e^{-s/(pd)}z_i\bar z_j$. The term $\zeta=1$ gives $E_1(s/p)$. For the other terms the previous bounds and
$$
\left|\prod_{i,j}\prod_{\substack{\zeta^p=1\\\zeta\ne1}}(\alpha_i-\zeta\alpha_j)\right|
=p^d\left|\prod_i\alpha_i\right|^{p-1}
\left|\frac{\Delta(P_p)}{\Delta(P)}\right|\ge p^d
$$
give
$$
E_p(s)\le E_1(s/p)-\log p+2(p-1)m+(p-1)s/(2p).
\tag{2}
$$
Here $P_p$ has roots $\alpha_i^p$ and the discriminant quotient is the square of a nonzero integer, as each divided difference is polynomial with integer coefficients and their product over unordered pairs is symmetric.

## 2. Change of smoothing

Let
$$
D(u)=1+\frac{2}{d^2}\sum_{n\ge1}e^{-un/d}|S_n|^2,
\qquad H=D(1).
$$
Then $-2E_1'(u)=D(u)-1$, and $uD(u)$ is nondecreasing. To see the latter, write $D(u)$ as the average over $i,j$ of $\operatorname{Re}((1+w)/(1-w))$, $w=e^{-u/d}z_i\bar z_j$. For $0<u\le v$ the ratio of each such kernel at $u$ to that at $v$ is largest at angle zero. There it is
$\coth((r+u/d)/2)/\coth((r+v/d)/2)\le v/u$
with $r=-\log|z_i\bar z_j|$, since $t\coth t$ increases. Integrate on $[1,H]$ and on $[s,1]$, respectively, obtaining
$$
2x\ge H\log H-H+1,
\qquad E_1(s)\le x+\tfrac12 H\log(1/s)\quad(0<s\le1).
\tag{3}
$$
## 3. Weighted average over primes

Suppose along a subsequence $x\le B Y\log Y$, for a positive constant $B$. Equation (3) implies $H\le(2B+o(1))Y$. Fix $A>0$, set $T=A Y^2\log Y$, $s=1/Y$, and average over primes $p\le T$ with weights $w_p$ proportional to $1-p/T$ normalized to sum to one. The prime number theorem and partial summation give
$$
\sum w_p p\sim T/3,\qquad
\sum w_p^2\sim 8/(3A Y^2),\qquad
\sum w_p\log p\sim2\log Y.
$$
Put $U=\sum w_p V_p(s)$. Uniformly over these primes equations (2) and (3) give $E_p(s)\le(4B+o(1))Y\log Y$. Equation (1) gives
$$
\langle V_1(1),U\rangle\le-(2+o(1))\log Y,\qquad
\|U\|^2\le\left(\frac{2A}3+\frac{32B}{3A}+o(1)\right)\frac{\log Y}{Y}.
$$
Cauchy–Schwarz implies $4\le B(2A/3+32B/(3A))$. Taking $A=4\sqrt B$ gives $B\ge(3/4)^{2/3}$, proving the estimate.

## Remaining obstruction

The method does not bound $x$ absolutely. Taking the off-diagonal product in $E_1(1)$, with diagonal factors at least $1-e^{-1/d}$, only yields
$$
x\le -\log(1-e^{-1/d})-\tfrac1d\log|\Delta(P)|+2(1-1/d)m+\tfrac12.
$$
An upper bound independent of degree in the small-measure regime would be needed for a gap by this route.
