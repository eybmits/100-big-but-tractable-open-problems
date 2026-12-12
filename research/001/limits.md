# The smallest accumulation point for at most six terms

[Technical notebook](notes.md) · [Two-dimensional estimate](phase.md) · [Arithmetic certificate](integrals.md)

Let $\mathcal M_6$ be the set of Mahler measures of **all nonzero integer polynomials with at most six nonzero terms**, with no bound on degree or coefficients. Repetitions of a value do not count as accumulation. Let
$$
F(X,Y)=X(X+1)Y^2+(X^2+X+1)Y+(X+1),
\qquad B=\int_{\mathbb T^2}\log|F(X,Y)|.
$$
All tori have probability Haar measure. This is the two-variable example of [Boyd, p. 49](https://ems.press/content/book-chapter-files/27392?nt=1#page=5). For context see [Boyd and Mossinghoff on small limit points](https://doi.org/10.1080/10586458.2005.10128936), [Smyth on closed sets of measures](https://arxiv.org/abs/1606.04338) and [Chervonyi, Gukov and Luong, Section 4](https://arxiv.org/pdf/2610.30277). [Mossinghoff, pp. 1702–1703](https://doi.org/10.1090/S0025-5718-98-01006-0) already gives the six-term polynomial $R=X^2(Y^2-1)+X(Y^3-1)+Y(Y^2-1)$ associated with this limit. In the notation of Section 5 below, $R(-z^{n+1},-z^2)=z^2P_n(z)$. We make no priority claim.

**Claim.** The smallest accumulation point of $\mathcal M_6$ is $e^B$. In fact it is the only accumulation point below $e^{0.23}$. The proof is computer-assisted, using two short [exact checks](integrals.md) on two-dimensional families. The existence of a positive gap for a fixed number of terms is classical. Our target here is the precise first limit in this class.

**Finite reduction.** For the six-term case in the normalization below, an input of measure in $(1,1.19]$ must have $m<1{,}250{,}000$. The [finite search](six.md) is much smaller. We have not excluded every individual measure below Lehmer's number for six terms. An accumulation point is a different question from the minimum.

## 1. Bounds on the proposed limit

The product conditioning in [the Boyd argument](boyd.md) with two independent circle variables gives
$$
B=\frac2\pi\int_0^\rho\frac{\operatorname{arcosh}(1/(4c)-c)}{\sqrt{1-c^2}}\,dc,
\qquad \rho=(\sqrt2-1)/2.
$$
Interchanging the nonnegative integrals that measure the area under this graph gives
$$
B=\frac2\pi\int_0^\infty \arcsin(c(u))\,du,\qquad
c(u)=\frac{\sqrt{1+\cosh^2u}-\cosh u}{2}.
$$
With $r=\operatorname{sech}u$, alternating binomial expansion of $(\sqrt{1+r^2}-1)/(2r)$ gives
$$
r/4-r^3/16\ \le c(u)\le\
r/4-r^3/16+r^5/32-5r^7/256+7r^9/512,\qquad c(u)\le r/4 .
$$
For $0\le x\le\rho<0.21$ one has $x\le\arcsin x\le x+x^3/5$ by comparing derivatives. Use $(2/\pi)\int_0^\infty r^{2k+1}du=\binom{2k}{k}/4^k$ by integration by parts. The lower bound gives $7/32$ and the upper bound, including $r^3/320$ for the correction, gives
$$
0.21875=7/32\le B \le 0.2296661376953125 < 0.23.
\tag{1}
$$

## 2. Reductions

Write $h=\log M(P)$. It is enough to study $0<h<0.23$. Remove a common monomial and normalize the leading sign. As in [the five-term proof](five.md), the end coefficients have modulus one and the polynomial is reciprocal or anti-reciprocal. Indeed $e^{0.23}<1.26$ and $2(1.26-1/1.26)<1$.

There are only finitely many distinct measures in this range from at most five terms. For clarity, the arguments of [Sections 1–3 there](five.md) still apply with the following changes. The coefficient bounds are $|A|\le5,\ |B_{\rm mid}|\le7$. With $|A|\ge2$ the upper magnitude is at most 19, so clipping at $-28$ still gives variation at most $124$. For $m\ge180$ the lower bound $\log 2-62/m-96e^{-7}$ exceeds $0.23$. For $|A|=1$ the only uncertain cases have $m+a<128$, since $1/4-24/128^{3/2}-4/128^3>0.23$. Lower term counts are included in these reductions.

With exactly six terms, center the exponents and double them if necessary, then divide the three positive frequencies by their gcd. These operations preserve the circle average. We have the modulus of
$$
2\sum_{j=1}^3 c_j\cos(v_j\theta+\eta_j)
\tag{2}
$$
where $0<v_1<v_2<v_3=m$, $\gcd(v_1,v_2,v_3)=1$, and $c_j$ are positive integers. The phase shifts are all multiples of $\pi$ for reciprocal polynomials and odd multiples of $\pi/2$ for anti-reciprocal ones. The latter representation omits a scalar of modulus one. By [Akhtari and Vaaler, Theorem 1.1](https://arxiv.org/pdf/1810.12413), $c_j\le\lfloor10e^{0.23}\rfloor=12$. Therefore infinitely many distinct measures in this range require unbounded $m$.

## 3. Replace one circle by a two-dimensional torus

Let $v=(v_1,v_2,v_3)$, and choose a shortest nonzero integer relation $w$ with $w\cdot v=0$, using Euclidean length. It is primitive, and
$$
|w|^2\le 2|v|/\sqrt3 .
\tag{3}
$$
Indeed, the lattice in the plane perpendicular to $v$ has area $|v|$ since $v$ is primitive. A lattice basis augmented by a vector with dot product one with $v$ has determinant of modulus one. Complete the shortest vector to a basis of the plane lattice and subtract a multiple of it from the second vector, making the projection at most $|w|/2$ in modulus. The perpendicular part of the second vector then has length at least $\sqrt3|w|/2$. This gives (3).

Let $H$ be the translated torus $w\cdot x=w\cdot\eta$ modulo $2\pi$. Let $f(x)=\log|2\sum c_j\cos x_j|$ and denote by $h_H$ its mean on $H$. For $T\ge1$ put $f_T=\max(-T,f)$, which is Lipschitz. We claim
$$
|h-h_H|
\le 2(T+5)\frac{|w|}{|v|}+150e^{-T/5}.
\tag{4}
$$
The six characters on $H$ remain distinct, since restricting them further to the given circle yields distinct frequencies.

First compare the clipped averages. Complete $v$ to an integer basis $v,u$ of the lattice perpendicular to $w$. This is possible since $v$ is primitive. In particular $v\times u=\pm w$. Replace $u$ by $u'=u-(u\cdot v)v/|v|^2$, which has length $|w|/|v|$. Uniform independent $\theta,t$ in $[-\pi,\pi]$ give Haar measure on $H$ by $x=\eta+v\theta+u't$, because the change to $u'$ only translates the uniform $\theta$ for each fixed $t$.

The difference between averaging at $t=0$ and averaging over $t$ has modulus at most $\pi\int_H|\partial_{u'} f_T|$. This follows by integrating the derivative on each half interval from zero and bounding each integration weight by $1/2$. For any integral vector $b$ perpendicular to $w$, a line in direction $b$ restricts the sum inside the logarithm to a real trigonometric polynomial of order at most $\|b\|_\infty$. A nonconstant such polynomial and its derivative have at most $2\|b\|_\infty$ zeros each per period. Between them the clipped log has variation at most $T+5$ since $\log(72)<5$. Constant restrictions have zero variation. Integrating over the starting point in $H$ gives
$$
\int_H|\partial_b f_T|\le 4\|b\|_\infty(T+5)/(2\pi).
$$
This extends by scaling to the rational vector $u'$. It proves the first term of (4).

On the original circle the cost of clipping is at most $150 e^{-T/5}$ by [Dobrowolski's sublevel estimate](https://doi.org/10.4153/CMB-2016-066-x) as in [the six-term note](six.md). The same holds on $H$. Indeed in integral coordinates for the plane torus, restrict to lines of a fixed integer direction separating all six exponents, possible by avoiding finitely many proper lines. All the coefficients have modulus at least one, independent of the starting point. Integrate the same bound over the translates. Both clipping corrections lie in the same interval from zero to the stated upper bound, giving (4).

## 4. Identification of the possible limits

The [two-dimensional estimate](phase.md) proves that each $H$ above has one of the following properties.

* The expression factors on the original circle with measure one.
* $h_H=B$.
* $h_H>0.23$.

Moreover $h_H>0.31$ if the largest absolute coordinate of $w$ is at least 100. For $m\to\infty$ take $T=5\log m$ in (4). By (3) the error tends to zero. A sequence of distinct values with a limit strictly below $e^{0.23}$ must therefore tend to $e^B$.

For the finite reduction take $T=60$, so $150e^{-12}<0.001$. If the largest absolute coordinate of $w$ is less than 100, then $|w|<174$. For $m\ge1{,}250{,}000$ the positive-measure cases give
$$
h\ge 7/32-130\cdot174/m-0.001>0.175 .
$$
Otherwise use (3) and the stronger two-dimensional estimate, giving
$$
h\ge 0.31-130\sqrt{2/(\sqrt3\,m)}-0.001>0.175.
$$
Both exceed $\log(119/100)$.

## 5. The proposed limit is attained by distinct measures

For integers $n\ge6$ consider the Laurent expression
$$
G_n(t)=2\cos((n+2)t)-2\cos((n-2)t)+2\cos(3t).
$$
Multiply by $z^{n+2}$, $z=e^{it}$, to obtain a monic six-term polynomial $P_n$. We have
$$
G_n(t)=2\cos t\big(1-4\sin^2t-4\sin t\sin(nt)\big).
$$
The factor $2\cos t$ has mean logarithm zero. Replacing $nt$ by a second, independent angle makes the mean of the other logarithm $B$ by the same change of angles as in [the two-dimensional calculation](phase.md). The one-dimensional means converge to this value. For example clip $G_n$ at a fixed lower log level, use ordinary Fourier approximation of continuous functions on the two-torus for convergence, then use the uniform six-term sublevel estimate and let the clipping level tend to infinity.

Here are details ensuring the values do not become constant. All roots of $P_n$ have moduli tending uniformly to one. Indeed
$$
P_n(z)=(z^4-1)z^{2n}+z^{n+5}+z^{n-1}-z^4+1 .
$$
For any fixed $\epsilon>0$ the first term strictly dominates the rest on $|z|\ge1+\epsilon$ for large $n$, and the polynomial is reciprocal.

There is an open arc around angle $t=\pi/4$ on which **no exterior roots** can have their arguments for all sufficiently large $n$. In a fixed complex neighborhood of that angle, the function $q(t)=1/(4\sin t)-\sin t$ is analytic and its values on the real axis lie strictly inside $(-1,1)$, with positive margin after shrinking the neighborhood. A zero there requires $\sin(nt)=q(t)$. A local analytic branch $a(t)=\arcsin(q(t))$ real on the real axis has bounded derivative on a smaller rectangle. The equation gives $nt=j\pi+(-1)^j a(t)$ for an integer $j$. Imaginary parts give $n|\Im t|\le C|\Im t|$. Thus such a zero has $\Im t=0$ for large $n$. The uniform radial bound puts every zero with argument in a sufficiently small fixed arc inside this rectangle in the angular coordinate.

If a fixed value $M>1$ occurred for infinitely many $n$, it would be algebraic. The product of all exterior roots, counted with multiplicity, is $\pm M$ since nonreal roots occur in conjugate pairs. Every automorphism fixing the number field $K=\mathbb Q(M)$ preserves the exterior multiset. Indeed replacing any exterior root by a root of modulus at most one strictly decreases the product of moduli. Take one exterior root for each such $n$, and its orbit over $K$. All elements of that orbit avoid the indicated arc.

These orbits must become equidistributed in argument, a contradiction. To see it directly, their sizes $b$ tend to infinity, since otherwise infinitely many of the roots would have bounded rational degree and uniformly bounded conjugates, yielding only finitely many monic minimal polynomials. A fixed exterior root cannot persist by the radial bound. The discriminant of the monic minimal polynomial over $K$ is a nonzero algebraic integer. At every embedding of $K$ its logarithmic modulus is at most $b\log b+o(b^2)$ by the Vandermonde determinant bound, since all the conjugates are roots of $P_n$ with moduli uniformly at most $1+o(1)$. The norm is a nonzero integer, so at the chosen embedding the logarithmic modulus is at least $-o(b^2)$ as well.

For orbit elements $\gamma_i$ put $w_i=\gamma_i/\max(1,|\gamma_i|)^2$. For $0<r<1$, use
$$
|1-rw_i\bar w_j|\ge\sqrt r\,\frac{|\gamma_i-\gamma_j|}
{\max(1,|\gamma_i|)\max(1,|\gamma_j|)} .
$$
This follows by squaring. Expand the logarithm, separate the diagonal terms, and use the discriminant estimate to get
$$
\sum_{k\ge1}\frac{r^k}k\left|\frac1b\sum_i w_i^k\right|^2
\le \frac{\log(1/(1-r))}{b}+\tfrac12\log(1/r)+o(1).
$$
Let $n\to\infty$ along the subsequence and then $r\uparrow1$. Every fixed nonconstant Fourier coefficient of the angular distributions tends to zero by uniform convergence of the moduli to one. This proves equidistribution by trigonometric approximation, contradicting the omitted arc. Thus $e^B$ is a genuine accumulation point.
