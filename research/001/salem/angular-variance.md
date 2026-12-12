# Stability of the moment obstruction and angular counting

[Technical notebook](../notes.md)

This supplements the [variance inequality](../variance.md) and [boundary moment estimate](../lp.md). It permits replacing the real logarithm by another function with a controlled first-norm error. In particular it applies to the discrepancy of the projected arguments with no restriction on the number of roots off the circle.

Let $P,Q$ be coprime nonzero integer polynomials with $P(0)=Q(0)=1$, let $R=P/Q$, and set
$$
 h_+=\log M(P),\quad h_-=\log M(Q),\quad h=h_++h_->0,\qquad
 g=\log |R|-h_++h_-.
$$
Write $dm$ for probability Haar measure. For every real mean-zero $u\in L^p$, $1<p\le2$, put $t=\|g-u\|_1/2$, $H=h+2t$, and $q=p/(p-1)$. Define $b(x)=\sqrt{e^{2x}-1}$.

**Claim.** For $H<1/4$ one has
$$
  \|u\|_p\gg q^{-2} H^{-1/q}
  \tag{1}
$$
with absolute implied constant. With $u\in L^2$ one has the explicit estimate
$$
 \pi \left(
 \frac{b(h_++t)+b(h_-+t)}{\sqrt6}
 + b(h_++t)b(h_-+t)+b(H)\sqrt2\,\|u\|_2
 \right)\ge\tfrac12 .
 \tag{2}
$$
In fact (2) holds without an upper restriction on $H$.

## 1. Analytic factors

For real mean-zero $w\in L^1$, put
$$
  G_w(z)=\int_{\mathbb T}\frac{\zeta+z}{\zeta-z}w(\zeta)\,dm(\zeta).
$$
Its real part is the Poisson extension of $w$, and $G_w(0)=0$. As in the moment argument let $B_\pm$ be the respective Blaschke factors for $P,Q$, normalized at zero to one. The formal logarithm $L=\log R$ satisfies $L=G_g+\log B_+-\log B_-$. Put $v=g-u$, and $v^\pm=\max(\pm v,0)$, both of mean $t$. The functions
$$
  C_\pm=\exp G_{t-v^\pm}
$$
are bounded by $e^t$, have value one at zero, and have no zeros in the disk. Since $G_v=\log C_--\log C_+$, we obtain
$$
 L=G_u+E,\qquad E=\log A_+-\log A_-,
 \quad A_+=B_+C_-,\quad A_-=B_-C_+ .
$$
Thus $A_\pm(0)=1$, $\|A_\pm\|_\infty\le e^{h_\pm+t}$, and $A=A_+A_-$ satisfies $\|A\|_\infty\le e^H$. In particular $\|A_\pm-1\|_2\le b(h_\pm+t)$ and $\|A-1\|_2\le b(H)$ in coefficient norm. There is still an interior zero or pole of $A_+/A_-$, since $P,Q$ are coprime and $h>0$. Hence neither $E$ nor $L$ is square summable, since exponentiating an analytic logarithm throughout the disk would preclude that zero or pole.

The [$L^p$ proof](../lp.md) now applies unchanged with $A_\pm,A,G_u$ in place of $B_\pm,B,G$, and $h_\pm+t,H$ as bounds on their log norms. For clarity all its uses of the factors are the identities
$$
 A E'=A_+'A_--A_-'A_+,\qquad A(0)=A_\pm(0)=1,
$$
the displayed norm bounds, and the Schwarz–Pick coefficient bound $2\sinh(h_\pm+t)$ derived solely from $\|A_\pm\|_\infty$ and their values at zero. The integer prefix coefficients still come from $R$. This proves (1).

For (2), put $N$ equal to the first index where the prefix norm of $E$ exceeds $\|G_u\|_2=\sqrt2\,\|u\|_2$. Put $D_n=[z^n]\int_0^z A E'$, so
$$
 E_n=D_n-\sum_{j=1}^{n-1}\frac jn E_j A_{n-j},\qquad
 D_n=\sum_{j=0}^n\frac{2j-n}{n}(A_+)_j(A_-)_{n-j}.
$$
For every $i\ge1$ the sum of $|E_{id}|/d$ over $1\le d\le N/i$ is bounded by the left side of (2). The two endpoints in $D_n$ cost the term with $\sqrt6$ by Cauchy–Schwarz. The interior terms and the strict prefix convolution cost the next two terms by the [residue-class Hilbert bound](../variance.md), using only $\sum_{j<N}|E_j|^2\le 2\|u\|_2^2$. The same crossing identity and integer estimate as in the variance argument give (2).

## 2. Angular discrepancy

Write the zeros and poles of $R$ as $\alpha_j=|\alpha_j|e^{2\pi i x_j}$, counting multiplicity with signs $\epsilon_j=1,-1$, and define the real mean-zero function $D$ by its distributional derivative
$$
   D'=\sum_j\epsilon_j(\delta_{x_j}-dx).
$$
Let $g_0$ be the centered real logarithm after radially projecting all these points to the circle. As in the [angular criterion](angular-gap.md),
$$
 \|g-g_0\|_1\le 2h,\qquad
 \Im G_{g_0}=-\pi D,\qquad \|g_0\|_2=\pi\|D\|_2 .
$$
Indeed replacing a single radius $r_j=e^{-|\log|\alpha_j||}$ by one costs at most $-\log r_j$ in first norm, by integrating the radial derivative of $\log|1-r e^{2\pi ix}|$, whose first norm is at most $1/r$. The sum of these costs is $2h$ by the unit constant coefficients. The imaginary part identity follows since for $n>0$,
$[z^n]G_{g_0}=-\sum_j\epsilon_j e^{-2\pi i n x_j}/n=-2\pi i\widehat D(n)$.

In fact the factors of Section 1 can here be chosen with better constants. For $P$ alone put
$$
 C_P(z)=\prod_{\alpha_j\ {\rm zero\ of}\ P}
          \frac{1-e^{-2\pi i x_j}z}{1-r_j e^{-2\pi i x_j}z}.
$$
This is zero-free in the disk, normalized at zero, with $\|C_P\|_\infty\le e^{h_+}$. The bound follows from $|1-r z|^2-r|1-z|^2=(1-r)(1-r|z|^2)\ge0$. Define $C_Q$ analogously. Then
$$
 L=G_{g_0}+\log(B_+ C_Q)-\log(B_- C_P).
$$
Both factors have modulus at most $e^h$, so use $h,h,2h$ for the three bounds in Section 1. In the $L^p$ proof, apply the subharmonic estimate to $iG_{g_0}$ to bound the analytic norm by $O(q\|D\|_p)$ directly. This proves
$$
 \|D\|_p\gg q^{-2} h^{-1/q}\quad(0<h<1/8),
 \qquad
 \pi\left(\frac{2b(h)}{\sqrt6}+b(h)^2+
          \sqrt2\pi b(2h)\|D\|_2\right)\ge\tfrac12 .
$$
In particular $h\gg 1/(1+\|D\|_2^2)$. The same argument applies to intermediate radial projections for the corresponding real logarithm, since $\rho|1-rz|^2-r|1-\rho z|^2=(\rho-r)(1-r\rho|z|^2)\ge0$ for $r\le\rho\le1$. Arbitrary cyclotomic products and quotients can be included by first adding them to $R$ and reducing it.


## 3. Uniform bounds including the first moment

The [truncated second-moment proof](../bounds/truncated.md) strengthens these estimates. Under the assumptions of Section 1 with $u\in L^1$ and $H<1/4$, for each real $\theta$ such that $f=\Re(e^{i\theta}G_u)$ is given by an integrable boundary function with that Poisson extension,
$$
 \int |f|\min(1,H |f|)\,dm\gg1,\qquad
 \int |f|^p\,dm\gg H^{1-p}\qquad(1\le p\le2)
$$
with absolute constants. In particular take $\theta=0$ for $f=u$. For the projected argument discrepancy of Section 2, the same estimates hold with $H=2h<1/4$ and $f=\pi D$, by taking $\theta=\pi/2$. Thus $\int |D|^p\,dm\gg h^{1-p}$ uniformly in $p$, improving the $q$-dependence above.

To check the transfer, in the finite prefix equation of the truncated proof replace its functions $B_\pm,B$ by $A_\pm,A$ above. The estimates on these functions and their $L^2$ deviations from one are exactly the upper bounds used there. The formal series $L$ and its integer Euler exponents are unchanged. The coefficient crossing uses the strict prefix and the finite Fourier lemma on $L$, without reference to $u$. In the input to the smoothed operator and the finite adjoint polynomial use $G_u=e^{-i\theta}G_f$, since both analytic functions vanish at zero and the prescribed real part has the given Poisson extension. The constant phase does not change any norm or absolute pairing. This proves $\|a\|_1+\sqrt H\|b\|_2\gg1$ for every decomposition $f=a+b$. Taking $a=f\mathbf 1_{\{|f|>1/H\}}$, $b=f-a$, proves the first displayed inequality since its integral is $\|a\|_1+H\|b\|_2^2$. The second follows from $\min(1,x)\le x^{p-1}$ for $x>0$.
