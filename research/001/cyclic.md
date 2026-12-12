# A uniform finite-window estimate for cyclic resultants

[Technical notebook](notes.md)

Let $P$ be an integer polynomial of degree $d\ge1$ with no root of unity among its roots. Zeros at the origin are allowed. Write $h=\log M(P)$, using natural logarithms, and

$$
R_n=\log|\operatorname{Res}(P,X^n-1)|.
$$

The resultants are nonzero integers. In particular $R_n\ge0$. This fact for *all* positive indices will limit the aggregate effect of close approaches to roots of unity.

**Estimate.** For every integer $N\ge2d$,

$$
-12d-3dh \ \le\ \frac1N\sum_{n=1}^N R_n-\frac{N+1}{2}h
\ \le\ d\log 2.
$$

**Consequence.** On this class with $M(P)>1$, a positive uniform lower bound for $h$ is equivalent to the following integer test with an unspecified absolute constant $C$.

> For each $P$, there exists some $1\le n\le Cd$ with $|\operatorname{Res}(P,X^n-1)|\ge 3^d$.

Indeed suppose $h\ge\delta$ with $0<\delta\le1$. Take $N=\lceil 36d/\delta\rceil$. The mean is at least $d((18/\delta-3)h-12)\ge3d$. Thus $C=37/\delta$ suffices. Conversely $R_n\le nh+d\log 2$ gives $h\ge\log(3/2)/C$. Removing cyclotomic factors preserves the measure, and constants of measure greater than one have measure at least two. This yields the original gap question.

The missing step is a universal bound on $C$. A successful finite check for an individual polynomial, or a family with bounded degree, leaves that step open.

## 1. Fold the roots inside the disk

For each root $\alpha_i$, counted with multiplicity, put $z_i=\alpha_i$ if $|\alpha_i|\le1$ and $z_i=1/\alpha_i$ otherwise. Pulling out the larger moduli and the leading coefficient gives

$$
R_n=nh+\sum_{i=1}^d\log|1-z_i^n|.
$$

This proves the upper bound. For the lower bound first work with a single $z$ in the closed disk that is not a root of unity. Write $\ell(t)=\max(0,-\log t)$ for $t>0$. The case $z=0$ contributes zero. Otherwise write $z=|z|e^{2\pi i\theta}$, and use $\|t\|$ for distance to the nearest integer. By the triangle inequality and the sine chord bound,

$$
|1-z^n|\ge \tfrac12|1-e^{2\pi i n\theta}|\ge 2\|n\theta\|.
$$

## 2. At most one assigned denominator per root

If $\|q\theta\|\ge 1/(2N)$ for every $1\le q\le N$, the points $0,\theta,\ldots,N\theta$ modulo one are at least $1/(2N)$ apart. Counting on either side of zero, the $j$th point on that side has distance at least $j/(2N)$. Thus

$$
\sum_{n=1}^N \ell(|1-z^n|)\le 2\sum_{j=1}^N\log(N/j)\le 2N.
$$

The last inequality follows by integration. Otherwise take the smallest $q$ with $\|q\theta\|<1/(2N)$. Write $a$ for the nearest integer to $q\theta$. Minimality gives $\gcd(a,q)=1$. For $q\nmid n$,

$$
2\|n\theta\|\ge 2\|na/q\|-1/q\ge\|na/q\|.
$$

Each positive distance $j/q$ arises at most $2\lceil N/q\rceil\le4N/q$ times. The loss from nonmultiples is therefore at most $(4N/q)\sum_{j=1}^q \log(q/j)\le4N$.

For multiples let $K=\lfloor N/q\rfloor$ and $w=z^q=\rho e^{i\phi}$ with $|\phi|<\pi/N$. For $1\le k\le K$,

$$
|1-w^k|\ \ge\ \tfrac13\min(1,k|1-w|).
$$

If $\rho^k\le1/2$ this follows from the reverse triangle inequality. Otherwise $1-\rho^k\ge(k/2)(1-\rho)$, and $|\sin(k\phi/2)|\ge(2k/\pi)|\sin(\phi/2)|$. Substitute these bounds into $(1-\rho^k)^2+4\rho^k\sin^2(k\phi/2)$ and use $\rho^k\ge \rho/2$.

The loss for each multiple is at most $\log 3+\log(K/k)+\ell(K|1-w|)$. Adding and dividing by $N$ proves

$$
\frac1N\sum_{n=1}^N\ell(|1-z^n|)\le 7+\frac{\ell(K|1-z^q|)}q.
$$

For unassigned roots the last summand is absent.

## 3. Bound the total exceptional loss

For each assigned denominator $q$ let $I_q$ contain exactly the assigned roots with $K|1-z_i^q|<1$, using indices to count multiplicity. Write

$$
a_q=\sum_{i\in I_q}\ell(K|1-z_i^q|).
$$

For $1\le j\le L-1\le K$ and $i\in I_q$,
$|1-z_i^{qj}|\le j|1-z_i^q|\le K|1-z_i^q|$.
For other indices use

$$
\sum_{j=1}^{L-1}(L-j)\log|1-u^j|\le \frac{L}{2}\log L,\qquad |u|\le1.
$$

To see this, take the Vandermonde determinant on $1,u,\ldots,u^{L-1}$ when $|u|=1$ and apply Hadamard’s determinant inequality. Its absolute value there is the product of the displayed factors with their weights. The product polynomial has the same upper bound throughout the disk by the maximum modulus principle.

Combine $R_{qj}\ge0$ with these estimates. The weights $L-j$ sum to $L(L-1)/2$ and the weighted mean of $j$ is $(L+1)/3$. This yields

$$
a_q\le\frac{d\log L}{L-1}+\frac{L+1}{3}qh.
$$

For $q\le d$ choose $L=1+\lceil\sqrt{d/q}\rceil$. Then $L-1\le K$ since $N\ge2d$. Also $L\le3\sqrt{d/q}$. Hence

$$
\sum_{q\le d}\frac{a_q}{q}
\le\sum_{q=1}^d \sqrt{d/q}\log(3\sqrt{d/q})
+\frac h3\sum_{q=1}^d(\sqrt{d/q}+3)
\le (2\log 3+2)d+\frac53 dh.
$$

The last step uses the integrals of the decreasing functions on $(0,d]$. For $q>d$ take $L=2$. At most $d$ such groups are nonempty, and each contributes at most $\log 2+h$. Since $2\log 3+2+\log 2<5$, the total contribution of the exceptional terms is at most $5d+3dh$. Adding the regular $7d$ proves the estimate.

## Related methods

[Silverman, Theorem 2.1](https://www.numdam.org/item/10.5802/jtnb.820.pdf) uses averaging over multiples to deduce a height bound from arithmetic divisibility. [Stewart, Theorems 1.1 and 1.2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/exceptional_units-5_0.pdf) studies small cyclotomic resultants and exceptional units. The argument here is included in full to allow independent checking. No priority claim is made.
