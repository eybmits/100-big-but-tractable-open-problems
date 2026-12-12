# Lehmer's number is sharp for at most five terms

[Technical notebook](notes.md) · [Literature comparison](priority.md)

This is a computer-assisted argument for a restricted class. The degree, exponents and integer coefficients are unrestricted. A term means a nonzero monomial after collecting like powers. We give an analytic reduction and an [exact finite certificate](five.py). The [earlier results](priority.md) include all four equality examples and a classification for Salem polynomials of length five.

**Claim.** If $P\in\mathbb Z[z]$ is nonzero with at most five terms, then
$$
M(P)\in\{1,M(L)\}\quad\text{or}\quad M(P)>119/100,
$$
where $L=z^{10}+z^9-z^7-z^6-z^5-z^4-z^3+z+1$ is Lehmer's polynomial. The example
$$
z^{12}-z^7-z^6-z^5+1=(z^2-z+1)L(z)
$$
shows sharpness. The assertion includes all polynomials that can be turned into such an input by multiplying or dividing by cyclotomic factors. There is no reduction of all integer polynomials to this class here.

## 1. Reduce to two frequencies

The case $M(P)=1$ is immediate. Assume $1<M(P)\le119/100$. Remove powers of $z$ and change the sign to make the leading coefficient positive. The leading and constant coefficients have absolute value at most $M(P)$, so they have absolute value one. Constants are immediate.

Here is a short reciprocal reduction. Normalize $P$ and its reversal separately to have constant term one, calling them $U,V$. They have the same modulus on the circle. Factor them as $U=B O$, $V=C O$, where $B,C$ are products of the interior Blaschke factors normalized to have constant term one, as in [the moment argument](moments.md). The zero-free factors agree since they have the same boundary modulus and constant term one. Explicitly, they are obtained by replacing each inside linear factor $1-z/\beta$ by $1-\bar\beta z$, so their log moduli are Poisson extensions of their boundary log moduli. Both $B,C$ are bounded by $M=M(P)$ on the disk. If $U-V$ first differs from zero at order $j\ge1$ then $|B_j-C_j|\ge1$, since $O(0)=1$ and $U-V=(B-C)O$ has integer coefficients. Only the first nonzero coefficient of $B-C$ needs to be integral. Each of these coefficients has modulus at most $M-1/M$. Indeed, average $B$ over rotations by $j$th roots of unity and regard the average as a bounded analytic function of $z^j$. Its value at zero is one and derivative there is $B_j$. Apply Schwarz–Pick after dividing by $M$, and repeat for $C$. But $2(M-1/M)<1$ here. Hence $P$ is reciprocal or anti-reciprocal.

A binomial is now cyclotomic up to sign. A trinomial is a polynomial in $z^m$ of the form $X^2+B X+1$. If $|B|\le2$ it has measure one, and if $|B|\ge3$ its measure exceeds $119/100$. For four or five terms the exponents pair about the center. Substituting $z^2$ if needed and dividing all frequencies by their gcd gives
$$
P_{m,a,A,B,\sigma}=z^{2m}+A z^{m+a}+Bz^m+\sigma A z^{m-a}+\sigma ,
\tag{1}
$$
where $m>a\ge1$, $\gcd(m,a)=1$, $A\ne0$, $\sigma=\pm1$ and $\sigma=-1$ requires $B=0$. These exponent changes preserve the measure by Haar invariance. [Akhtari and Vaaler, Theorem 1.1](https://arxiv.org/pdf/1810.12413) bound the $j$th coefficient in increasing exponent order, starting at zero, by $\binom{k-1}{j}M$ for $k$ terms. Hence $|A|\le4$, $|B|\le7$.

## 2. Interior pair of modulus at least two

Suppose $|A|\ge2$. On the circle the modulus in (1) is that of $R(m\theta,a\theta)$, where
$$
R(x,y)=
\begin{cases}
2\cos x+2A\cos y+B,&\sigma=1,\\
2\sin x+2A\sin y,&\sigma=-1 .
\end{cases}
$$
The mean of $\log|R(x,y)|$ in $y$ for fixed $x$ is at least $\log|A|$ by Jensen's formula, after multiplication by $e^{iy}$ to obtain a quadratic. Put $D(x,y)=\max(-28,\log|R(x,y)|)$. This lies between $-28$ and $\log17<3$. For fixed $x$ there are at most four intervals of monotonicity on the circle, split at the two extrema of the sine or cosine in $y$ and at most two zeros of $R$. Hence the total variation in $y$ is at most $124$.

Condition on $x=m\theta$ modulo $2\pi$. The $m$ values of $a\theta$ form a uniformly spaced grid. Its average of $D$ differs from the circle mean by at most $62/m$. To verify the factor of two, center an arc of length $2\pi/m$ at each sample. Integrate the difference from the center value separately on the two half arcs, bounding each integral by its half length times the variation on that half arc. Sum and normalize.

For a polynomial with $k$ terms and largest coefficient modulus $H$, [Dobrowolski's version of Lawton's theorem, Theorem 1.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D75136DCD0531A0DFC6CF88FA8DB9A18/S0008439500023067a.pdf/note_on_lawtons_theorem.pdf) bounds the circle probability of $|P|\le e^{-u}$ by $6(k-1)(e^{-u}/H)^{1/(k-1)}$. Here $H\ge1$ and $k\le5$. Integrating from $28$ to infinity bounds the clipping loss on the specialized curve by $96e^{-7}$. We conclude that for $m\ge150$,
$$
\log M(P)\ge\log2-62/m-96e^{-7}>0.18>\log(119/100).
$$
For example $\log2>0.69$, $e^7>1000$ give a strict lower bound above $0.18$.

## 3. Interior pair of modulus one

When $|A|=1$ and $B=0$, (1) is $(z^{m+a}+\sigma A)(z^{m-a}+A)$, of measure one. Otherwise $\sigma=1$. After multiplying the real trigonometric expression by a sign and changing the two phase offsets we have
$$
b+2\cos(m\theta+\eta)+2\cos(a\theta+\xi),\qquad b=|B|\ge1 .
$$
For $b\ge4$, this is at least the sum of the two nonnegative terms $2+2\cos(m\theta+\eta)$ and $2+2\cos(a\theta+\xi)$. Each has mean logarithm zero, so the arithmetic-geometric mean inequality yields $\log M(P)\ge\log2$.

For $1\le b\le3$ put $n=m+a$. Apply the product conditioning of [the Boyd-family proof, Sections 2–4](boyd.md). With $v$ half the sum of the angles modulo $\pi$ in $[-\pi/2,\pi/2)$ and $u$ their half difference with the consistent choice of lifts, the expression is $b+4\cos v\cos u$. At fixed $v$ the $u$ values form an $n$-point grid because $\gcd(m,n)=1$, with $nu$ affine in $v$ modulo $2\pi$. Translating $u$ by $\pi$ if necessary and taking absolute values gives the same quadratic calculation with
$$
c=\cos v,\qquad q=\frac b{4c},\qquad \rho=b/4 .
$$
The mean of $\log(2c)$ vanishes. The main term is at least $\rho$ by (2) in the Boyd-family proof, now with $q=\rho/c$ exactly. The error estimates change as follows.

* On $c>\rho$, $q''=\rho\sec v(1+2\tan^2v)\ge1/4$. Thus $-(\arccos q)''\ge1/4$. Each $j$th oscillatory integral has modulus at most $4\sqrt{8/(jn)}<12/\sqrt{jn}$. The two logarithms together contribute at least $-24/n^{3/2}$ after division by $\pi n$ and summation of $\sum j^{-3/2}<3$.
* On $0<c<\rho$, $|q'|\ge\sqrt{1-\rho^2}/\rho\ge\sqrt7/3>3/4$. Thus $|dv/d\tau|\le(4/3)\sinh\tau$ for $\tau=\operatorname{arcosh}q$. Each negative-log integral is at most $(4/3)\sum_{j\ge1}1/(j((jn)^2-1))\le8/(3n^2)$ for $n\ge2$. The four contributions together are bounded below by $-4/n^3$ after normalization.

Consequently $n\ge64$ gives
$$
\log M(P)\ge1/4-24/n^{3/2}-4/n^3>0.2>\log(119/100).
$$

## 4. Integer certificate for the remaining range

Run `python3 five.py` with `python-flint==0.9.0`. As in [the Boyd certificate](boyd.md), write $Q$ after $j$ squarings of the roots of $P$, so $M(Q)=M(P)^{2^j}$ and $\deg Q=2m$. A coefficient of bit length $k$ certifies $M(P)>119/100$ whenever
$$
2^{k-1}\,100^{2^j}>2^{2m}\,119^{2^j}.
$$
Each step takes $Q(z)Q(-z)$ and halves all exponents. The sign of the leading term does not affect the test. For inputs that do not pass it within 12 steps, the script checks exact identities by removing only explicitly verified cyclotomic factors and comparing with $1,L(z),L(-z)$. It stops with an error on any unclassified input.

The range comprises 654,432 tuples in Section 2 with $m<150$ and 7,356 tuples in Section 3 with $m+a<64$. We identify inputs under $z\mapsto-z$ to save work and count every original tuple. Of the 661,788 tuples, 26 have measure one, four have measure $M(L)$, and the rest have measure greater than $119/100$. The four reduced representatives with the Lehmer measure all have $\sigma=1$.

| $m$ | $a$ | $A$ | $B$ |
| ---: | ---: | ---: | ---: |
| 6 | 1 | 1 | −1 |
| 6 | 1 | −1 | −1 |
| 7 | 4 | 1 | 1 |
| 7 | 4 | −1 | −1 |

This proves the claim. It does not assert uniqueness of the input polynomial before the degree and sign reductions.
