# A polynomial bound for weighted power sums

[Technical notebook](../notes.md)

This is a consequence of the [stronger compression argument](../geometry/short.md) for the reduced denominator of an integer Taylor series. We display the resulting exponent as $a=12$. The [earlier compression bound](../compression.md) suffices for $a=18$. Suppose a nonzero integer Taylor series $F$ satisfies $BF=T A$ formally for a real number $T>0$ and analytic functions of coefficient $\ell^2$ norms at most one, with $|B(0)|\ge\delta_0>0$. Put $\delta=\delta_0/\sqrt T$. Then $F$ is rational, and if its reduced integer denominator has logarithmic Mahler measure $0<h<1/4$,
$$
 \log(1/h)\le 2a\log(1/\delta)+O(1).
 \tag{1}
$$
Here is the column scaling needed to apply the compression argument with this $\delta$. The first nonzero coefficient of $BF$ has modulus at least $|B(0)|$ by integrality, so $\delta_0\le \min(1,T)$. In the [box proof](../cover.md), take the original integer columns $z^s F,z^s$ with $s$ in the set of size $M$, and mark the first rank-increasing rows as there. Divide the $F$-columns by $T$ before multiplying all series by $B$. The transformed columns are $z^s A,z^s B$. In the full-rank case the selected determinant is multiplied in modulus by $|B(0)|^{2M}T^{-M}\ge \delta^{2M}$, so all energy bounds apply with $\delta$. In the dependent case any selected maximal minor of rank $r<2M$, using $j\le M$ columns from $F$, is multiplied by
$$
 |B(0)|^r T^{-j}\ge (\delta_0/T)^j\delta_0^{r-j}
      \ge (\delta_0/T)^M\delta_0^M=\delta^{2M},
$$
since $r-j\le M$. Each transformed minor is at most one in modulus by Hadamard. Thus the original integer dependence coefficients are bounded by $\delta^{-2M}$, as needed for the earlier reduction.

For the stronger reduction apply the same minor bound on the enlarged box of [the short-coefficient argument](../geometry/short.md). With $M$ now its size and $r\le3M/2$, the covolume there is at most $2^M\delta^{-2M}$. The packing step thus gives a dependence vector of Euclidean length at most $4\sqrt{2M}\delta^{-4}$, and coefficient length at most $8M\delta^{-4}$. Replacing the exponent $-3$ in that argument by $-4$ leaves its estimate $\log(1+\log L)\ll1+\log(1/\delta)$ unchanged. The rest of the stronger compression argument now proves (1), equally for either member of the reduced integer pair.

## 1. Weighted sums with arbitrarily many exterior bases

Suppose
$$
 u_n=\sum_{j=1}^t b_j\alpha_j^n+
             \int_{|z|\le1} z^n\,d\nu(z)\ \in\mathbb Z
 \quad(n\ge0),\qquad
 \sum_{j=1}^t|b_j|+\|\nu\|_{\rm TV}\le K .
$$
Here $\nu$ is a finite complex measure, the bases $\alpha_j$ are distinct with $|\alpha_j|>1$, all $b_j\ne0$, and $t\ge1$. There is no algebraicity hypothesis. Then
$$
 h=\sum_j\log|\alpha_j|,\qquad
 \log(1/h)\le a\log(1+K)+O(1).
 \tag{2}
$$
In particular $h\gg (1+K)^{-a}$, uniformly in $t$.

We first verify a general analytic implication. Let $F$ be meromorphic in the disk, analytic at zero with integer Taylor coefficients. Fix $T\ge1$. Assume a bounded analytic $\mathcal B$ with $|\mathcal B|\le1$ clears the interior poles, and $f=\mathcal B F/T$ satisfies
$$
  \sup_{0<r<1}\int_{\mathbb T}|f(rz)|^{1/2}\,dm(z)\le J ,
$$
where $m$ denotes probability Haar measure. For each $r<1$, set $w(z)=\log^+|f(rz)|$ on the circle. The function
$$
 D_r(x)=\exp\left(-\int_{\mathbb T}\frac{z+x}{z-x}\,w(z)\,dm(z)\right)
$$
has modulus at most one, as does $D_r(x)f(rx)$ by the subharmonic Poisson majorant. Jensen's inequality for the concave logarithm gives
$$
 \int w\,dm\le 2\log(1+J),\qquad D_r(0)\ge(1+J)^{-2}.
$$
Take a locally uniformly convergent subsequence with $r\uparrow1$. The limit $D$ satisfies $|D|\le1$, $|Df|\le1$, $D(0)\ge(1+J)^{-2}$. Thus $B=D\mathcal B$, $A=Df$ meet the analytic requirements of (1) by Parseval, with
$$
  \delta=|\mathcal B(0)|(1+J)^{-2}/\sqrt T.
  \tag{3}
$$
Now write $F=\sum_{n\ge0}u_n x^n$ as
$$
 F(x)=F_{\rm out}(x)+F_{\rm in}(x)
 =\sum_j\frac{b_j}{1-\alpha_j x}
       +\int_{|z|\le1}\frac{d\nu(z)}{1-zx}.
$$
Its poles in the disk are exactly $1/\alpha_j$, all simple. Take for $\mathcal B$ the finite Blaschke product with these zeros, so $|\mathcal B(0)|=e^{-h}$.

For a positive measure $\sigma$ in the closed disk the Cauchy transform $H(x)=\int(1-zx)^{-1}\,d\sigma(z)$ has positive real part for $|x|<1$ unless identically zero. Since $|H|^{1/2}\le\sqrt2\,\Re\sqrt H$ for the principal root, the mean value property gives
$$
 \int_{\mathbb T}|H(rz)|^{1/2}\,dm(z)\le\sqrt{2\|\sigma\|}.
$$
Split the real and imaginary parts of $\nu$ into positive and negative parts. Apply the estimate to each of the four positive measures, using $|a+b|^{1/2}\le |a|^{1/2}+|b|^{1/2}$, to bound the radial means of $|\mathcal B F_{\rm in}|^{1/2}$ by $4\sqrt{2K}$.

For $F_{\rm out}$, on $|x|=1$ one has
$$
 \frac1{1-\alpha_j x}
     =1-\overline{\frac1{1-x/\overline{\alpha_j}}}.
$$
The same estimate applies at $r=1$ to the positive components of the finite measure with weights $\overline{b_j}$ at $1/\overline{\alpha_j}$, since its support is strictly inside the disk. Thus the mean of $|\mathcal B F_{\rm out}|^{1/2}$ on the circle is at most $\sqrt K+4\sqrt{2K}$. The product is analytic through the closed disk, so subharmonicity gives the same bound at every smaller radius. Take $T=1+K$ to obtain $J\ll1$ in (3). For $h<1/4$ this gives $\delta\gg(1+K)^{-1/2}$. The case $h\ge1/4$ in (2) is immediate.

Finally the reduced denominator has constant coefficient one up to sign. Indeed by rationality the shifts of the integer sequence span a finite-dimensional rational vector space. Finitely many evaluation coordinates embed the space in $\mathbb Q^d$, so the integral span of the shifts is a subgroup of $\mathbb Z^d$, hence free and finitely generated. In a lattice basis shift has an integer matrix $T$. By geometric series $F$ is a quotient with integer numerator and denominator $\det(I-xT)$. Gauss's lemma implies that its reduced integer denominator has constant coefficient $\pm1$. Jensen's formula now identifies its logarithmic measure with $h$, proving (2) from (1).

Two variants follow directly.

* If the sum of the weights and the sum of the exterior log radii are both finite, countably many distinct exterior bases are impossible. The sum defining $F_{\rm out}$ converges locally uniformly away from its listed poles, since only finitely many $|\alpha_j|$ exceed $1+\epsilon$ for any $\epsilon>0$. The Blaschke product with factors positive at zero converges locally uniformly since $\sum_j(1-|\alpha_j|^{-1})<\infty$. For completeness each normalized factor with zero $re^{i\theta}$ is $(r-e^{-i\theta}x)/(1-r e^{-i\theta}x)$, differing from one by at most $(1-r)(1+|x|)/(1-|x|)$. The preceding estimates for finite partial sums and products pass to the limit by Fatou on each circle, ignoring finitely many points on it. Equation (3) and rationality force only finitely many poles.
* If the displayed sums before imposing integrality differ from integers by a sequence with $\ell^2$ norm at most $E$, (2) holds with $K+E$ in place of $K$. Indeed any such error sequence $e_n$ is represented by the moments of $\sum_{n\ge0} e_n z^{-n}\,dm(z)$ on the circle, with total variation at most $E$ by Parseval and Cauchy–Schwarz.

## 2. A consequence for integral weights with cyclotomic padding

Let $P\in\mathbb Z[X]$ be monic, squarefree, of degree $d$, with nonzero constant coefficient, and $h_P=\log M(P)>0$. Any number of distinct additional cyclotomic factors are allowed. For $Q\in\mathbb Z[X]$, suppose $Q(\alpha)\ne0$ at some exterior root of $P$. Then
$$
 W(P,Q)=\sum_{P(\alpha)=0}
         \left|\frac{Q(\alpha)}{P'(\alpha)}\right|
 \qquad\text{satisfies}\qquad
 \log(1/h_P)\le a\log(1+W(P,Q))+O(1).
$$
To see this, reduce $Q$ modulo the monic $P$ to degree less than $d$. Partial fractions give
$$
 \sum_{P(\alpha)=0}\frac{Q(\alpha)}{P'(\alpha)}\frac1{1-\alpha x}
   =\frac{x^{d-1}Q(1/x)}{x^d P(1/x)} .
$$
The right hand side is an integer Taylor series. Apply (2), using the fact that omitted roots only decrease the sum of positive log radii. Thus every such weight has $1+W(P,Q)\gg h_P^{-1/a}$.

This applies to arbitrarily many interior and exterior roots. In the case of one real exterior root, the [oscillatory test](effective-gap.md) also gives an explicit exponential estimate with elementary constants. The present argument gives polynomial dependence with unspecified absolute constants. Neither supplies a bound for the smallest such weight independent of $P$.


## 3. A relative integral with arbitrary centering

Write $m$ for logarithmic Mahler measure. For any coprime $P,Q\in\mathbb Z[X]$ with $P(0)=\pm1$, put $F=Q/P$. If $h$ is either $m(P)$ or $m(Q)$ and $0<h<1/4$, then
$$
 \log(1/h)\le a\left(
  m(P)+m(Q)+\inf_{c\in\mathbb R}
  \int_{\mathbb T}\left|\log|Q/P|-c\right|\,dm_{\mathbb T}
 \right)+O(1).
$$
Here $dm_{\mathbb T}$ denotes probability Haar measure. To prove this take $T=e^c$, clear the poles of $F$ in the disk by a Blaschke product of constant modulus $e^{-m(P)}$ at zero, and apply the [outer majorant](../bounds/sparse-ratio.md) to the resulting analytic function divided by $T$. This gives
$$
 \delta_0=\exp\left(-m(P)-\int_{\mathbb T}
                  (\log|Q/P|-c)^+\,dm_{\mathbb T}\right).
$$
Substitute in (1), use $2x^+=|x|+x$ and minimize over $c$. Any median realizes the infimum. This reduces to the estimates for the ordinary boundary logarithm when the other member is cyclotomic.
