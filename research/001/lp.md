# Boundary moments between the first and second powers

[Technical notebook](notes.md) · [Variance estimate](variance.md) · [Finite Fourier lemma](bounds/hardy.md)

Let $P,Q$ be coprime nonzero integer polynomials with $|P(0)|=|Q(0)|=1$. Put
$$
h=\log M(P)+\log M(Q),\qquad R=P/Q,\qquad
g=\log|R|-\int_{\mathbb T}\log|R|.
$$
Integrate using probability Haar measure. When $Q=1$ the following estimate includes the polynomial case and allows arbitrary cyclotomic products and quotients, after reducing the fraction. It also measures how far apart the log moduli of two different low-measure polynomials must be if their noncyclotomic parts differ.

**Claim.** For $0<h<1/4$, $1<p\le2$, $q=p/(p-1)$,
$$
\|g\|_p\gg q^{-2}h^{-1/q}.
\tag{1}
$$
The implied constant is absolute. For the full complex boundary logarithm $G$ defined below the estimate is $\|G\|_{H^p}\gg q^{-1}h^{-1/q}$. In particular for each fixed $p$ in this range, $\int |g|^p\gg_p h^{1-p}$. For $p=2$ and $Q=1$ a version with explicit constants is given [here](variance.md). As $p$ decreases to one, (1) loses strength. A separate [compression argument](compression.md) covers the first absolute moment for polynomials.

The [truncated second moment](bounds/truncated.md) removes the dependence of the constant on $p$. It uses the prefix equation proved below.

## 1. Analytic normalization

Choose signs so $P(0)=Q(0)=1$. Let $B_+, B_-$ be the finite Blaschke products of the interior zeros of $P,Q$ respectively, normalized to be one at the origin as in [the moment argument](moments.md). Let $B=B_+B_-$. We have
$$
\|B\|_\infty=e^h,\qquad \|B-1\|_2^2=e^{2h}-1 .
$$
For $B_+,B_-$ individually the same formulas apply with their respective logarithmic measures. Use formal series at zero to put
$$
L=\log R,\qquad E=\log B_+-\log B_-,\qquad G=L-E.
$$
The Taylor coefficients of $R$ are integers. The function $G$ is analytic in the disk and $\Re G$ is the Poisson extension of $g$. This follows by cancellation of the interior zeros and expansion of the remaining linear factors, including circle factors by radial limits. Thus $\|\Re G\|_{H^p}\le\|g\|_p$, with the norm understood as the supremum of the circle norms at radii below one. Since $P,Q$ are coprime and $h>0$, there is an interior zero or pole of $R$. In particular $L$ cannot have square-summable coefficients, since its exponential would then extend as a nonvanishing analytic function throughout the disk.

We recall the elementary bound $\|G\|_{H^p}\ll q\|g\|_p$. For $1<p\le2$ the function
$$
U(x+iy)=\Re (|x|+iy)^p
$$
is subharmonic. It is harmonic on the two open half-planes and the jump of its $x$ derivative across the imaginary axis is nonnegative, since it is $2p\Re(iy)^{p-1}$. The function and its gradient on either side are bounded near the origin. Put $c=-\cos(p\pi/2)\ge p-1$. Integrating the derivative from the imaginary axis gives
$$
U(x+iy)\le -c|y|^p+2|x|(|x|+|y|)^{p-1}.
$$
On every circle the mean of $U(G)$ is at least zero, since $G(0)=0$. Hölder gives the desired bound by considering separately whether the $p$-norm of $\Im G$ exceeds that of $\Re G$.

## 2. A prefix equation

Let $S_A F$ denote the primitive of $AF'$ vanishing at zero. From $B E'=B_+'B_--B_-'B_+$ we obtain
$$
L=S_B G + D - S_{B-1}L,\qquad
D_n=\sum_{j=0}^n\frac{2j-n}{n}(B_+)_j(B_-)_{n-j}\quad(n\ge1)
\tag{2}
$$
where subscripts denote Taylor coefficients. We have
$$
\|S_B G\|_{H^p}\ll\|G\|_{H^p}
$$
uniformly. Indeed let $F=S_B G$, $u=|G|^2+|F|^2+\varepsilon$, $v=|G|^2+\varepsilon$ for $\varepsilon>0$. Direct differentiation and $p/2\le1$ give
$$
\Delta u^{p/2}\le 2p u^{p/2-1}(|G'|^2+|F'|^2)
\le 2p(1+e^{2h}) v^{p/2-1}|G'|^2,\qquad
\Delta v^{p/2}\ge p^2 v^{p/2-1}|G'|^2 .
$$
Apply the mean inequality to the subharmonic function $(2/p)(1+e^{2h})v^{p/2}-u^{p/2}$ at the origin, then take $\varepsilon\downarrow0$.

For a prefix through $N$ put $M^2=\sum_{n\le N}|L_n|^2$, $M_-^2=\sum_{n<N}|L_n|^2$. The [residue-class Hilbert estimate](variance.md) gives, uniformly in $i\ge1$,
$$
\sum_{d\le N/i}\frac{|D_{id}|+|(S_{B-1}L)_{id}|}d\ll \sqrt h(1+M_-).
\tag{3}
$$
For the two endpoint terms in $D_n$ use Cauchy–Schwarz with $\sum d^{-2}=\pi^2/6$. For the interior terms use the Hilbert matrix on paired residue classes with the positive-index coefficient sequences of $B_+$ and $B_-$, giving at most $\pi\|B_+-1\|_2\|B_--1\|_2\ll h$. For the last term the positive indices are those of $B-1$ and the strict prefix of $L$, giving at most $\pi\|B-1\|_2 M_-$. This proves (3).

## 3. Crossing a fixed threshold

Use the integer estimate (3) of [the variance argument](variance.md), with $R$ in place of its polynomial, and apply (3) above. Pair (2) against $L^{[N]}=\sum_{n\le N} L_n z^n$ to get
$$
M^2\le \|S_B G\|_{H^p}\|L^{[N]}\|_{L^q}+C M^2 \sqrt h(1+M_-).
\tag{4}
$$
The pairing in the first term uses Hölder on circles of radius tending to one, with only finitely many Fourier coefficients needed. The [finite Fourier lemma](bounds/hardy.md) bounds $\|L^{[N]}\|_{L^q}\ll q M^{2-2/q}$.

For $h$ below a small absolute constant take the first $N$ with $M\ge c_0 h^{-1/2}$, where $c_0>0$ is fixed sufficiently small. Since $M_-<c_0 h^{-1/2}$ the final term of (4) is at most $M^2/2$. Rearrangement gives $\|G\|_{H^p}\gg q^{-1}M^{2/q}\gg q^{-1}h^{-1/q}$ as desired.

For the remaining range choose the first $n$ with $L_n\ne0$. It is a nonzero integer by the Taylor series of $R$, and $(S_{B-1}L)_n=0$. Each endpoint in $D_n$ has modulus at most $2\sinh h_\pm$ respectively, with $h_+=\log M(P)$ and $h_-=\log M(Q)$. Indeed divide the corresponding Blaschke product by its sup norm, average over rotations by $n$th roots of unity and view the result as a disk map in $z^n$. Schwarz–Pick at the origin gives this bound after scaling back. The remaining terms have total modulus at most $\|B_+-1\|_2\|B_--1\|_2$ by Cauchy–Schwarz. Therefore
$$
|D_n|\le 2\sinh h + (e^{2h}-1)/2 < 0.84,
$$
where we used $(e^{2h_+}-1)+(e^{2h_-}-1)\le e^{2h}-1$. Equation (2) forces $\|S_B G\|_{H^p}\ge0.16$. Since $h$ is now bounded below by an absolute positive constant, this proves the remaining cases. The estimate for the real boundary norm follows from Section 1.
