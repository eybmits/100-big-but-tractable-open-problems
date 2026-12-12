# A periodic prefix forces large boundary logarithm

[Technical notebook](../notes.md)

For $0<h=\log M(P)<1/4$ and a nonzero integer polynomial $P$, remove the initial monomial and normalize $P(0)=1$ by choosing sign. Arbitrary cyclotomic products and quotients normalized at zero may be applied before the test. Write
$$
  g(t)=\log|P(e^{2\pi it})|-h,\qquad
  P(z)=\prod_{m\ge1}(1-z^m)^{-c_m}
$$
formally, with integer $c_m$. Suppose some nonzero integer word $C$ of period $q$ satisfies $c_n=C_n$ through $1\le n<N$, where $q\le N^{1/8}$, $hN\le1$. Write $C_n=\sum_{a\bmod q} w_a e^{2\pi i a n/q}$, and $W=\sum_a|w_a|$, which is at least one.

**Proposition.** For all sufficiently large $N$,
$$
 \|g\|_1\gg W\left(\frac{\varphi(q)}{q}\right)^2\log N
 \gg \frac{\log N}{(1+\log\log(3N))^2}.
$$
In particular this gives a single logarithm bound up to iterated logarithms when $N\ge h^{-\epsilon}$ for fixed $\epsilon>0$. There is no requirement $C_{-n}=C_n$.

The point of the test is that a real measure can have a long constant prefix of integer Fourier coefficients at bounded cost. Here the coefficients of the logarithm involve additional divisor sums, which force contributions on many rational grids.

## 1. The finite approximation

Let $B$ be the finite Blaschke product of interior zeros normalized to one at zero. The analytic function $G=\log(P/B)$, normalized to vanish at zero, satisfies $G_n=2\widehat g(n)$ for $n>0$. Indeed all individual root logarithms after removing $B$ have square-integrable boundary values, and $|B|=e^h$ there. For $\alpha=r e^{2\pi i x}$ an interior zero the contribution to $[z^n]\log B$ has modulus $(r^{-n}-r^n)/n\le 2(-\log r)e^{nh}$, since $\sum_{r<1}-\log r=h$. Consequently
$$
 2\widehat g(n)=\sum_{d\mid n}\frac{C_{n/d}}d+O(h)
          \quad(1\le n<N).
$$
Put $D=\lfloor N^{1/16}\rfloor$ and $L=\lfloor N^{1/4}\rfloor$. For $d\le L$, take all $d$ points $x$ on the circle with $dx=-a/q\bmod1$, for each $a\bmod q$. Give each such point weight $w_a/d^2$, combining coincident weights additively. These complex atoms, denoted $(x,A_x)$, have total variation at most $W(1+\log L)$. Their positive Fourier coefficients are precisely the divisor sums restricted to $d\le L$.

For $F_N$ the Fejér kernel with coefficients $(1-|n|/N)_+$ and $H_N(t)=\sum_{1\le n<N}(1-n/N)e^{2\pi i n t}$, this gives
$$
   2 F_N*g(t)=\sum_x 2\Re(A_x H_N(t-x))+R(t),
 \qquad
  \|R\|_2\ll \sqrt N\left(h+\frac{W\sqrt{1+\log L}}{L}\right).
$$
To see the tail estimate, use $|C_n|\le W$ and
$$
 \sum_{n<N}\left(\sum_{\substack{d\mid n\\d>L}}\frac1d\right)^2
 \le N\sum_{d,e>L}\frac{\gcd(d,e)}{d^2e^2}
 \ll N\sum_{m\ge1}\frac1{m^3}\min(1,m/L)^2
 \ll N\frac{1+\log L}{L^2}.
$$
The middle step sums over the common divisor $m$.

## 2. Aggregating the weights

For every $d\le D$ coprime to $q$, select the lifts $dx=-a/q$ with $qx$ of exact order $d$. There are $\varphi(d)$ lifts for each $a$, since $x=(-a+qj)/(qd)$, and $q$ is invertible modulo $d$. These selected points are distinct across all the choices of $d,a$. At each selected point an index $e$ contributes exactly when $d\mid e$. The combined coefficient there is
$$
  A_x=\frac1{d^2}\sum_{s\le L/d}\frac{w_{sa}}{s^2}.
$$
The subscripts are read modulo $q$.

For the operators $T_sw(a)=w_{sa}$, we have $T_sT_t=T_{st}$ and $\|T_s\|_{1\to1}\le\gcd(s,q)$. Hence
$$
  \mathcal A=\sum_{s\ge1}T_s/s^2,\qquad
  \mathcal A^{-1}=\sum_{s\ge1}\mu(s)T_s/s^2
$$
are inverse by the ordinary Möbius identity and absolute convergence. The latter operator has norm at most
$$
 \sum_{s\ge1}\frac{\gcd(s,q)}{s^2}
 =\zeta(2)\sum_{r\mid q}\frac{\varphi(r)}{r^2}
 \le\zeta(2)\frac q{\varphi(q)} .
$$
Thus $\|\mathcal A w\|_1\gg W\varphi(q)/q$. Truncation at $L/d$ costs at most $O(WqD/L)=O(WN^{-1/16})$.

For clarity the elementary bound $q/\varphi(q)\ll1+\log\log(3q)$ follows by splitting its product at $y=2+\log q$. The larger prime factors cost a bounded product since their number is at most $\log q/\log 2$. For $p\le y$, replacing $p^{-1}$ by $p^{-1-1/\log y}$ costs a factor at most $\exp((2/\log y)\sum_{p\le y}(\log p)/p)=O(1)$. Here the sum is $O(\log y)$ by dyadic subdivision, since the product of primes between $m$ and $2m$ divides $\binom{2m}{m}\le4^m$ for integral $m$. The modified product is at most $\zeta(1+1/\log y)\le1+\log y$.

The sum of $|A_x|$ on the selected points is consequently at least a constant times
$$
 W\frac{\varphi(q)}q\sum_{\substack{d\le D\\(d,q)=1}}\frac{\varphi(d)}{d^2}
  \gg W\left(\frac{\varphi(q)}q\right)^2\log D .
$$
Indeed factor each integer at most $D$ into its part supported on primes dividing $q$ and its remaining part. The harmonic sum over the former parts is at most $q/\varphi(q)$, so the coprime harmonic sum is at least $\varphi(q)\log D/q$. The identity $\sum_{e\mid n}\varphi(e)=n$ bounds that coprime harmonic sum from above by $\zeta(2)$ times the displayed coprime totient sum.

## 3. Testing disjoint arcs

Take arcs $|t-x|\le1/(8N)$ about the selected points. Distinct atoms anywhere in the finite approximation are separated by at least $1/(qL^2)$, so the arcs are disjoint. On each arc
$$
 \int_{-1/(8N)}^{1/(8N)} |2\Re(A_xH_N(t))|\,dt\gg |A_x|.
$$
In fact for $1/(16N)\le t\le1/(8N)$ both the real and imaginary parts of $H_N(t)$ are $\gg N$, using for example $N/4\le n\le N/2$ in the sum. Pair $t$ and $-t$ to see both components of the coefficient.

Other atoms contribute at most $O(W(1+\log L)qL^2)$ pointwise on the arc by geometric summation, since $|H_N(u)|\ll1/\|u\|_{\mathbb R/\mathbb Z}$. The union has length $O(qD^2/N)$, so this error integrates to $O(W(1+\log N)N^{-1/8})$. By Cauchy–Schwarz the integral of $|R|$ there is
$$
 O\left(\sqrt q D\left(h+W\sqrt{1+\log L}/L\right)\right)
   =O(W N^{-1/8}\sqrt{1+\log N}).
$$
These errors are negligible compared to the mass from Section 2. Since $\|2 F_N*g\|_1\le2\|g\|_1$, this proves the proposition.
