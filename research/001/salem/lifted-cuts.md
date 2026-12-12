# An obstruction for fractional powers with distinct ratios

[Technical notebook](../notes.md)

Let $\lambda=e^h$ be a Salem number of degree $d$, with conjugates $\alpha_1,\dots,\alpha_d$, and assume $0<h\le1$. Consider positive integer pairs $(a_i,b_i)$, $1\le i\le r$, with $r\ge1$ and pairwise distinct ratios $a_i/b_i$. There is no bound on these integers or their number. Let $\epsilon_i\in\{-1,1\}$, $A=\sum_i a_i$, and $B=\sum_i b_i$. Define the germ at infinity
$$
  f(z)=\sqrt{\prod_{i=1}^{r}\prod_{j=1}^d(1-\epsilon_i\alpha_j^{a_i}z^{-b_i})}.
$$
Suppose $K$ is compact with connected complement on the sphere and $f$ continues single-valuedly and meromorphically on the complement.

**Proposition.** For all sufficiently large $d$, uniformly in the parameters,
$$
   \log\operatorname{cap}K\ \gg\ \frac{A}{B}\frac{h^2}{\log d}>0 .
$$
This rules out rescuing the square-root argument by the displayed fractional-power substitutions when the ratios are distinct. It does not treat arbitrary coincident ratios, which can produce partially cancelled rotation orbits.

We give details because estimating the individual branch-point distances by crude separation can lose a factor $\log B$, which is unrestricted. Write $d_0=d-2$. We use $h\ge d^{-1/8}$ for all sufficiently large $d$, by [Voutier's lower bound](https://arxiv.org/abs/1211.3110). All constants are absolute.

## 1. Rotation orbits and local measures

Every zero of the radicand is simple. A collision across indices $i,k$ would force $a_i/b_i=a_k/b_k$ by absolute logarithmic heights. Within one index no quotient of distinct Salem conjugates is a root of unity, as explained in [the cut obstruction](cut-obstruction.md). Every zero belongs to a component of $K$ containing at least one other branch point, by the winding argument there.

A rotation orbit is the set of roots of $z^b=c$, with size $b$. The unit branch points consist of $d_0 r$ orbits, with $c=\epsilon_i\alpha_j^{a_i}$ for the $d_0$ unit conjugates and $b=b_i$. The exterior points consist of $r$ orbits with $c=\epsilon_i e^{a_i h}$ and $b=b_i$, of radii $e^{x_i}$ for $x_i=a_i h/b_i$. There are also $r$ interior orbits of radii $e^{-x_i}$.

At each unit or exterior center $w$ in an orbit of size $b$, let $\delta_w$ be the minimum distance to another branch point. By Section 1 of the cut obstruction, a probability measure $\sigma_w$ on $K$ exists within radius
$$
    \rho_w=d^{-6}\min(d^{-6}/b,\delta_w)
$$
of $w$, with energy $I(\sigma_w)\le\log(1/\rho_w)+3/2$. Here $I$ denotes the logarithmic energy with kernel $-\log|z-z'|$. Write $\mu$ for the average of these measures over all $d_0B$ unit centers, and $\eta$ for the average over the $B$ exterior centers.

We will prove
$$
 I(\mu)\ll \frac{A\log d}{Bd},\qquad
 I(\eta)\le C\frac{A\log d}{B},\qquad
 I(\mu,\eta)\le -\frac{Ah}{2B}.
 \tag{1}
$$
Bounds on self-energies in this note are upper bounds. The probability measure $(1-s)\mu+s\eta$ with $s=c h/\log d$ for sufficiently small absolute $c>0$ then has energy $\le -c'Ah^2/(B\log d)$, since $(\log d)^2/d=o(h^2)$. The energy characterization of capacity gives the proposition.

### Perturbation errors off the diagonal

Between two unit or exterior orbits of sizes $b,b'$ the total signed difference between the energies of all distinct pairs of their local measures and the corresponding energies of the centers is $O(d^{-6}(b+b'))$. This also holds within one orbit with all diagonal terms omitted.

Indeed write $u_w$ for the mean displacement of $\sigma_w$ from $w$. The difference on each pair $w,v$ equals
$$
 -\Re\frac{u_w-u_v}{w-v}
       +O\!\left(\frac{\rho_w^2+\rho_v^2}{|w-v|^2}\right).
$$
Fix $w$, and sum over a complete orbit of size $b'$ excluding $w$ if necessary. Let $\delta$ be the least distance to the points being summed, ignoring the vacuous case. Then
$$
  \left|\sum_v\frac1{w-v}\right|\ll b'+\delta^{-1},
  \qquad
  \sum_v\frac1{|w-v|^2}\ll b'/\delta+\delta^{-2}.
 \tag{2}
$$
For the first bound, within the same orbit the sum is $(b'-1)/(2w)$. Otherwise it is $b'w^{b'-1}/(w^{b'}-c')$ for the orbit $v^{b'}=c'$. If $|1-c'/w^{b'}|\ge1/2$ the bound follows from $|w|\ge1$. In the other case the principal logarithm gives a root at distance $\ll |w|\,|1-c'/w^{b'}|/b'$, which proves the bound as well. For the second, the number of orbit points within distance $s$ is $O(1+b's)$ by their spacing on a circle of radius at least one. Sum over dyadic distances from $\delta$. Since $\rho_w\le d^{-6}\min(1/b,\delta)$, (2) bounds the contribution from displacements at $w$ by $O(d^{-6}(1+b'/b))$. Summing over $w$, then including the displacements at $v$, proves the claimed total error.

After normalization for any of the three energies in (1), these errors are $O(d^{-6} r/B)$. For instance, for unit orbits the sum of all orbit sizes is $d_0B$, and their number is $d_0r$. The other two cases follow in the same way, using $B,r$ for exterior orbits. This is negligible in (1) since $r\le A$.

### The cancellation within a single orbit

For an orbit of size $b$ and radius $R\ge1$, the derivative of $z^b-c$ gives the ordered off-diagonal energy of its centers as
$$
   -b\log b-b(b-1)\log R\le -b\log b .
$$
This cancels the $b\log b$ part of the sum of diagonal costs. What remains per center is at most
$$
   C\log d+\log^+\frac1{d^6 b\,\delta_w}.
 \tag{3}
$$
We now bound the interactions between orbits and the excess terms of (3).

## 2. Two estimates for unit conjugates

For $p,q$ positive integers define the two sets of unit points
$$
  U_p=\{s\alpha_j^p:|\alpha_j|=1\},\qquad
  U_q=\{s'\alpha_j^q:|\alpha_j|=1\}
$$
with either sign $s,s'$. Suppose $p\ne q$. Then
$$
 \sum_{u\in U_p,v\in U_q}-\log|u-v|\le C d(1+(p+q)h),
 \tag{4}
$$
and
$$
 \sum_{u\in U_p,v\in U_q}\log^+\frac1{d|u-v|}
       \ll d(\log d+(p+q)h).
 \tag{5}
$$
Both hold also when $p=q,\ s=s'$ with the diagonal omitted. Indeed the full signed power polynomials are monic integral, squarefree and coprime for unequal powers by the same height argument. Use their nonzero resultant, or the discriminant within a single power, and remove $O(d)$ pairs involving the four nonunit points, each deleted term bounded below by $-\log2-(p+q)h$. This gives (4). For (5) apply the smoothed energy computation in [Section 2 of the cut obstruction](cut-obstruction.md) to the union of the two unit sets, or to the single set in the diagonal case. Concretely, at $t=1-1/d$, the complete smoothed energy is nonnegative, and the change $\log(|1-tu\bar v|/|u-v|)$ is at least $\tfrac12\log t$ and at least $\log(1/(d|u-v|))$. Summing these bounds proves (5).

For $q\le d^{1/4}$, $y\ge h$, and any real $\theta$, we also have
$$
   \frac1{d_0}\sum_{v\in U_q}-\log|e^{y+i\theta}-v|=-y+o(h)
 \tag{6}
$$
uniformly as $d\to\infty$. The same smoothed energy for $U_q$ is $O(d(\log d+qh))$, so the logarithm series and Cauchy–Schwarz bound the error by
$$
 \frac{\sqrt{O(d(\log d+qh))}}{d_0}
       \left(\sum_{n\ge1}\frac{(te^{2y})^{-n}}n\right)^{1/2}
 \ll d^{-3/8}\sqrt{\log d}=o(h).
$$
## 3. Energy of the unit centers

For a pair of indices $i,k$, put $b=b_i$, $b'=b_k$, $g=\gcd(b,b')$, $l=bb'/g$. If the two corresponding rotation orbits have equations $w^b=c,\ v^{b'}=c'$, their ordered cross product is
$$
  \prod_{w,v}|w-v|=|c^{b'/g}-(c')^{b/g}|^g .
 \tag{7}
$$
This follows by evaluating the second polynomial at each root of the first. For unit orbits, as the underlying conjugates vary, the two expressions on the right involve powers $p=a_i b'/g,\ q=a_k b/g$, which are distinct unless $i=k$. For $i=k$ we omit identical orbits, already handled in Section 1. Thus (4) gives an upper bound $Cdg(1+(p+q)h)$ on the total cross energy for these indices. Summing over indices gives $O(d(rB+hAB))$, since $\sum g\le rB$ and $\sum g(p+q)=2AB$.

Consider the excess in (3) due to nearby unit points in other orbits. The maximum over other points is bounded by the sum of the positive logarithms over those points. For one pair of distinct unit orbits as in (7),
$$
 \sum_{w,v}\log^+\frac1{d^6 b|w-v|}
 \ \ll\ \frac{b'}{d^5}
       +g\log^+\frac1{d\,|c^{b'/g}-(c')^{b/g}|}.
 \tag{8}
$$
To see this, the pairwise angle differences form a translated grid of spacing $2\pi/l$, each value repeated $g$ times. Excluding one closest grid point to zero, the number of grid points at chord distance less than $s$ is $O(ls)$. Integration up to $1/(d^6 b)$ with weight $ds/s$ contributes $O(g l/(d^6 b))$. The closest chord distance is at least $|c^{b'/g}-(c')^{b/g}|/l$ by the power map on the circle. Its contribution is bounded using $\log^+(xy)\le\log^+x+\log^+y$ with $x=1/(d|c^{b'/g}-(c')^{b/g}|)$, $y=b'/(g d^5)$, and $\log^+y\le y$. This proves (8).

Summing (8) over conjugates and using (5), then summing over indices, gives $O(d(rB\log d+hAB))$. Distinct points of the same orbit have separation at least $1/b$, so cause no excess. For contributions to (3) from a nonunit orbit of size $b'$, each unit center is separated from that entire orbit by at least $1-e^{-h/b'}\gg h/b'$. The total for one unit orbit of size $b$ against that nonunit orbit is consequently at most
$$
  b\log^+\!\left(\frac{C b'}{b h}\right)\ll (b+b')\log d .
$$
There are only $2r$ nonunit orbits. Summing this bound costs $O(d r B\log d)$. Combining the estimates, the base diagonal costs of (3), and the perturbation error gives the first inequality in (1) after dividing by $(d_0B)^2$.

## 4. Exterior energy and mixed energy

Between distinct exterior orbits of indices $i,k$,
$$
   |x_i-x_k|\ge h/l .
$$
Thus (7) gives cross energy at most $g\log^+(1/(1-e^{-h}))\ll g\log d$, since the moduli on the right side before taking the $g$th power are $e^{l x_i}$ and $e^{l x_k}$. To bound the excess of (3), the angular differences again form a translated grid of size $l$, repeated $g$ times. For radii at least one, Euclidean distance is at least the chord distance of the unit directions. The nearest grid point now has distance between the original points at least $h/l$ by the radial separation. The same integral as for (8) bounds the excess by
$$
   O(b'/d^6)+g\log^+\!\left(\frac{b'}{g h}\right)
   \ll (b+b')\log d .
$$
A unit or interior center is at least $h/b$ from an exterior center of index $i$, so *all* such centers contribute at most $O(\log d)$ to the maximum in (3) per exterior center. Summing gives the second inequality of (1).

Finally pair the exterior orbit of index $i$ with the $d_0$ unit orbits of index $k$. In (7) the exterior modulus is $e^y$ with $y=l x_i=a_i b' h/g\ge h$, while the unit power is $q=a_k b/g$. If $q\le d^{1/4}$, the total energy of this pair of families is
$$
   -d_0 a_i b' h + d_0 g\,o(h)
$$
by (6). If $q>d^{1/4}$, the trivial distance bound $e^y-1$ gives the same main term plus an error at most $C d_0 g\log d$. In the latter range $g\le a_k b/d^{1/4}$, so all such errors together are at most $C d_0 AB(\log d)d^{-1/4}=o(d_0 ABh)$. The errors for smaller $q$ also sum to $o(d_0 ABh)$ by $\sum g\le rB\le AB$. Dividing by $d_0 B^2$ and including the negligible perturbation error yields the last inequality in (1). This completes the proof.
