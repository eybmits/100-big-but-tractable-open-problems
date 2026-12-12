# The two-dimensional step for six terms

[Technical notebook](notes.md)

[Main theorem](limits.md) · [Integral certificate](integrals.md)

Consider $2\sum c_j\cos x_j$ on the affine two-torus $H$ of [Section 3](limits.md), with frequencies and signs as there. Write $h_H$ for the mean logarithm of its absolute value. Let $r$ be the largest absolute coordinate of the primitive relation defining $H$.

**Claim.** Either the original circle expression has measure one, or $h_H=B$, or $h_H>0.23$. If $r\ge100$ then $h_H>0.31$. Here $B$ denotes the two-variable logarithmic measure in [the main theorem](limits.md).

## 1. Which coefficients need attention?

The six frequencies on $H$ are the images of $\pm e_j$ in the rank-two lattice $\mathbb Z^3/\mathbb Zw$. They are distinct, nonzero and span the plane. At every vertex of their convex hull the log measure is at least the logarithm of the coefficient modulus. Indeed, take an integer linear functional with a strict maximum at that vertex and apply Jensen's formula along the corresponding lines, for every translate. The leading coefficient along those lines has constant modulus.

If some vertex coefficient has modulus at least two, we are done. Otherwise at least two opposite pairs are vertices. If a nonunit coefficient remains, its frequency pair is in the convex hull of the other two pairs. Its absolute relation coefficient is then at least the sum of the other two, by expressing that frequency as a combination of the other two with sum of absolute coefficients at most one.

Permute and change signs of angular coordinates, which preserves the cosines. We therefore study
$$
2C\cos z+2\cos x+2\cos y,\qquad
r z+s x+t y\equiv\beta\pmod{2\pi}
\tag{1}
$$
where $r\ge s\ge t\ge0$, $s\ge1$, $\gcd(r,s,t)=1$, $1\le C\le12$ is integral and $C>1$ requires $r\ge s+t$. Moreover $r>s-t$, since equality would require $t=0,\ r=s=1$, identifying two frequencies up to sign. By the allowed phase offsets, $\beta$ is a multiple of $\pi/2$ and it is a multiple of $\pi$ when $r+s+t$ is even.

## 2. Three special relations

Use $x=v+u$, $y=v-u$, so that the last two terms sum to $4\cos v\cos u$. The pullback of Haar measure through this covering uses all sheets. Equivalently take $v,u$ independent uniform angles and $z$ uniform among the $r$ choices from (1). This works because the map to $(x,y)$ preserves uniform measure and translation in $H$ permutes the corresponding fibers.

**The triple $(1,1,1)$.** Necessarily $C=1$. If $\beta$ is an odd multiple of $\pi/2$, translating all three angles by a common signed quarter turn reduces (1) to a sum of three sines with angle sum zero. This factors as a signed product of three factors $2\sin(\theta_j/2)$ by the addition law. On the original circle every frequency is nonzero, so each factor has mean log modulus zero. For $\beta=0$ or $\pi$, a common half turn if needed reduces to $\beta=0$. We have $2\cos(2v)+4\cos v\cos u$, covered by the independent-angle integral of [the additive triple calculation](centers.md) with center zero. The main term is at least $(\sqrt3-1)/2>0.31$, with no grid error for independent angles.

**The triple $(2,1,1)$.** If $\beta=0$, then $\cos z=\pm\cos v$, giving $2\cos v(\pm C+2\cos u)$. When $C=1,2$ this has measure one on the original circle, since both $u$ and $v$ have nonzero frequencies there, possibly half-integral. One can average over two periods using the periodicity of the original expression and continuous lifts of the angles. For $C\ge3$ Jensen gives $h_H=\operatorname{arcosh}(C/2)>0.31$. If $\beta=\pi$, then $\cos z=\pm\sin v$. After factoring out $2\cos v$, the log mean in $u$ contributes $\operatorname{arcosh}(\max(1,C|\tan v|/2))$. For $c=|\cos v|$ below $\rho=C/\sqrt{4+C^2}$ the second argument is at least $\rho/c$. The integral as in [the Boyd proof, equation (2)](boyd.md) gives $h_H\ge\rho\ge1/\sqrt5$.

**The triple $(4,3,3)$ with $\beta=\pi$.** Here $C=1$. Set $v=\pi/2-2w$, $z=3w$. Uniform independent $w,u$ give the Haar distribution on $H$. Indeed this maps onto the connected two-torus in (1), since its two integer directions have rank two and the defining relation is primitive. The expression is
$$
2\cos(3w)+4\sin(2w)\cos u
=2\cos w\big(1-4\sin^2 w+4\sin w\cos u\big).
$$
The first factor has mean logarithm zero. Translating $u$ by $\pi$ and replacing $w$ by $\pi/2-w$ identifies the other factor, up to sign, with $F/(XY)$ under the angular coordinates of [the Boyd calculation](boyd.md). Thus $h_H=B$.

## 3. Conditioning and Fourier expansion

For all remaining relations let $A=2\cos v$. First take $C=1$. On $|A|\ge1$, each component at fixed $v$ of
$$
r z+(s-t)u=\beta-(s+t)v\pmod{2\pi}
$$
is a circle on which the frequency of $u$ has absolute value $r/\gcd(r,s-t)$, strictly larger than that of $z$. Consequently the mean logarithm of $|2\cos z+2A\cos u|$ there is at least $\log|A|$ by Jensen. The case $s=t$ permits $z$ constant on a component. Equivalently this parameterization follows from Bézout's identity after dividing the relation by the gcd and retaining every component.

On $|A|\le1$ use the quadratic in $e^{iz}$ with roots $e^{\pm i\alpha}$ where $\cos\alpha=-A\cos u$. Its leading coefficient has modulus one. For each root the uniform $r$-point grid in $z$ gives a log contribution of
$$
\frac1r\log\left|1-\exp\big(i(\pm r\alpha-\beta+(s+t)v+(s-t)u)\big)\right|.
$$
For $C\ge2$ the same calculation with $\cos\alpha=-(A/C)\cos u$ applies for **all** $v$, and we add $\log C$.

Use the Fourier series for $\log|1-\rho e^{iw}|$ with $0<\rho<1$ and let $\rho\uparrow1$. The upper bound $\log 2$ permits reverse Fatou for a lower bound on the actual mean. The series of averaged terms is absolutely summable by Section 5. The two signs of $\alpha$ give cosines, and symmetry in $u,v$ removes all sine terms. Put
$$
n=jr,\qquad \ell=j(s-t),\qquad p=j(s+t),\qquad
D_{n,\ell}(a)=\int T_n(a\cos u)\cos(\ell u)\,du,
$$
where $T_n(\cos x)=\cos(nx)$ and the integral is normalized on the circle. Write
$$
I_{n,\ell,p}(C)=\int_{|2\cos v|\le C}D_{n,\ell}(2\cos v/C)\cos(pv)\,dv .
$$
The last integral also uses circle probability measure, restricted to the indicated set. We have proved
$$
h_H\ge b_C-2\sum_{j\ge1}
\frac{(-1)^n\cos(j\beta)}{n}\,I_{n,\ell,p}(C),
\tag{2}
$$
where $b_C=\log C$ for $C\ge2$. For $C=1$ the mean of $\log|2\cos v|$ vanishes, so
$$
b_1=\int\log^+|2\cos v|\,dv
=\frac1\pi\int_0^1\frac{-\log a}{\sqrt{1-a^2/4}}\,da
\ge\frac{1+1/72}{\pi}>0.322 .
$$
The inequality uses $1/\sqrt{1-a^2/4}\ge1+a^2/8$.

## 4. A squared integral for the Fourier coefficient

The coefficient $D_{n,\ell}$ vanishes if $n-\ell$ is odd. Otherwise $n-\ell=2q$ with $q\ge1$. The Chebyshev polynomials of the second kind satisfy $U_n(\cos u)=\sin((n+1)u)/\sin u$ and $2T_n=U_n-U_{n-2}$. The Fourier coefficient of $U_n(a\cos u)$ at $\ell$ is the radial Zernike polynomial
$$
Z_{n,\ell}(a)=\sum_{i=0}^q
\frac{(-1)^i(n-i)!}{i!(q-i)!(q+\ell-i)!}a^{n-2i}.
$$
Indeed expand $U_n(x)=\sum_i(-1)^i\binom{n-i}i(2x)^{n-2i}$ by its three-term recurrence and take the coefficient of $e^{i\ell u}$. It follows that $D_{n,\ell}=(Z_{n,\ell}-Z_{n-2,\ell})/2$.

For completeness, put $y=a^2$. Expanding the derivative gives
$$
Z_{n,\ell}(a)=a^\ell R_q(y),\qquad
R_q(y)=\frac{y^{-\ell}}{q!}\frac{d^q}{dy^q}\big(y^{q+\ell}(y-1)^q\big).
$$
Against the weight $y^\ell$ on $[0,1]$, integration by parts $q$ times gives zero against any polynomial of degree less than $q$. Against $R_q$ it gives $\binom{2q+\ell}{q}\int_0^1 y^{q+\ell}(1-y)^qdy=1/(n+1)$. This also holds at $q=0$. Thus the two Zernike terms are orthogonal with weight $a\,da$, and
$$
\int_0^1 a D_{n,\ell}(a)^2\,da=\frac{n}{4(n^2-1)} .
\tag{3}
$$
Also $|D_{n,\ell}(a)|\le1$ for $|a|\le1$ directly from its definition.

## 5. Uniform tails and large relations

For $n\ge10$ the following estimates are uniform in $\ell,p$.
$$
\begin{aligned}
|I_{n,\ell,p}(1)| &\le \frac{0.21+0.51\sqrt{1.76+\tfrac12\log n}}{\pi\sqrt n},\\
|I_{n,\ell,p}(C)| &\le \frac{1.4+0.17 C\sqrt{\log n}}{\sqrt n}\qquad(C\ge2).
\end{aligned}
\tag{4}
$$
For the first, the variable $a=|2\cos v|$ has density $1/(\pi\sqrt{1-a^2/4})$. Use $|D|\le1$ up to $a_0=1/(5\sqrt n)$ and Cauchy–Schwarz with (3) above it. The integral of $1/(a(1-a^2/4))$ from $a_0$ to 1 is at most $\log(1/a_0)+\frac12\log(4/3)\le1.76+\frac12\log n$. For the second, put $y=|\cos v|$, of density $2/(\pi\sqrt{1-y^2})$. Outside $1/\sqrt n\le y\le\sqrt{1-1/n}$ the probability is $(4/\pi)\arcsin(1/\sqrt n)\le1.4/\sqrt n$. On the middle interval the integral of $1/(y(1-y^2))$ equals $\log(n-1)$. Apply (3) using $a=2y/C$, which costs a factor $C/2$ in the square root. This gives (4).

If $r\ge10$, use $\sum_{j\ge1}j^{-3/2}<3$ and $\sum_{j\ge1}j^{-3/2}\log j<5$ by integral comparison. By Cauchy–Schwarz the subtracted series in (2) has absolute value at most
$$
\begin{cases}
\displaystyle \frac{6}{\pi r^{3/2}}\left(0.21+0.51\sqrt{1.76+\frac12\log r+5/6}\right),& C=1,\\
\displaystyle \frac6{r^{3/2}}\left(1.4+0.17 C\sqrt{\log r+5/3}\right),& C\ge2 .
\end{cases}
$$
These bounds decrease with $r$. At $r=10$ subtracting them from the corresponding $b_C$ gives more than $0.23$ in all cases. For $2\le C\le12$ it suffices to check 2 and 12 by concavity in $C$. At $r=100$ the same calculation gives more than $0.31$.

For $2\le r\le9$ use [the exact finite certificate](integrals.md). It checks 411 unweighted and 2,409 weighted parameter choices after symmetry and the three special cases. In each remaining case the right side of (2) is strictly greater than $0.23$. This completes the two-dimensional estimate.
