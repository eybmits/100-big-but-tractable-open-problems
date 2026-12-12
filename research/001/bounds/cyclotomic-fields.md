# A variance bound for coefficients in cyclotomic fields

[Technical notebook](../notes.md)

Let $\zeta_m=e^{2\pi i/m}$, $K=\mathbb Q(\zeta_m)$ and $w=\omega(m)$, the number of distinct prime divisors. Suppose $P\in\mathbb Z[\zeta_m][z]$ is irreducible over $K$, has constant term one and has a root which is not a root of unity. Write $m(F)$ for the logarithmic Mahler measure, $\operatorname{Var}$ for variance on the circle with normalized measure and $\mathbb E_\sigma$ for the uniform average over the embeddings of $K$. Put
$$
H=\max_\sigma m(P^\sigma),\qquad
V=\mathbb E_\sigma\operatorname{Var}(\log|P^\sigma|).
$$
Then
$$
H\gg_w \frac1{1+V}.
\tag{1}
$$
Consequently, if $P$ has at most $s$ nonzero terms, then
$$
H\gg_w \frac1{s^2} .
$$
This follows by the [Turán–Nazarov variance estimate](../variance.md) on each embedding. The estimates are uniform for all prime-power conductors. They concern the **maximum** conjugate log measure, which can differ from the average used in the relative Lehmer problem. Section 4 also gives a version for the average when the maximum is bounded above.

## 1. Removing the primes in the conductor

Write $P(z)=P_0(z^r)$ with maximal $r$. The hypotheses and both $H,V$ are unchanged on passing to $P_0$. Thus we may assume that $P$ has no such composition with $r>1$. Two distinct roots of $P$ cannot have ratio a root of unity $\xi$ belonging to $K$. In fact $P(z)$ and $P(\xi z)$ would share a root and hence coincide by irreducibility and constant term one. This would give a forbidden composition.

For each subset $S$ of the primes dividing $m$, put $\xi_S=\prod_{p\in S}\zeta_p$. These roots of unity are distinct, since the orders of the individual generators are pairwise coprime. Form
$$
R(z)=\prod_S P(\xi_S z)^{(-1)^{|S|}} .
$$
There are no cancellations between these factors by the preceding observation. After any embedding the sum of the numerator and denominator log measures is at most $2^w H$. The standard deviation of $\log|R^\sigma|$ is at most $2^w$ times that of $\log|P^\sigma|$ by the triangle inequality and rotation invariance.

At least one embedding gives an interior zero or pole of $R^\sigma$. Otherwise all reciprocals of roots of all $P^\sigma$ have modulus at most one. These reciprocals are algebraic integers by the unit constant term. Their full sets of conjugates occur among them, so Kronecker's theorem contradicts the hypothesis.

Let $L=\log R$ be the formal logarithm with zero constant term. For every $n$ with $\gcd(n,m)>1$ its coefficient $L_n$ vanishes because
$$
L_n=([z^n]\log P)\prod_{p\mid m}(1-\zeta_p^n).
$$
For $d$ prime to $m$ write $\tau_d$ for the automorphism $\zeta_m\mapsto\zeta_m^d$. On the remaining indices we have
$$
L_n=\sum_{d\mid n}\frac{\tau_d b_{n/d}}d,\qquad
b_n\in\mathbb Z[\zeta_m]\quad ((n,m)=1).
\tag{2}
$$
Indeed one can write $R$ as a formal product of $(1-\zeta_m^a z^j)^{-c_{j,a}}$ with integers $c_{j,a}$ and $0\le a<m$. At each $j$ divide by the factors already chosen and express the coefficient of $z^j$ as an integer linear combination of $\zeta_m^a$. Taking logarithms gives (2) with $b_j=\sum_a c_{j,a}\zeta_m^a$ for the permitted indices.

## 2. Mixed differences and a cyclic inequality

For $x\in\mathbb Z[\zeta_m]$ we have
$$
\max_\sigma |\sigma x|\le 2^w\mathbb E_\sigma |\sigma x|^2 .
\tag{3}
$$
Write $x=\sum_{j\bmod m}u_j\zeta_m^j$ with integer $u_j$. For each prime $p\mid m$ let $A_p$ denote averaging over the subgroup of order $p$ in $\mathbb Z/m\mathbb Z$. Set $v=\prod_{p\mid m}(I-A_p)u$. For the unnormalized Fourier transform $\widehat u(a)=\sum_j u_j\zeta_m^{aj}$, we have $\widehat v(a)=\widehat u(a)$ if $(a,m)=1$ and zero otherwise. Choose independent shifts $s_p$ uniformly from the respective subgroups, and write $\Delta=\prod_{p\mid m}(I-T_{s_p})$ for the product of translation differences. Then $\mathbb E\Delta u=v$ and $\Delta u$ is integral. Parseval and independence give
$$
\sum_j|v_j|
\le \mathbb E\sum_j|(\Delta u)_j|^2
=\frac{2^w}{m}\sum_{(a,m)=1}|\widehat u(a)|^2
\le 2^w\mathbb E_\sigma|\sigma x|^2 .
$$
Indeed $\mathbb E|1-\zeta_m^{a s_p}|^2$ equals two if $p\nmid a$ and zero otherwise. Since each conjugate of $x$ is a Fourier coefficient of $v$, this proves (3), including $m=1$ by empty products.

For $(n,m)=1$ use the $\mathbb Z[\zeta_m]$-valued analogue of the function in [the variance argument](../variance.md),
$$
Q_n(t)=\sum_{\substack{a\mid n\\n/a\mid t}}\tau_{n/a}(b_a),\qquad t\in\mathbb Z/n\mathbb Z .
$$
Its mean is $L_n$. At frequency $j$ its normalized Fourier coefficient is $(i/n)\tau_{n/i}L_i$ for $i=\gcd(j,n)$, since each subgroup indicator contributes $a/n$ exactly when $a\mid j$. The same identity holds after composing all the coefficients with any embedding. Apply (3) at each $t$, average, then use Parseval and the permutation of embeddings by $\tau_{n/i}$. This gives
$$
\max_\sigma|\sigma L_n|
\le 2^w\sum_{d\mid n}\frac{\varphi(d)}{d^2}\mathbb E_\sigma|\sigma L_{n/d}|^2
\le 2^w\sum_{i\mid n}\frac in\mathbb E_\sigma|\sigma L_i|^2 .
\tag{4}
$$
If $(n,m)>1$ the left hand side vanishes and (4) holds trivially. This bound separates the chosen embedding on the left from all the square means on the right.

## 3. Crossing the average variance

Put $h_\sigma=m(P^\sigma)$ and $a_\sigma=(e^{2^{w+1}h_\sigma}-1)^{1/2}$. For each embedding write $L^\sigma=G^\sigma+E^\sigma$ using the [Blaschke decomposition of the boundary logarithm](../lp.md) for $R^\sigma$. This works for complex coefficients by the same expansion into linear factors. Here $G_n^\sigma$ is twice the positive Fourier coefficient of the centered real logarithm of $|R^\sigma|$, and $E^\sigma$ is the difference of the formal logarithms of the two normalized Blaschke products. Hence
$$
V_*=\mathbb E_\sigma\sum_{n\ge1}|G_n^\sigma|^2
\le 2^{2w+1} V.
$$
Some $E^\sigma$ is not square summable, since the quotient of the two Blaschke products has an interior zero or pole in at least one embedding. An analytic logarithm throughout the disk would exclude this.

Take the first $N$ such that $\mathbb E_\sigma\sum_{n\le N}|E_n^\sigma|^2> V_*$. Put
$$
M^2=\mathbb E_\sigma\sum_{n\le N}|L_n^\sigma|^2,\qquad
A_\sigma^2=\sum_{n<N}|E_n^\sigma|^2.
$$
Thus $\mathbb E_\sigma A_\sigma^2\le V_*$. Expanding the norm of $G^\sigma=L^\sigma-E^\sigma$ on that prefix gives
$$
\tfrac12 M^2 < \mathbb E_\sigma\sum_{n\le N}|L_n^\sigma E_n^\sigma| .
\tag{5}
$$
In particular $M>0$.

For a fixed embedding denote the normalized products by $B_+,B_-$ and put $B=B_+B_-$. Their values at zero are one and their three coefficient $\ell^2$ norms after subtracting one are at most $a_\sigma$. The identity $B(E^\sigma)'=B_+'B_--B_-'B_+$ gives
$$
E_n^\sigma=
\sum_{j=0}^n\frac{2j-n}{n}(B_+)_j(B_-)_{n-j}
-\sum_{j=1}^{n-1}\frac jn E_j^\sigma B_{n-j}.
$$
By the [residue-class Hilbert matrix bound](../variance.md), uniformly for $i\ge1$,
$$
\sum_{d\le N/i}\frac{|E_{id}^\sigma|}{d}
\le \pi(2a_\sigma/\sqrt6+a_\sigma^2+a_\sigma A_\sigma).
$$
Indeed the two endpoint terms in the first sum use Cauchy–Schwarz and $\sum d^{-2}=\pi^2/6$. For the interior terms the residue-class bound uses the two positive-index sequences of $B_+,B_-$, then those of $E^\sigma,B$ on the strict prefix, discarding the weights of modulus at most one.

Apply (4) to the right of (5), using $\tau$ for the averaging embedding there. The result is at most
$$
2^w\sum_{i\le N}\mathbb E_\tau |L_i^\tau|^2\,
\mathbb E_\sigma\sum_{d\le N/i}\frac{|E_{id}^\sigma|}{d}
\le 2^w M^2\pi\left(2a/\sqrt6+a^2+a\sqrt{V_*}\right),
\qquad a=(\mathbb E_\sigma a_\sigma^2)^{1/2},
$$
using Cauchy–Schwarz over $\sigma$ only after the estimate within each embedding. Cancel $M^2$ to get
$$
a^2\gg_w \frac1{1+V}.
\tag{6}
$$
Since $a^2\le e^{2^{w+1} H}-1$, this proves (1).

## 4. A bounded maximum

If $H\le C$ for a fixed $C$, the inequality $e^{2^{w+1} x}-1\ll_{w,C}x$ for $0\le x\le C$ and (6) give
$$
\mathbb E_\sigma m(P^\sigma)\gg_{w,C}\frac1{1+V}.
$$
For example this hypothesis holds with $C=\log s$ if $P$ has $s$ terms and all the nonzero coefficients are roots of unity. In that case the variance bound also gives a positive gap for the average depending only on $w,s$.
