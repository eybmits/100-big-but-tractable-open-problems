# The two smallest measures above one in a signed Boyd family

[Technical notebook](notes.md)

This note treats an infinite family associated with the computation, with an analytic estimate for large exponents and a short integer certificate for the rest. No priority claim is made.

Consider
$$
F(X,Y)=X(X+1)Y^2+(X^2+X+1)Y+(X+1).
$$
This is the polynomial in [Chervonyi, Gukov and Luong, equation (15)](https://arxiv.org/pdf/2610.30277), also given by [Boyd, p. 49](https://ems.press/content/book-chapter-files/27392?nt=1#page=5). The two-variable polynomial has seven terms. For all integers $a,b$ and independent signs $s,t\in\{-1,1\}$, take $F(s z^a,t z^b)$ up to a signed monomial. Negative exponents are allowed. Multiplying or dividing by cyclotomic factors preserves its measure.

**Claim.** Every member of this family of measure at most $1.19$ has measure $1$, $M(L)$ or $M(H)$, where
$$
\begin{aligned}
L(z)&=z^{10}+z^9-z^7-z^6-z^5-z^4-z^3+z+1,\\
H(z)&=z^{18}-z^{17}+z^{16}-z^{15}-z^{12}+z^{11}-z^{10}+z^9\\
&\qquad -z^8+z^7-z^6-z^3+z^2-z+1 .
\end{aligned}
$$
All three possibilities occur. We have $1.17<M(L)<1.18<M(H)<1.19$. In particular Lehmer's number is the minimum above one **within this family**. The unrestricted problem includes polynomials for which we have no such representation.

## 1. Reduce to coprime nonnegative exponents

Dividing by $XY$ gives $1+X+X^{-1}+Y+Y^{-1}+XY+(XY)^{-1}$. On substitution this is the sum of one and three signed cosine pairs with exponents $a,b,-a-b$. Their signs have product one. Permute the pairs and reverse all three exponents if needed to make the first two exponents nonnegative with $0\le a\le b$. The third sign is the product of the other two. If both exponents vanish the absolute constant is $1$ or $7$. Otherwise divide by the common gcd, since $z\mapsto z^k$ preserves probability Haar measure. Write $m=a+b$ for the reduced sum. The exact integer polynomial to be tested is
$$
P(z)=z^m\big(1+s(z^a+z^{-a})+t(z^b+z^{-b})+st(z^m+z^{-m})\big).
\tag{1}
$$
It is nonzero, including when $a=0$.

## 2. Condition on the product of the two arguments

Write $X=s e^{ia\theta},\ Y=t e^{ib\theta}$ and $XY=e^{2iv}$, with $-\pi/2\le v<\pi/2$. For uniform $\theta$ the parameter $v$ is uniform on this interval. Write $X=e^{i(v+u)},Y=e^{i(v-u)}$. At fixed $v$, the values of $u$ are a uniform grid of $m$ points modulo $2\pi$, because $\gcd(a,m)=1$. They have
$$
m u\equiv\psi(v)=(2a-m)v+m\arg(s)-a\arg(st)\pmod{2\pi}.
$$
With $c=\cos v$ and $q=1/(4c)-c$, we have
$$
F/(XY)=4c^2-1+4c\cos u=2c e^{-iu}(e^{2iu}-2q e^{iu}+1).
$$
For each root $w$ of the quadratic $Z^2-2q Z+1$, multiply over the grid. The conditional mean of $\log|e^{iu}-w|$ is $m^{-1}\log|e^{i\psi(v)}-w^m|$. The circle mean of $\log(2\cos v)$ over this interval is zero, by the mean of $\log|1+e^{2iv}|$.

Let $\rho=(\sqrt2-1)/2$ and $v_0=\arccos\rho$. On $|v|\le v_0$ we have $-3/4\le q\le 1$, and the roots are $e^{\pm i\alpha(v)}$ with $\alpha=\arccos q$. On $v_0<|v|<\pi/2$ they are $e^{\pm\tau(v)}$ with $\tau=\operatorname{arcosh}q>0$. Pulling $e^{m\tau}$ out of the larger term, the main contribution to $\log M(P)$ is
$$
B=\frac2\pi\int_{v_0}^{\pi/2}\tau(v)\,dv
=\frac2\pi\int_0^\rho\frac{\operatorname{arcosh}(1/(4c)-c)}{\sqrt{1-c^2}}\,dc\ \ge\ \rho .
\tag{2}
$$
For the inequality use $1/4-\rho^2=\rho$ so $1/(4c)-c\ge \rho/c$. Substitution $c=\rho/\cosh x$ and integration by parts give $\int_0^\rho\operatorname{arcosh}(\rho/c)\,dc=\rho\int_0^\infty dx/\cosh x=\pi\rho/2$.

## 3. Bound the error on the interval with both roots on the circle

The two remaining integrals on this interval, before the common factor $1/(\pi m)$, are
$$
\int_{-v_0}^{v_0}\log|1-\exp(i(\pm m\alpha(v)-\psi(v)))|\,dv .
$$
Throughout the open interval we have $-\alpha''(v)\ge1/2$. Indeed,
$$
-\alpha''=\frac{q''(1-q^2)+q(q')^2}{(1-q^2)^{3/2}},
\qquad q''=c-\frac1{4c}+\frac1{2c^3}.
$$
If $c\le1/2$ then $q\ge0$ and $q''\ge 1/2$, which suffices. For $c\ge1/2$ the numerator is
$$
\frac{64c^6-80c^4+52c^2-1}{64c^5}.
$$
Subtract $1/2$ from this expression. Its new numerator is at least $c^2(48(c^2-1)^2+4)-1\ge0$, using $32c^5\le16(c^4+c^6)$. This proves the curvature estimate.

For a real phase $f$ with second derivative of constant sign and magnitude at least $\lambda$, we use
$$
\left|\int e^{if(v)}\,dv\right|\le 4\sqrt{2/\lambda}.
$$
Indeed, the part with $|f'|\le\eta$ has length at most $2\eta/\lambda$. Integration by parts on each of at most two other intervals costs at most $2/\eta$ by monotonicity of $1/f'$. Take $\eta=\sqrt{2\lambda}$. The bound persists by limits at open endpoints.

Use $\log|1-r e^{iw}|=-\sum_{j\ge1}r^j\cos(jw)/j$ first with $0<r<1$. The phase $j(\pm m\alpha-\psi)$ has curvature at least $jm/2$, so each of the two integrals has absolute value at most
$$
\frac{8}{\sqrt m}\sum_{j\ge1} j^{-3/2}<\frac{24}{\sqrt m}.
$$
The limit $r\uparrow1$ preserves the lower bound by Fatou's lemma applied to $\log 2-\log|1-r e^{iw}|$. Thus the total contribution from this interval is at least $-16/m^{3/2}$ after division by $\pi m$.

## 4. Bound the error on the outer intervals

After (2) each remaining logarithm is at least $\log(1-e^{-m\tau})$. For $v>v_0$ we have $q'=\sin v(1+1/(4c^2))>6$ since $c\le\rho<0.21$ and $\sin v>0.97$. Hence $dv/d\tau\le\sinh\tau/6$. For $m\ge2$,
$$
\int_{v_0}^{\pi/2}-\log(1-e^{-m\tau})\,dv
\le\frac16\sum_{j\ge1}\frac{1}{j((jm)^2-1)}
\le\frac1{3m^2},
$$
using $\sum j^{-3}<3/2$. This uses the nonnegative series for the negative logarithm, so exchanging sum and integral is valid. There are two logarithms and two outer intervals. Their total error after normalization is bounded below by $-1/(2m^3)$.

Combining the estimates, for $m\ge64$,
$$
\log M(P)\ge \rho-\frac{16}{m^{3/2}}-\frac1{2m^3}
>0.175>\log(1.19).
$$
For instance, $\rho>0.207$ and the first four terms of the exponential series at $0.175$ already exceed $1.19$.

## 5. Exact finite check

[Run the certificate](boyd.py) with `python3 boyd.py` from this directory. It uses [integer polynomial routines](sparse.py) and the standard library only. It visits all 2,460 reduced sign and exponent tuples with $1\le m<64$. No sampling of angles or numerical root approximations enters the test.

For $P=E(z^2)+zO(z^2)$ put $P_1(X)=E(X)^2-XO(X)^2$. Then $P_1(z^2)=P(z)P(-z)$, so $M(P_1)=M(P)^2$ and the degree is unchanged. For the polynomial $Q$ after $j$ steps and $n=2^j$ we have
$$
2^{-\deg P}\|Q\|_{\ell^1}\le M(P)^n\le\|Q\|_{\ell^1},
$$
where the norm is the sum of absolute coefficients. The lower bound follows by factoring $Q$ into linear terms and the upper bound by the maximum on the unit circle. The script compares powers of integers, with both sides of each test cleared of denominators.

| Outcome | Reduced tuples | Certificate |
| --- | ---: | --- |
| $M>119/100$ | 2,442 | Lower bound within 12 squarings |
| $M=1$ | 10 | Signed monomial or cyclotomic product |
| $M=M(L)$ | 6 | $L(\pm z)$ times cyclotomic factors, up to sign |
| $M=M(H)$ | 2 | $H(\pm z)$ times cyclotomic factors, up to sign |

The last three rows are verified by direct polynomial identities. The strict intervals for $L$ and $H$ follow from both coefficient bounds after 13 squarings. The reduced exponent pairs for $L$ are $(3,5),(2,7),(1,11)$ and that for $H$ is $(1,10)$. The script prints all signs. This concludes the claimed classification for the entire signed family.
