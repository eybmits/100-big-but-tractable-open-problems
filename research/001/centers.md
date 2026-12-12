# Additive triples and arbitrary central coefficients

[Technical notebook](notes.md)

Let $m=a+b$ for $1\le a\le b$, $s,t=\pm1$ and $C\in\mathbb Z$. Set $X=s z^a$ and $Y=t z^b$. Consider the Laurent polynomial
$$
P_C=C+X+X^{-1}+Y+Y^{-1}+XY+(XY)^{-1}.
$$
Multiplying by a monomial preserves the measure. We can assume $\gcd(a,b)=1$ by Haar invariance. Allowing a global sign gives all independent signs on the three pairs, with $C$ adjusted accordingly.

**Claim.** For $C\ne1$, the measure is one or strictly greater than $119/100$. For $C=1$, the [signed Boyd theorem](boyd.md) gives the two additional possibilities $M(L)$ and $M(H)$.

In particular, the six-term symmetric signed polynomials with $m=a+b$ have no measure strictly between $1$ and $119/100$ or equal to $119/100$. Their antisymmetric counterparts all have measure one. Indeed,
$$
(X-X^{-1})+(Y-Y^{-1})-(XY-(XY)^{-1})
=-(1-X)(1-Y)(1-(XY)^{-1})
$$
up to a global sign that does not affect the measure. The choices of $s,t$ and the global sign give all three signs.

## Elementary centers

On the circle $P_C=C-3+|1+X+XY|^2$. If $C\ge4$, use $P_C\ge P_4$ and the chord bound $\log u\ge(u-1)\log(10)/9$ on $1\le u\le10$. The mean of $P_4$ is $4$, so $\log M(P_C)\ge(\log 10)/3$. If $C=3$ then $M(P_C)=M(1+X+XY)^2$, covered by the [trinomial argument](five.md). For $C=2$, $P_2=(1+X)(1+Y)(1+(XY)^{-1})$ has measure one. If $C\le-6$, then $-P_C$ is at least the sum of $|1-X|^2, |1-Y|^2, |1-XY|^2$. Each has mean logarithm zero, so the arithmetic-geometric mean inequality gives $M(P_C)\ge3$.

## Centers from −5 to 0

Use the notation and conditioning of [Sections 2–4 of the signed Boyd argument](boyd.md), now with
$$
k=(2-C)/4\in[1/2,7/4],\quad c=\cos v,\quad
q=k/c-c,\quad \rho=(\sqrt{3-C}-1)/2.
$$
Then $P_C=4c(\cos u-q)$ and $k=\rho+\rho^2$. The main contribution is at least $\rho>0.366$ by the same integral calculation, since $q\ge\rho/c$ on $0<c\le\rho$.

On $\rho<c\le1$ we have $-1/2\le q<1$ and
$$
q'=\sin v(1+k/c^2),\qquad q''=c-k/c+2k/c^3\ge 1+k.
$$
Indeed, the latter expression is decreasing as a function of $c$ since its derivative is $1+k/c^2-6k/c^4<0$. For $q\ge0$ this gives $-(\arccos q)''\ge1+k$. For $q<0$ we have $c^2>k$, so $(q')^2\le4(1-k)\le2$. Thus
$$
q''(1-q^2)+q(q')^2\ge(3/2)(3/4)-1=1/8.
$$
It follows that $-(\arccos q)''\ge1/8$ throughout the open interval. The oscillatory integral bound is now $16/\sqrt{jm}$ for frequency $j$ in the logarithm series, giving total error at most $32/m^{3/2}$ in the lower bound.

For $0<c<\rho$, $|q'|\ge2\sqrt{1-\rho^2}>3/4$ since $\rho<0.915$. As in [Section 3 of the five-term proof](five.md), the hyperbolic error costs at most $4/m^3$ for $m\ge2$. Consequently for $m\ge32$,
$$
\log M(P_C)\ge0.366-32/m^{3/2}-4/m^3>0.175>\log(119/100).
$$

For $m<32$, [the integer certificate](centers.py) checks all 3,696 tuples by the same root-squaring test as in the Boyd argument. Of these, 3,688 exceed $119/100$, and the other eight reduce up to a monomial and sign to one of $\Phi_4^2,\Phi_3\Phi_6,\Phi_8,\Phi_3\Phi_8,\Phi_6\Phi_8$. Run `python3 centers.py` with the standard library.
