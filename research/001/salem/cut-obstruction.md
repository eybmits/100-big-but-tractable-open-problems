# Why different cuts alone cannot settle the Salem case of the square-root argument

[Technical notebook](../notes.md)

Let $\lambda=e^h>1$ be a Salem number of degree $d$, with conjugates $\alpha_1,\ldots,\alpha_d$. Let $A$ be any nonempty finite subset of $\mathbb Z_{>0}\times\{-1,1\}$ and $Z$ any finite Galois-stable set of roots of unity. Neither set has a size bound and both may depend on $\lambda$. Write $L=\max_{(a,s)\in A}a$ and put
$$
 R_A(z)=\prod_{(a,s)\in A}\prod_{j=1}^d(1-s\alpha_j^a/z)
                 \prod_{\zeta\in Z}(1-\zeta/z).
$$
Call a compact $K\subset\mathbb C$ admissible if its complement on the sphere is connected and the germ $\sqrt{R_A}$ at infinity continues single-valuedly and meromorphically on that complement.

**Proposition.** Uniformly for $0<h\le1$ and sufficiently large $d$, every admissible $K$ satisfies
$$
   \log\operatorname{cap}K\ \gg\ h^2.
$$
The implied constant and degree threshold are absolute. There is also an admissible $K$ satisfying $\log\operatorname{cap}K\le L^2 h^2/2$. For bounded powers this fixes the order of the excess over one even if the cuts need not meet at the origin or form one connected set.

The standard square-root series uses powers $2,4$ with positive signs and $Z=\varnothing$ in [Dimitrov's application of Bertrandias's theorem](https://arxiv.org/pdf/1912.12545). The proposition says that altering the cuts for this germ, or for the displayed family with arbitrary powers and cyclotomic padding, cannot make its capacity criterion exclude hypothetical Salem numbers tending to one. The argument does not assume the existence of such numbers. The integrality of other choices is immaterial to this geometric conclusion. Even multiplicities can first be deleted because they supply rational factors. Inverse powers can be rewritten as positive powers because the Salem conjugates are closed under inversion.

We use only the very weak asymptotic consequence
$$
  h\ge d^{-1/4}
$$
for all sufficiently large $d$ from [Voutier's lower bound](https://arxiv.org/abs/1211.3110), since the logarithmic Mahler measure of a Salem number is $h$.

## 1. Required pieces of the compact set

All the points $s\alpha_j^a$ are distinct. Within one power a collision of two conjugates would give a quotient that is a root of unity. Applying a Galois automorphism sending one of these conjugates to $\lambda$ would give a second conjugate of modulus $\lambda$, impossible. Across different powers a collision contradicts equality of the absolute logarithmic heights, which are $ah/d$. These points and the members of $Z$ are simple branch points. If the pole of $R_A$ at zero has odd order, zero is an additional branch point.

Every branch point belongs to $K$ and its connected component contains at least one other branch point. Here are details accounting for possible disconnected or irregular cuts. Partition $K$ into classes connected by chains of steps shorter than $\epsilon>0$. These classes are relatively open and closed, with finitely many classes by compactness. As $\epsilon\downarrow0$ along a decreasing sequence, the nested classes containing a fixed point intersect in its connected component. Indeed the intersection contains the component, and if the intersection were separated into two compact pieces at positive distance, all sufficiently late classes would be confined to disjoint small neighborhoods of those pieces. This contradicts chain connectivity. If one component held a single branch point, a clopen class containing that point would separate it from all the others. Surround this class by a finite union of small closed grid squares with boundary in the complement of $K$, excluding the other classes. One can take all squares meeting the class and a layer of neighbors at mesh much smaller than the positive distance to the other classes. The oriented boundary decomposes into closed polygonal walks avoiding the zeros and pole of $R_A$, moving the grid if necessary. The total winding of $R_A$ along these walks is odd by the argument principle. A single-valued meromorphic square root makes each winding even, a contradiction.

Write $I(\mu,\nu)=\iint-\log|z-w|\,d\mu(z)d\nu(w)$ and $I(\mu)=I(\mu,\mu)$. If a point $w$ of $K$ belongs to a component reaching distance $b>0$ from it, there is a probability measure $\sigma$ supported on $K\cap\overline B(w,b)$ with
$$
  I(\sigma)\le \log(1/b)+3/2 .
$$
Indeed the distance map from that compact intersection onto $[0,b]$ is surjective by connectedness of the original component. Lift the uniform interval measure by lifting discrete Riemann sums and taking a weak limit. Then $|z-z'|\ge \big||z-w|-|z'-w|\big|$ bounds its energy by the uniform interval energy.

Choose $(L,s_*)\in A$, and set $w_*=s_*e^{Lh}$. The distance from $w_*$ to any other branch point is at least $e^{Lh}(1-e^{-h})$, since a point of equal modulus would be its negative and all smaller moduli are at most $e^{(L-1)h}$. If $e^{Lh}(1-e^{-h})\ge e^2$, the preceding measure estimate with $b=e^2$ gives $\log\operatorname{cap}K\ge1/2$ by the energy characterization of capacity. We may therefore assume
$$
  Lh\le\log(2e^2/h)=O(\log d).
$$
## 2. A reference measure on the unit branch points

Write $m=|A|(d-2)+|Z|$, and enumerate the branch points on the unit circle as $z_1,\ldots,z_m$. All other nonzero branch points are $s e^{\pm ah}$, $(a,s)\in A$. Put $r_{ij}=|z_i-z_j|$ and $t=1-1/d$. The monic polynomial having exactly these branch points as simple roots is integral by Galois stability and algebraic integrality. Its discriminant is a nonzero integer. Therefore
$$
  \sum_{i\ne j}-\log r_{ij}\ll m^2(\log d)/d,
$$
because at most $2|A|+1=O(m/d)$ points are off the unit circle, and removing the $O(m^2/d)$ ordered pairs involving those points deletes terms each bounded below by $-\log(2e^{Lh})\ge-O(\log d)$. For $i\ne j$ put $s_{ij}=|1-t z_i\overline z_j|$. Since $s_{ij}^2=(1-t)^2+t r_{ij}^2$, we have $\log(s_{ij}/r_{ij})\ge -O(1/d)$. Also
$$
 \mathcal E=\sum_{n\ge1}\frac{t^n}n\left|\sum_i z_i^n\right|^2
  =m\log d-\sum_{i\ne j}\log s_{ij}.
$$
It follows from $\mathcal E\ge0$, the discriminant bound, and $s_{ij}\ge 1/d$ that
$$
  \mathcal E\ll m^2(\log d)/d,\qquad
  \sum_{i\ne j}\log^+\frac1{d r_{ij}}
   \le \sum_{i\ne j}\log^+\frac{s_{ij}}{r_{ij}}\ll m^2(\log d)/d .
 \tag{1}
$$
For the last estimate, the sum of the signed logarithms is at most $m\log d+O(m^2(\log d)/d)$, and their total negative part is $O(m^2/d)$.

For each $i$, let $b_i=d^{-2}$ times the minimum of one and all distances from $z_i$ to other branch points. The nonunit points have distances at least $1-e^{-h}\gg h$, so (1) gives
$$
  \sum_i\log(1/b_i)\ll m^2(\log d)/d .
$$
Use Section 1 to choose local measures $\mu_i$ centered at $z_i$ of radii $b_i$ and put $\mu=m^{-1}\sum_i\mu_i$. For distinct indices the energy $I(\mu_i,\mu_j)$ differs from $-\log r_{ij}$ by $O(d^{-2})$, since the sum of the radii is at most $2r_{ij}/d^2$. The discriminant bound and the diagonal estimates now yield
$$
  I(\mu)\ll(\log d)/d .
 \tag{2}
$$
We give two consequences of (1). Write $\Delta=(\log d)/\sqrt d=o(h)$.

* For $|w|\ge1+h/2$,
$$
 I(\mu,\delta_w)=-\log|w|+O(\Delta).
 \tag{3}
$$
Indeed, replacing the local measures by their centers costs $O(d^{-2}/h)$. Expanding $-\log|w-z_i|$ around infinity and using Cauchy–Schwarz bounds the remaining error by
$$
  \frac{\sqrt{\mathcal E}}{m}
  \left(\sum_{n\ge1}\frac{1}{n(t|w|^2)^n}\right)^{1/2}\ll\Delta .
$$
At a unit center we instead have $I(\mu,\mu_j)\ge-O(\Delta)$. For this use
$$
 -\log r_{ij}\ge-\log s_{ij}+\tfrac12\log t
$$
off the diagonal. The complete smoothed sum $m^{-1}\sum_i -\log|1-t z_i\bar z_j|$ is bounded in absolute value by $\sqrt{\mathcal E\log d}/m$ by the same Cauchy–Schwarz argument. Removing its diagonal costs $(\log d)/m$, and the actual diagonal $I(\mu_j)$ is nonnegative because its support has diameter less than one.

* The proportion of centers in any arc differs from its normalized length by $O(\Delta)$. To see this, convolve the indicator of an arc with the Poisson kernel of parameter $t$. The nonconstant Fourier coefficients of the indicator have modulus at most $1/(\pi|n|)$. The discrepancy for its convolution is therefore $O(\sqrt{\mathcal E\log d}/m)$. Enlarging the original arc at both ends by $d^{-1/2}$ radians makes that convolution at least $1-O(d^{-1/2})$ on the original arc, by the Poisson kernel tail bound $O((1-t)\sqrt d)$. The latter follows from $\mathcal P_t(\theta)\ll (1-t)/\theta^2$ for $0<|\theta|\le\pi$. This gives the desired upper bound, and the complementary arc gives the lower bound.

## 3. Moving a small amount of mass toward the outer branch point

Use the outer point $w_*$ selected in Section 1. Take the measure $\eta$ there with radius $h/2$, which is allowed since the distance to every other branch point is at least $e^{Lh}(1-e^{-h})\ge h$. On its support $|w|\ge e^{Lh}-h/2\ge e^{Lh/2}$. Thus
$$
 I(\eta)\le\log(1/h)+O(1),\qquad I(\mu,\eta)\le-c Lh
$$
for an absolute $c>0$ and all sufficiently large $d$, by (3).

To cancel the $\log(1/h)$ cost in the self-interaction, take $J=\{j:|\arg(s_*z_j)|\le h\}$ and $\sigma=|J|^{-1}\sum_{j\in J}\mu_j$. The arc estimate gives $|J|\asymp mh$, so
$$
 I(\mu,\sigma)\ge -O(\Delta),\qquad
 I(\eta,\sigma)\ge\log(1/h)-O(L).
$$
The second inequality uses that the distance between any two points in the indicated supports is at most $e^{Lh}-1+3h\le4Lh e^{Lh}$, and $1+\log L+Lh=O(L)$.

We also have $I(\sigma)\le\log(1/h)+O(1)$. Here are details. In the off-diagonal terms of the energy it suffices to bound the average over $i,j\in J$ of $\log^+(h/r_{ij})$. The portion below distance $1/d$, beyond the clipped logarithm, costs $O(m^2\log d/(d|J|^2))=o(1)$ by (1). For each $j$ the sum of the clipped logarithms is at most
$$
 \int_{1/d}^{h}\#\{i: |z_i-z_j|<s\}\,\frac{ds}{s}
 \ll m(h+\Delta\log d)\ll mh
$$
by the arc estimate and $h\ge d^{-1/4}$. The total diagonal contribution from the $\mu_i$ is also $O(m^2\log d/(d|J|^2))=o(1)$. These estimates prove the asserted upper bound.

Thus $\xi=\eta-\sigma$ has $I(\xi)\le O(L)$ and $I(\mu,\xi)\le-c Lh/2$. For sufficiently small fixed $\epsilon>0$ chosen absolutely, the measure $\mu+\epsilon h\xi$ is a probability measure on $K$, since $|J|/m\gg h$. By (2),
$$
 I(\mu+\epsilon h\xi)
 \le O((\log d)/d)-c\epsilon Lh^2+O(\epsilon^2 Lh^2)
 \le -c_1 h^2
$$
with $c_1>0$ for sufficiently large $d$. The energy characterization of logarithmic capacity gives $\log\operatorname{cap}K\ge c_1 h^2$.

For the upper bound take the closed unit disk with the two radial segments from $\pm1$ to $\pm e^{Lh}$ adjoined. This admits the desired continuation. By the subadditivity comparison and the Joukowsky calculation in [the slit estimate](../geometry/slits.md), its capacity has logarithm at most $4\log\cosh(Lh/2)\le L^2 h^2/2$. This proves both bounds.


## 4. Arbitrary torsion twists, including twists correlated with the conjugates

Here is a wider version. The branch points can be *any* finite Galois-stable subset of
$$
  \{0\}\ \cup\ \mu_\infty\ \cup\
       \{\zeta\alpha_j^a : 1\le j\le d,\ a\in\mathbb Z_{>0},\ \zeta\in\mu_\infty\}
$$
including at least one of the last kind. Here $\mu_\infty$ denotes the group of roots of unity. We allow any radical of a rational function having precisely these branch points and unbranched at infinity. For every admissible cut we have
$$
   \log\operatorname{cap}K\ \gg\ \frac{h^2}{\log d}
$$
uniformly as above. If the set of torsion twists at the *largest exterior radius* is itself Galois-stable over $\mathbb Q$, the stronger lower bound $\gg h^2$ holds. This includes taking full torsion orbits independently of each conjugate at each power.

The component argument of Section 1 still applies. For an $n$th root, the winding sum from a single branch point is nonzero modulo $n$, contradicting the existence of the single-valued continuation. The logarithmic height and Galois arguments in Section 1 show that the expression $\zeta\alpha_j^a$ is unique, and the number $k_a$ of twists at each exponent $a$ is independent of $j$ by Galois transitivity. Thus $m$, the number of unit branch points, is at least $(d-2)\sum_a k_a$, and the number of remaining points is $O(m/d)$.

Write $L$ for the largest exponent present, $x=Lh$, and $k=k_L$. The points of maximum modulus are $e^x \zeta_1,\ldots,e^x\zeta_k$ for distinct roots of unity $\zeta_i$. Their set of twists is stable under every automorphism fixing $\lambda$. If the order of $\zeta_i$ is $q_i$, then
$$
 \varphi(q_i)\le dk,\qquad q_i\le 2d^2 k^2.
$$
Indeed the degree over $\mathbb Q(\lambda)$ is at most $k$, and $\varphi(q)\ge\sqrt{q/2}$ follows prime power by prime power. Thus any two different twists have chord distance at least $c(dk)^{-4}$, using the denominator of their difference of angles in turns.

Put $u_{ij}=|\zeta_i-\zeta_j|$ and let
$$
 b_i'=\tfrac14\min\left(1-e^{-h},\ \min_{j\ne i}u_{ij}\right),
$$
omitting the inner minimum for $k=1$. Every other branch point is at least $4e^x b_i'$ from $e^x\zeta_i$. Section 1 supplies a probability measure $\eta_i$ there of radius $e^x b_i'$. The average $\eta=k^{-1}\sum\eta_i$ satisfies
$$
 I(\eta)\le -x+O(1)+
 \frac1{k^2}\sum_{i\ne j}-\log u_{ij}
 +\frac1{k^2}\sum_i\log(1/b_i').
 \tag{4}
$$
Indeed distinct supports have mutual distance at least $e^x u_{ij}/2$. The last term is $O((\log d+\log k+\log(1/h))/k)=O(\log d)$. For $k<d$, the pair sum divided by $k^2$ is also $O(\log d)$ by separation. For $k\ge d$, the product $\prod_{i\ne j}(\zeta_i-\zeta_j)$ is a nonzero algebraic integer in $\mathbb Q(\lambda)$, since it is invariant under the stabilizer. Each conjugate has modulus at most $k^k$ by the squared Vandermonde determinant bound. Taking the norm gives the upper bound $(d-1)(\log k)/k=O(\log d)$ on that normalized pair sum.

We have proved $I(\eta)\le-x+O(\log d)$, which already suffices if $x$ exceeds a large absolute constant times $\log d$. Otherwise Section 2 applies verbatim with these branch points. In fact it uses only Galois stability, integrality, $m\ge d-2$, $O(m/d)$ points off the circle of modulus at most $\exp(O(\log d))$, and distance $\gg h$ of those points from the circle. Since
$$
 |w|\ge e^x(1-(1-e^{-h})/4)\ge e^{x-h/4}\ge e^{3x/4}
       \qquad(w\in\operatorname{supp}\eta),
$$
where the middle inequality is weighted arithmetic-geometric mean, (3) gives $I(\mu,\eta)\le-c x$. With $t_0=\epsilon h/\log d$ for a sufficiently small absolute $\epsilon>0$, the probability measure $(1-t_0)\mu+t_0\eta$ therefore has energy at most
$$
 O((\log d)/d)-c' t_0 h+O(t_0^2\log d)\ \le\ -c'' h^2/\log d
$$
for all sufficiently large $d$, since $h\ge d^{-1/4}$. This proves the first assertion.

### The sharper bound for independent twist orbits

If the outer twists are stable over $\mathbb Q$, their discriminant now gives $\sum_{i\ne j}-\log u_{ij}\le0$, and the separation bound improves to $u_{ij}\ge c k^{-4}$. Consequently (4) gives
$$
    I(\eta)\le -x+\frac{\log(1/h)}{k}+O(1)
$$
because $(\log k)/k$ is bounded. If $k\ge\log(1/h)$, mixing with $\mu$ as above, now with $t_0=\epsilon h$, proves the bound $\gg h^2$. The same holds for any $h$ bounded below by a fixed small absolute constant.

It remains to consider $k<\log(1/h)$ with $h$ sufficiently small absolutely. Here $c k^{-4}>10h$. For each $i$ take $\sigma_i$ to be the average of the local unit measures in the arc of angular radius $h$ centered at $\zeta_i$, as in Section 3, and set $\sigma=k^{-1}\sum_i \sigma_i$. The same estimates give $I(\mu,\sigma)\ge-O(\Delta)$ and $I(\sigma_i)\le\log(1/h)+O(1)$. Distinct supports have mutual distance at least $u_{ij}/2$, so the discriminant of the twists gives
$$
 I(\sigma)\le\frac{\log(1/h)}k+O(1).
$$
Also $I(\eta_i,\sigma_i)\ge\log(1/h)-O(L)$, since the distance between the two supports is bounded above by $O(Lh e^{Lh})$, and $I(\eta_i,\sigma_j)\ge-O(1+x)$ for distinct indices. Thus $I(\eta,\sigma)\ge k^{-1}\log(1/h)-O(L)$ and $I(\eta-\sigma)\le O(L)$. The measure $\epsilon h\sigma$ is dominated by $\mu$ for a fixed sufficiently small $\epsilon>0$, since this holds separately for each $\sigma_i$. Applying the last energy calculation of Section 3 to $\mu+\epsilon h(\eta-\sigma)$ proves $\log\operatorname{cap}K\gg h^2$.
