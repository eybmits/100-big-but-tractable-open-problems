[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Tangent lines for a Type I count

This local estimate concerns the count $C(N)$ in [the congruence obstruction](polynomial-obstruction.md). It restricts the parameter ranges that could make the square-root bound tight. It does not show that $C(N)$ is positive.

Take $N\ge2$ and count positive integer solutions of

$$
 Nt=4cdh-1,\qquad c+h=bt,\qquad c\le h .
$$

Write

$$
 R=4cdb-N=\frac{4c^2d+1}{t}.
$$

In dyadic ranges $c\asymp U$, $d\asymp H$, $b\asymp B$ and $R\asymp F$ let $L=\min(B,H)$. Then for every $\varepsilon>0$ the count is

$$
 \ll_\varepsilon N^\varepsilon
 \left(L\sqrt{\frac{N}{F}}+\sqrt{L}(NF)^{1/4}\right).
 \tag{1}
$$

The same bound holds with unrestricted common divisors. We have $R\le N+2$ since $c\le h$, so $U B H\asymp N$. A simple illustration is $U,BH,F\asymp\sqrt N$ and $L\asymp1$, where (1) costs $O_\varepsilon(N^{3/8+\varepsilon})$.

## Proof

Fix the variable $\ell$ on the shorter of the $b,d$ ranges and write $v$ for the other. We have

$$
 v=\frac{N}{4\ell c}+O(W),\qquad W=\frac{F}{UL}.
$$

Put $M=U\sqrt{F/N}$. We claim that all possible integer pairs $(c,v)$ can be covered by

$$
 O\left(\frac{U}{M}(1+\sqrt{MW})\right)
 \tag{2}
$$

lines of the form $s v=r c+j$ with integer coefficients, $s>0$ and $r\le0$, or by that many vertical lines. Every coefficient may be taken polynomially bounded in $N$.

If $M<1$ or $W\ge M$, use one vertical line for each $c$, since $1+\sqrt{MW}\ge M$. Otherwise split the $c$ interval into $O(U/M)$ intervals of length at most $M$. The second derivative of $N/(4\ell c)$ is $O(N/(L U^3))$, so on each interval the graph lies within vertical distance $O(W)$ of its tangent at the left endpoint. If the slope there is $\theta<0$, Dirichlet approximation with $Q=\lfloor\sqrt{M/W}\rfloor$ gives integers $1\le s\le Q$ and $r\le0$ with $|s\theta-r|\le1/Q$. Thus the integer $s v-r c$ occupies an interval of length $O(M/Q+sW)=O(\sqrt{MW})$. This proves (2).

Each vertical line costs $O_\varepsilon(N^\varepsilon)$. Indeed $R$ divides $4c^2d+1$ when $d$ is fixed, and it divides $Nc+b$ when $b$ is fixed by the identity $Rh=Nc+b$. Either factorization determines $v$ once $R$ is given.

On a nonvertical line supporting any positive pair we have $j>0$. With $X$ an indeterminate put

$$
 P(X)=4\ell r X^2+4\ell j X-sN,\qquad
 Q_0(X)=\begin{cases}
 4d X^2+1 &\text{if }d\text{ is fixed},\\
 NX+b &\text{if }b\text{ is fixed}.
 \end{cases}
$$

Here $P(c)=sR$ and $R\mid Q_0(c)$. The polynomials have no common root. In the first case $Q_0$ is irreducible over $\mathbb Q$ and $P$ has nonzero linear coefficient. In the second $P$ is negative at every negative argument. Consequently $R$ divides the nonzero integer $\operatorname{Res}(P,Q_0)$, polynomially bounded in $N$. The divisor bound gives $O_\varepsilon(N^\varepsilon)$ choices for $R$, and then $P(c)=sR$ has at most two solutions. They recover $v$, and the displayed equations recover $t,h$. Multiplying (2) by $O(L N^\varepsilon)$ proves (1).

## Scope of the saving

The factorization bounds for fixed $R,t,bd$, respectively, are $O_\varepsilon(N^\varepsilon)$ each. In the first two cases factor $N+R$ and $Nt+1$, respectively, and for fixed $bd$ note that $R\mid N^2+4b^2d$. Thus if $U$ is of size $N^{1/2+o(1)}$, the only possible ranges for a count $N^{1/2+o(1)}$ also have

$$
 F\ge N^{1/2-o(1)},\qquad
 F\le N^{1/2+o(1)} H,\qquad
 L^2 F\ge N^{1-o(1)} .
$$

For the last condition, (1) implies it directly if the second term is at least $N^{1/2-o(1)}$, and otherwise the first term forces $L^2\ge N^{-o(1)} F$, which suffices by the first condition. In particular $H\ge N^{1/6-o(1)}$. A balanced range with $B,H\asymp N^{1/4}$, $U\asymp N^{1/2}$ and $F\asymp N^{3/4}$ survives these estimates.
