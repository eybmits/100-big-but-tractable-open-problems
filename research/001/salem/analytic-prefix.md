# A single logarithm estimate from the analytic boundary logarithm

[Technical notebook](../notes.md)

Let $P$ be a nonzero integer polynomial with $0<h=\log M(P)<1/4$. Remove its initial monomial and choose overall sign so $P(0)=1$. Arbitrary finite products and quotients of cyclotomic polynomials, with constant terms normalized to one, may first be applied, retaining the notation $P$. Let $B$ be the finite Blaschke product of the interior zeros normalized to $B(0)=1$, and put $G=\log(P/B)$, $G(0)=0$, as in [the moment argument](../moments.md). Set
$$
  K=1+\|G\|_{H^1},\qquad
  \|G\|_{H^1}=\sup_{0<r<1}\int_0^1 |G(re^{2\pi i x})|\,dx .
$$
**Theorem.** Uniformly in the number of roots,
$$
   \log(1/h)\ \ll\ K(1+\log K)^3.
   \tag{1}
$$
The right side uses the full analytic logarithm. Its real part alone is the centered logarithm in [the double logarithm estimate](../cover.md). The [compression estimate](../geometry/short.md) gives the later result for the real part alone.

The proof below is self-contained apart from standard elementary complex and Fourier analysis. It uses a one-sided test of the type used by McGehee, Pigno and Smith in their proof of the Littlewood conjecture. The additional points are the approximation by truncated divisor sums on *every prefix*, and the integer constraint for the cyclotomic exponents.

## 1. Analytic replacement of the formal logarithm

Use coefficients indexed by positive integers unless specified. Put
$$
 (Wc)_n=\sum_{d\mid n}c_{n/d}/d,\qquad
 (U_D v)_n=\sum_{\substack{d\mid n\\d\le D}}\mu(d)v_{n/d}/d
$$
with $\mu$ the Möbius function. The formal expansion $P(z)=\prod_{m\ge1}(1-z^m)^{-c_m}$ has integer exponents by successively cancelling each new coefficient. Infinitely many are nonzero since $h>0$. The coefficients of the formal $L=\log P$ are $Wc$.

Write $S_b f(z)=\int_0^z b(w)f'(w)\,dw$, also for formal series. Differentiating $P=B\exp G$ gives the identity
$$
 L=F-S_{B-1} L,\qquad F=B-1+S_B G .
 \tag{2}
$$
We have $\|B\|_\infty\le e^h$, $\|B-1\|_2^2=e^{2h}-1\le4h$, and $\|F\|_{H^1}\ll K$ by the analytic integration estimate proved below.

For the single column $f_m=-\log(1-z^m)$ of $W$, the $n$th coefficient of $S_b f_m$ equals
$$
    \frac mn\sum_{j=1}^{\lfloor n/m\rfloor} b_{n-mj},
$$
where $b_0$ is included. This is bounded on coefficient $\ell^2$, uniformly in $m$, by Hardy averaging on each residue class. Indeed for nonnegative $a_i$,
$$
 \left(\frac1l\sum_{i=1}^l a_i\right)^2
 \le 2 l^{-3/2}\sum_{i=1}^l i^{1/2}a_i^2 ,
$$
and summing over $l$ gives at most $6\sum_i a_i^2$. Thus for a prefix through $n_s$, the index of the $s$th nonzero $c$, (2) gives
$$
 \|(L-F)_{1:n_s}\|_2\ll \sqrt h \sum_{m\le n_s}|c_m|.
 \tag{3}
$$
### Analytic integration estimate

For analytic functions on the disk we have
$$
 \|S_b f\|_{H^1}\ll \|b\|_\infty\|f\|_{H^1}.
$$
It suffices by radial dilation to prove the estimate for functions analytic through the closed disk. We may choose dilations without boundary zeros of $f$, and assume $f\ne0$. Write $f=uv$ by removing its finite Blaschke product, taking the square root of the zero-free part and assigning the Blaschke product to one of the two factors. Both factors are analytic through the closed disk and $\|u\|_2\|v\|_2=\|f\|_1$ on the circle.

For a trigonometric polynomial $\phi$ with $\|\phi\|_\infty\le1$, let $H$ be its harmonic extension, so $|H|\le1$. Use normalized area $dA$, normalized arc measure $dm$, and $d\omega=\log(1/|z|)dA$. Since $S_b f(0)=0$, Fourier expansion gives
$$
 \int S_b f\,\bar\phi\,dm
  =2\int b f'\,\overline{\partial H}\,d\omega,
 \qquad
 \int |u'|^2\,d\omega\le\tfrac12\|u\|_2^2 .
$$
Here $\partial=(\partial_x-i\partial_y)/2$. We also have
$$
  \int |v|^2|\nabla H|^2\,d\omega\ll \|v\|_2^2.
$$
Indeed the product rule and $2ab\le \epsilon a^2+b^2/\epsilon$ give
$\Delta(|v|^2|H|^2)\ge |v|^2|\nabla H|^2-C|v'|^2$. Integrate and use Green's formula $\int\Delta w\,d\omega=2(\int w\,dm-w(0))$. Now split $f'=u'v+uv'$ and apply Cauchy–Schwarz. This bounds the displayed boundary pairing by $C\|b\|_\infty\|u\|_2\|v\|_2$. Taking the supremum over $\phi$ gives the desired estimate, by uniform trigonometric approximation of continuous functions.

## 2. A divisor-tail estimate for sparse inputs

Set
$$
  l=1+\log(2k),\qquad J=1+\log l,\qquad
  D=\lceil \exp(C_0 J^2)\rceil .
$$
For $C_0$ a sufficiently large absolute constant and $c$ supported on at most $k$ positive indices,
$$
    \|(I-U_D W)c\|_2\le l^{-10}\|c\|_2 .
 \tag{4}
$$
The norm is over the entire half-line. We supply the argument to track the dependence on $k$.

The dilation coefficients of $I-U_D W$ vanish for indices $a\le D$ and are bounded by $\tau(a)/a$ otherwise, with $\tau$ the divisor count. Put $\alpha=1-1/(8J)$. In modulus the operator is dominated by $D^{\alpha-1}$ times the positive dilation operator with weights $\tau(a)a^{-\alpha}$ acting on $|c|$. We bound the latter operator on $k$ columns by $\exp(CJ)$.

For column indices $i,j$, put $p=i/\gcd(i,j)$, $q=j/\gcd(i,j)$. Their inner product is at most
$$
 \frac{\tau(p)\tau(q)}{(pq)^\alpha}
    \sum_{a\ge1}\frac{\tau(a)^2}{a^{2\alpha}}
 \ll \prod_{\ell\ {\rm prime}}
      (1+|\nu_\ell(i)-\nu_\ell(j)|)
      \ell^{-\alpha|\nu_\ell(i)-\nu_\ell(j)|}.
$$
The constant is uniform since $\alpha\ge7/8$ and the series converges already at $7/8$, as follows from its Euler product. Denote the matrix on the right, omitting the implicit constant, by $H$, indexed by the chosen support. It is real symmetric with nonnegative entries. For even $m=2\lceil l\rceil$, expand ${\rm tr}(H^m)$ over closed walks. At each prime the successive valuation increments sum to zero. Once the initial index and all the increments are specified there is at most one walk. Therefore
$$
 {\rm tr}(H^m)\le k\prod_{\ell}
 \sum_{\substack{e_1+\cdots+e_m=0\\ e_j\in\mathbb Z}}
       \prod_{j=1}^m(1+|e_j|)\ell^{-\alpha |e_j|}.
$$
For $\ell\le Q=(100l)^4$, omit the constraint and bound each factor by $(1+C\ell^{-\alpha})^m$. Since $Q^{1-\alpha}\ll1$, their product is at most $\exp(CmJ)$ by the harmonic sum through $Q$. For $\ell>Q$, a nonzero increment needs at least one other. The sum of the weights at nonzero increments is $O(\ell^{-\alpha})$, so the factor is at most $1+C m^2\ell^{-2\alpha}$ by binomial expansion, using $m\ell^{-\alpha}\ll1$. Their product is bounded absolutely since $m^2Q^{1-2\alpha}\ll1$. The spectral norm of $H$ is at most the $m$th root of this trace, hence at most $\exp(CJ)$. The column bound follows by the Gram matrix and Cauchy–Schwarz. Finally $D^{\alpha-1}\le\exp(-C_0J/8)$, proving (4).

## 3. Prefix approximation by an analytic function

Take $k=\lfloor h^{-1/4}\rfloor$ and let $l,J,D$ be as above. It suffices to treat large $k$ with $K\le l$, since otherwise (1) follows immediately. Put $M=\max_{n\le n_k}|c_n|$. We first need the rough bound $M\ll l^2$.

Take $D_1=\lceil k^4\rceil$. For $n\le n_k$, Cauchy–Schwarz, using the distinct indices $n/a$, gives
$$
 |((I-U_{D_1}W)c)_n|
 \le\sqrt k M \left(\sum_{a>D_1}\frac{\tau(a)^2}{a^2}\right)^{1/2}
 \ll \sqrt k M\,D_1^{-1/4}=o(M).
$$
Here $\sum \tau(a)^2/a^{3/2}<\infty$. On the other hand (3) and $\|F\|_{H^1}\ll K$ give $\max_{n\le n_k}|L_n|\ll K+\sqrt h\, kM$. Therefore
$$
 M\ll l(K+\sqrt h\, kM)+o(M).
$$
Since $l\sqrt h\,k=o(1)$, this gives $M\ll lK\le l^2$.

The analytic function $T(z)=\sum_{d\le D}\mu(d)F(z^d)/d$ has norm
$$
    \|T\|_{H^1}\ll KJ^2.
$$
For every $1\le s\le k$, apply (4) to the truncation of $c$ through $n_s$, which has at most $s$ nonzero entries. All the operators involved are triangular in the index. By (3) and the $\ell^2$ norm bound $1+\log D$ for $U_D$, we have
$$
 \|(T-c)_{1:n_s}\|_2
    \ll l^{-10}\sqrt{s}M + J^2\sqrt h\,sM
    \le l^{-6}\sqrt{s}
 \tag{5}
$$
for all sufficiently large $k$. No estimate depends on the sizes of the indices $n_s$.

## 4. A one-sided test

Use successive blocks of the $k$ nonzero coefficients of $c$, of sizes $1,R,R^2,\ldots$ with $R=\lceil l^8\rceil$, stopping before the first block that would be incomplete. Their number is $\gg (\log k)/J$. For block $j$ of size $R^j$, let
$$
  p_j(z)=R^{-j}\sum_{n\ \mathrm{in\ block}\ j}
          {\rm sign}(c_n) z^n .
$$
Here and below the sums are over nonzero positions. Thus $\|p_j\|_\infty\le1$ and $\|p_j\|_2=R^{-j/2}$. On the circle choose $H_j$ with nonpositive frequencies, real part $|p_j|$, and real constant coefficient, by doubling the strictly negative coefficients of $|p_j|$. Then $\|H_j\|_2\le2R^{-j/2}$. Put
$$
   \Phi_j=p_j\exp\left(-\sum_{i>j}H_i\right),\qquad
   \Phi=\sum_j\Phi_j.
$$
These exponentials have only nonpositive frequencies, by taking radial limits of their bounded anti-analytic extensions. Since $x\le 2(1-e^{-x})$ on $0\le x\le1$, telescoping shows $\|\Phi\|_\infty\le 2$. Moreover
$$
 \|\Phi_j-p_j\|_2\le\sum_{i>j}\|H_i\|_2\ll R^{-(j+1)/2},
$$
by $|e^{-z}-1|\le |z|$ for $\Re z\ge0$. No frequency of $\Phi_j$ exceeds the last index of block $j$.

Pair $T$ with $\Phi_j$ using $\int T\overline{\Phi_j}$. One can first use $T(rz)$ and let $r\uparrow1$, since these pairings use only finitely many nonnegative frequencies. If the last index of the block is $n_s$, then $s\le2R^j$. The main pairing with $p_j$ has real part at least $1-O(l^{-6})$ by (5) and integrality. By analyticity of $T$, the correction costs at most
$$
 \|T_{1:n_s}\|_2\,\|\Phi_j-p_j\|_2
    \ll (M+1)R^{-1/2}=o(1).
$$
Here $T(0)=0$. Summing over blocks and using the supremum norm of $\Phi$ gives
$$
  \frac{\log k}{J}\ll \|T\|_{H^1}\ll KJ^2 .
$$
Thus $\log(1/h)\ll K(1+\log\log(1/h))^3$. To invert, write $x=1+\log(1/h)$. For large $x$, $(1+\log x)^3\le\sqrt x$, so $x\ll K^2$, then $x\ll K(1+\log K)^3$. This proves (1).

The analytic hypothesis matters in the last step. The test can have frequencies arbitrarily far to the left. The coefficient approximation (5) controls a growing prefix on the positive side only, and real-part data can pair against the uncontrolled reflected frequencies.

## 5. A variant using the ordinary boundary logarithm and the angular discrepancy

Write the zeros and poles of the corrected rational function as
$\alpha_j=|\alpha_j|e^{2\pi i x_j}$, with sign $\epsilon_j=1$ for each zero and $-1$ for each pole, including multiplicity. There are no poles off the unit circle. Use probability Haar measure on $\mathbb R/\mathbb Z$, and define $D_0$ as the unique mean-zero periodic function with distributional derivative
$$
 D_0'=\sum_j\epsilon_j(\delta_{x_j}-dt).
$$
This is the centered counting discrepancy of the arguments. Put
$$
  g(t)=\log|P(e^{2\pi it})|-h,\qquad K_0=1+\|g\|_1+\|D_0\|_1 .
$$
Then
$$
   \log(1/h)\ll K_0^2(1+\log K_0)^5.
   \tag{6}
$$
The reason to give this variant separately is that radially moving the roots to the circle costs $O(h)$ in the real-part first norm, but the Hilbert transform of that small error need not have comparably small first norm.

With $r_j=e^{-|\log|\alpha_j||}$, the two normalized analytic logarithms are
$$
 G(z)=\sum_j\epsilon_j\log(1-r_j e^{-2\pi i x_j}z),
 \qquad G_0(z)=\sum_j\epsilon_j\log(1-e^{-2\pi i x_j}z).
$$
The first identity follows by replacing each interior zero in $P$ by its Blaschke denominator and keeping the value at zero fixed. All individual logarithms have square-integrable boundary values by their Taylor series. On the boundary $\Re G=g$. Write $g_0=\Re G_0$. The derivative in $r$ of $\log|1-r e^{2\pi it}|$ is $(1-\mathcal P_r(t))/(2r)$, where the Poisson kernel $\mathcal P_r$ is nonnegative with integral one. Its first norm is at most $1/r$. Integrating and passing to $r=1$ gives
$$
 \|g-g_0\|_1\le\sum_j-\log r_j=2h,
$$
using the unit leading and constant coefficients of the polynomial before cyclotomic corrections. For $n>0$, the $n$th Taylor coefficient of $G_0$ is $-\sum_j\epsilon_j e^{-2\pi i n x_j}/n=-2\pi i\,\widehat D_0(n)$, so $\Im G_0=-\pi D_0$. Thus $\|G_0\|_{H^1}\ll K_0$ by Poisson averaging, while the positive Taylor coefficients of $G-G_0$ are the positive Fourier coefficients of $2(g-g_0)$.

In (2) replace $F$ by $F_0=B-1+S_B G_0$, with norm $\ll K_0$, and retain the extra term $E=S_B(G-G_0)$. Every coefficient of $E$ has modulus $O(h)$. Indeed
$$
 E_n=\sum_{j=0}^{n-1}(1-j/n)B_j\,[z^{n-j}]\,(G-G_0)
$$
is the $n$th Fourier coefficient of $2(g-g_0)$ times the order-$(n-1)$ Fejér mean of $B$, whose supremum norm is at most $e^h$.

Using $K_0\le l$ as before, the proof of $M\ll l^2$ now has only an extra $O(h)$ inside the bound on $\max|L_n|$. Define $T$ using $F_0$ in place of $F$. In (5) replace $T$ on the left by the formal analytic series $T+U_D E$, whose coefficient approximation is unchanged because (3) now holds for $L-F_0-E$. Each coefficient of $U_D E$ has modulus $O(hJ^2)$.

For the test, choose $H_j$ with real part $|p_j|^2$ instead of $|p_j|$, still with nonpositive frequencies and real constant. The same $L^2$ bound holds, and each $H_j$ has absolute coefficient sum at most two because $p_j$ has absolute coefficient sum one. If $b$ is the number of blocks, then
$$
  \|\Phi\|_\infty\le C\sqrt b,\qquad
  \sum_n|\widehat\Phi(n)|\le b\exp(2b).
$$
The first follows from Cauchy–Schwarz and telescoping the sum of $|p_j|^2\exp(-2\sum_{i>j}|p_i|^2)$, and the second from the exponential series. Pairing $T+U_D E$ with this test gives a lower bound $\gg b$ by the same prefix calculation. The $U_D E$ contribution is $O(hJ^2 b e^{2b})=o(1)$, since $b=O((\log k)/J)=o(\log(1/h))$. It follows that
$$
  b\ll K_0 J^2\sqrt b,\qquad \log k\ll K_0^2 J^5.
$$
Inverting as in Section 4 proves (6).
