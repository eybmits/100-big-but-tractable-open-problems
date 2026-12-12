# An explicit gap from bounded weighted power sums

[Technical notebook](../notes.md)

The logarithm is natural. A Salem number $\lambda>1$ is a real algebraic integer with all other conjugates of modulus at most 1, at least one of modulus 1. Its monic minimal polynomial is reciprocal because a unit-circle conjugate and its inverse are complex conjugates. Its roots are $\lambda,\lambda^{-1}$ and points on the unit circle. This note proves an effective gap for a restricted family by elementary exponential sums. No claim of priority is made.

**Proposition.** Suppose $K\ge1,\ \lambda>1,\ a\in\mathbb R,\ 0<|a|\le K$. Suppose
$$
 u_n=a\lambda^n+\sum_{j=1}^s b_j z_j^n\in\mathbb Z\quad(n=0,1,\ldots),
 \qquad |z_j|\le1,\quad \sum_j|b_j|\le K .
$$
Then $\log\lambda\ge 2^{-12}\exp(-4\pi K)$. The constant is independent of $s$. The same proof allows an arbitrary complex measure of variation at most $K$ on the closed unit disk in place of the sum.

**Proof.** Write $e(t)=\exp(2\pi i t)$, $h=\log\lambda$. Negate the sequence to make $a>0$. We may suppose $h\le1/(16K)$, since otherwise the result already holds. Let $m$ be the least nonnegative integer with $a\lambda^m\ge1/h$, and set $N=\lfloor1/h\rfloor$. Then $m\ge1,\ N\ge1/(2h)$, and $1\le ha\lambda^m<e^h$, where $e^h$ denotes the ordinary real exponential.

First we show that
$$
 \left|\sum_{n=m}^{m+N-1} e(a\lambda^n)\,z^n\right|\le 32/\sqrt h\qquad (|z|\le1).
$$
The maximum modulus principle reduces this to $z=e(\theta)$. Put $F(x)=a e^{hx}+\theta x$, and $\Delta_n=F(n+1)-F(n)$. Over the block, $\theta<\Delta_n<\theta+4$, because $F'(x)-\theta\le \exp(1+h)<4$. Consecutive increments increase by at least $h$, since $F''(x)\ge h$ for $x\ge m$. Put $\eta=\sqrt h\le1/4$. At most seven integers have distance $<\eta$ from this range, and for each such integer at most $1+2\eta/h$ increments lie within $\eta$ of it. Those summands contribute at most $21/\sqrt h$ in absolute value.

The remaining indices form at most seven consecutive runs, each having all increments in $[k+\eta,k+1-\eta]$ for a single integer $k$. On one run $l\le n\le r$, write $W_n=e(F(n))$ and
$$
 W_n=(W_n-W_{n+1})\,V_n,\qquad
 V_n=(1-e(\Delta_n))^{-1}=\tfrac12+\tfrac i2\cot(\pi\Delta_n).
$$
Here $|V_n|\le 1/(4\eta)$ by $\sin(\pi\eta)\ge2\eta$, and the imaginary parts are monotone. Summation by parts bounds the run by
$|V_l|+|V_r|+\sum_{n=l+1}^r |V_n-V_{n-1}|\le1/\eta$.
This gives the claimed bound with room to spare.

Finally, put $v_n=\sum b_j z_j^n$. Since $u_n$ is integral,
$$
 N=\sum_{n=m}^{m+N-1}e(a\lambda^n)e(v_n).
$$
Expand $e(v_n)=\sum_{k\ge0}(2\pi i)^k v_n^k/k!$. In $v_n^k$ the terms have the form $b_{j_1}\cdots b_{j_k}(z_{j_1}\cdots z_{j_k})^n$ and their coefficient moduli sum to at most $K^k$. The bound just proved can be used term by term, including the empty product. Hence
$$
 1/(2h)\le N\le \frac{32}{\sqrt h}\sum_{k\ge0}\frac{(2\pi K)^k}{k!}
 =\frac{32}{\sqrt h}e^{2\pi K}.
$$
Rearrangement proves the proposition.

## Application to Salem numbers

Let $P$ be the minimal polynomial of a Salem number $\lambda$, so its roots consist of $\lambda,\lambda^{-1}$ and points on the unit circle. For any $Q\in\mathbb Z[x]$ with $P\nmid Q$ the sums
$$
 u(n)=\sum_{P(\alpha)=0}\frac{Q(\alpha)}{P'(\alpha)}\alpha^n
$$
are integers for $n\ge0$. Indeed, divide $x^nQ(x)$ by the monic $P$. The coefficient of $x^{\deg P-1}$ in the remainder is precisely the displayed sum by Lagrange interpolation. Therefore
$$
 \sum_{P(\alpha)=0}\left|\frac{Q(\alpha)}{P'(\alpha)}\right|\le K
 \quad\Longrightarrow\quad \log M(P)=\log\lambda\ge 2^{-12}e^{-4\pi K}.
$$
This covers all Salem polynomials whose order $\mathbb Z[\lambda]$ has a nonzero element of its trace dual with bounded sum of conjugate moduli. The same proof works with extra auxiliary unit-circle poles, provided the weighted power sums remain integers and the total size stays bounded. If the total weight is less than 1, use $K=1$ in the proposition.

For example, write $P(x)=x^r p(x+x^{-1})$ where $p$ is monic of degree $r$ with simple real roots $t_1<\cdots<t_r$. Suppose there is an integer polynomial $q$ of degree $r-1$ and positive leading coefficient $h$ whose roots strictly interlace those of $p$. Then $w_i=q(t_i)/p'(t_i)>0$ and $\sum w_i=h$, by sign alternation and interpolation. Define $C_0=2,C_1=t,C_{n+1}=tC_n-C_{n-1}$. The sequence $\sum_i w_i C_n(t_i)$ is integer by the same remainder argument. Since $C_n(z+z^{-1})=z^n+z^{-n}$, this satisfies the proposition with $K=2h$. Thus Salem numbers admitting interlacers of bounded leading coefficient have a uniform gap from 1. One may allow extra distinct roots in $[-2,2]$ by multiplying $p$ by a monic integer polynomial before seeking the interlacer.

The missing step is a degree-independent bound for such auxiliary weights, even on a subsequence of hypothetical Salem numbers tending to 1. The unweighted trace has total size $\deg P$, which does not suffice. More general noncyclotomic reciprocal polynomials can have many growing conjugates and need a further argument.

## Direct corollary for the Bertin–Boyd classes $A_q$

For any fixed $q\ge2$, every $\lambda\in A_q$ satisfies $\log\lambda\ge 2^{-12}\exp(-8\pi(q-1))$. We use the notation in [Guichard and Verger-Gaugry, §2.2, pp. 775–777](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.923.pdf), who attribute the classes and the interlacing characterization to [Bertin and Boyd](https://doi.org/10.1006/jnth.1995.1024). This argument uses the defining construction directly.

Take a monic $E\in\mathbb Z[z]$ whose roots all have modulus greater than 1. Write $E(0)=s q$ with $s=\pm1$, $E^*(z)=z^{\deg E}E(1/z)$. Suppose that $D=sE^*-zE$ has a Salem root $\lambda>1$. (The polynomial defining the class is $-D$.) Then $B=sE^*/E$ is a finite Blaschke product with real coefficients, of degree $\deg E\ge 3$, and $B(0)=1/q$. The roots of $D$ are the fixed points of $B$. There are no cancellations since $E,E^*$ have disjoint root sets. The identity $B(1/z)=1/B(z)$ makes $r=1/\lambda$ an interior fixed point.

Conjugate $B$ by a disk automorphism sending $r$ to 0. The resulting finite Blaschke product is $zG(z)$, with $G$ a nonconstant finite Blaschke product. Thus $r$ is the only interior fixed point and $|B'(r)|<1$. At each boundary fixed point $w$ in the new coordinates we have $G(w)=1$ and
$$
 (zG(z))'|_{z=w}=1+\frac{wG'(w)}{G(w)}
 =1+\sum_{G(a)=0}\frac{1-|a|^2}{|w-a|^2}>1.
$$
Zeros are counted with multiplicity. The derivative at a fixed point is unchanged under conjugation by a Möbius map nonsingular there. By inversion there is just one exterior fixed point, $\lambda$, with $B'(\lambda)=B'(r)$. In particular all fixed points are simple.

The rational function
$$
 H(z)=\frac{B(z)+z}{B(z)-z}=1+\frac{2zE(z)}{D(z)}
      =1+2\sum_{n\ge1}u_n z^n
$$
has $u_n\in\mathbb Z$ and $u_1=q$, since $D(0)=s$. Its partial fractions are
$$
 H(z)=\sum_{D(t)=0} c_t\frac{t+z}{t-z},\qquad c_t=\frac1{1-B'(t)}.
$$
Indeed the residues agree, so the two sides differ by a constant. Evaluations at 0 and infinity, where $H$ is $1,-1$, respectively, imply this constant is zero and $\sum c_t=1$. Inversion preserves $c_t$, so $u_n=\sum c_t t^n$ holds for all integers if we put $u_0=1,\ u_{-n}=u_n$. The coefficients $c_t$ are negative at boundary fixed points and positive at $r,\lambda$. Consequently
$$
 v_n=u_{n+1}+u_{n-1}-2u_n=\sum_t c_t(t+t^{-1}-2)t^n
$$
is an integer sequence with nonnegative weights. The weight at $\lambda$ is strictly positive and the sum of all weights is $v_0=2(q-1)$. Applying the proposition with $K=2(q-1)$ proves the stated gap.

The Local Density Conjecture on p. 777 of Guichard and Verger-Gaugry would imply the gap for all Salem numbers via this corollary, already if its asserted finite cover were known for any one interval $[1,c]$, $c>1$. Their existence theorem with variable $q$ does not give a bounded cover. The explicit bound proved above is $\log\lambda\ge 2^{-12}\exp(-8\pi(q-1))$. The argument does not resolve general Lehmer.

## Exact interlacer test

The script [interlacer.py](interlacer.py) (Python 3 with python-flint) enumerates all $3^r$ monic reciprocal degree $2r$ polynomials with coefficients in $\{-1,0,1\}$, for each $r=2,\ldots,12$. Run with `--max-r 12`. It keeps irreducible Salem polynomials with measure below $3/2$, equivalently with trace polynomial roots in $(-2,13/6)$ exactly one of which exceeds 2. Reality follows from positive definiteness of the matrix of power sums $H_{ij}=s_{i+j}$, $0\le i,j<r$. Indeed, any nonreal pair of simple roots would give a real interpolation polynomial taking values $\pm i$ there and zero elsewhere, with negative sum of squares. For real roots the matrix with entries $\sum_t (t-a)t^{i+j}$ has inertia equal to that of ${\rm diag}(t-a)$ by Vandermonde congruence. This gives the endpoint and outlier tests. The signs in the characteristic polynomial count positive eigenvalues exactly by Descartes' rule because all eigenvalues are real and nonzero.

For each accepted $p$ the search enumerates possible integer moments $m_j=\sum_i w_i t_i^j$ successively, with $m_0=h$ the prescribed leading coefficient. The values $\sum_i w_i C_j(t_i)$ are integers bounded by $h((3/2)^j+(2/3)^j)$. They yield $m_j$ by binomial expansion. Necessary positive definiteness tests use Hankel matrices weighted by $1$, $t+2$, $13-6t$, and $(t+2)(13-6t)$. For a candidate with $r$ moments, the recurrence of $p$ gives the rest. The leading minors of the unweighted Hankel matrix through size $r$ are then all positive exactly when all weights are positive. Recover $q$ as the polynomial part of $p(x)\sum_{j=0}^{r-1}m_j x^{-1-j}$. These checks use integer arithmetic throughout.

The counts by degree $4,6,\ldots,24$ were $0,1,3,10,9,19,18,30,37,53,41$, respectively. Each of the 221 retained polynomials admitted $h=1$. A monic interlacer need not have all of its roots below 2. These counts do not classify membership in $A_2$, and do not provide a degree-independent bound on $h$.

## A failure of monic interlacing in degree 30

The standard-library certificate [no_monic.py](no_monic.py) checks example 32 of [David Boyd's list of small Salem numbers](https://www.cecm.sfu.ca/organics/papers/boyd/paper/html/Salem.html), namely
$$
 P(x)=x^{30}-x^{28}-x^{25}-x^{24}+x^{20}+x^{17}-x^{15}
      +x^{13}+x^{10}-x^6-x^5-x^2+1.
$$
Let $P(x)=x^{15}p(x+x^{-1})$. The least positive leading coefficient of an integral degree-14 polynomial strictly interlacing $p$ is **2**. The script certifies such an interlacer by alternating sign intervals. It proves $p$ irreducible modulo 2 by testing all monic divisors of degrees 1 through 7. The roots of $p$ are distinct and in $(-2,207/100)$, exactly one above 2. Hence $P$ is irreducible over $\mathbb Q$ too. Indeed $x^2-tx+1$ at any root $t$ of $p$ has negative discriminant in a real embedding with $-2<t<2$, so cannot split in $\mathbb Q(t)$.

For a hypothetical monic interlacer $q$, set $w_i=q(t_i)/p'(t_i)>0$ as above. Then $m_j=\sum_i w_i t_i^j$ are integers, $m_0=1$, and $\sum_{k=0}^{15}p_km_{n+k}=0$ where $p_k=[x^k]p$. For any polynomial $W$ positive on the support, the matrix
$$
 H_\ell(W)_{ab}=\sum_i w_i W(t_i)t_i^{a+b}\qquad(0\le a,b<\ell)
$$
is positive definite for $\ell\le15$, by the Vandermonde rank. For the new moment of degree $j=2s+1$ test $H_{s+1}(x+2)$ and $H_{s+1}(207-100x)$. For $j=2s\ge2$ test $H_{s+1}(1)$ and $H_s((x+2)(207-100x))$. Each determinant depends affinely on the new moment. In each pair the first slope is positive and the second negative, because the corresponding leading minor was previously checked. Their strict positivity bounds the possible integer values from both sides. The script enumerates all these possibilities up through $m_{14}$, then uses the recurrence through $m_{28}$. The number of surviving prefixes of lengths $1,\ldots,29$ is
$$
 1,4,10,20,42,75,133,208,289,392,520,701,946,1274,
 1710,541,213,98,55,27,15,8,5,4,2,1,1,1,0.
$$
This disproves the assertion that every small Salem trace polynomial admits a monic interlacer without extra factors. It says nothing about interlacing after cyclotomic padding or a bound greater than one on the leading coefficient.

## Extension to any bounded number of growing conjugates

For fixed $k$ and $K$, a uniform qualitative gap still holds for a real integer sequence
$$
 u_n=\sum_{j=1}^k a_j \alpha_j^n+\sum_{\ell=1}^s b_\ell z_\ell^n,\qquad
 \sum_j|a_j|+\sum_\ell |b_\ell|\le K,
$$
where the distinct $\alpha_j$ have moduli $>1$, the nonzero growing terms are paired under complex conjugation (including the real terms), and $|z_\ell|\le1$. More precisely $h=\max_j\log|\alpha_j|$ cannot approach zero. We require at least one nonzero growing term. Neither $s$ nor the arguments of the roots are restricted.

Assume a sequence of examples has $h\to0$. Put $L=\lfloor h^{-1/(k+1)}\rfloor$. Partition the $k$-dimensional unit torus into $L^k$ equal boxes. Two of the $L^k+1$ multiples of the vector of normalized arguments, indexed by $0,\ldots,L^k$, fall in the same box. Their positive index difference $q$ satisfies $q\le L^k$, and each $\alpha_j^q=e^{\delta_j}$ has a logarithm with
$$
 0<\Re\delta_j\le qh,\qquad |\Im\delta_j|\le 2\pi/L.
$$
Write $\rho=qh+2\pi/L\to0$. For all sufficiently small $h$, the logarithms chosen near 0 respect complex conjugation. Pick $0\le r<q$ such that
$$
 F(x)=\sum_j a_j\alpha_j^r e^{\delta_j x}
$$
is not identically zero. This is possible because otherwise the growing sum vanishes at every nonnegative integer, contrary to the Vandermonde determinant on the original distinct bases. After merging equal exponents, $F$ is real-valued on the real axis and $F''$ is unbounded on the positive half-line. Indeed, divide $F''$ by the exponential of its largest real exponent. The surviving nonzero trigonometric sum has positive limiting mean square since distinct frequencies have zero cross mean.

For $0\le x\le1/\rho$ we have $|F''(x)|\le K e^{qh+1}\rho^2<\rho$ eventually. Let $x_0$ be the first $x\ge0$ with $|F''(x)|=\rho$. On $[-1,0]$ the function
$$
 G(t)=F''(x_0+t/\rho)/\rho
$$
has norm at most 1, $|G(0)|=1$, and is a sum of at most $k$ exponentials whose exponents have modulus at most 1.

Such functions have derivatives bounded uniformly by a constant depending only on $k$. To see this, take the monic differential operator of order $k$ annihilating the sum, using the given exponents as roots and padding by zero as needed. Its coefficients are bounded by $2^k$, hence the companion matrices for the first-order system of derivatives through order $k-1$ lie in a compact set after taking closure. The initial derivative vectors at 0 must be uniformly bounded. Otherwise, normalize by their diverging lengths, and pass to a subsequence of converging matrices and unit initial vectors. Continuity of the matrix exponential gives a limiting solution with first component identically zero and unit initial derivative vector, impossible. The system then also bounds the first derivatives on the entire interval, including $k=1$.

Consequently for a fixed $c_k>0$, $\rho/2\le |F''(x)|\le \rho$ with constant sign on $[x_0-c_k/\rho,x_0]$. Take $c_k\le1$. On the consecutive integer block whose unit cells lie there, the phase $F(x)+\theta x$ has monotone increments covering length at most 1 and consecutive increments separated by at least $\rho/2$. The preceding summation-by-parts proof, using threshold $\sqrt\rho$, bounds every twisted sum by $O(\rho^{-1/2})$, uniformly in $\theta$.

On this progression the stable terms are $\sum_\ell b_\ell z_\ell^r(z_\ell^q)^n$, with total coefficient norm at most $K$. The exponential-series argument gives block length $O(e^{2\pi K}\rho^{-1/2})$, contradicting its size $c_k/\rho+O(1)$. This proves the asserted gap.

In particular, for a sequence of irreducible integer monic polynomials with boundedly many conjugates outside the unit circle, positive log measure tending to zero forces the least total modulus of a nonzero trace-dual element to tend to infinity. The monogenic trace dual is represented by $Q(\alpha)/P'(\alpha)$. Equivalently here, if some nonzero $Q$ of degree $<\deg P$ gives a bounded sum of those moduli on a subsequence then the preceding proof applies by interpolation. No boundedness of these auxiliary weights follows from ordinary integrality alone in this argument.

## What is already implied by the discriminant method?

Let $P$ be irreducible monic of degree $d$ with integer coefficients, and use only its own roots $t$. If $P\nmid Q$ with $Q$ integral, the arithmetic-geometric mean inequality gives
$$
 \sum_t |Q(t)/P'(t)|\ \ge\
 d\left(\frac{|\operatorname{Res}(P,Q)|}{|\operatorname{disc}(P)|}\right)^{1/d}
 \ \ge\ \delta(P):=d\,|\operatorname{disc}(P)|^{-1/d}.
$$
Thus bounded total weight in this unpadded setting implies bounded $\delta(P)$. [E. M. Matveev, 1996, Theorems 1 and 2, pp. 416–418](https://www.mathnet.ru/links/1929e9aa1387249f7b3ca302068bc0b6/mzm1729.pdf) studied this parameter. His first theorem gives a Dobrowolski-type estimate in terms of it when powers by primes do not lower the degree. This hypothesis holds for Salem numbers. If two conjugates had equal powers, an automorphism in the splitting field taking one of them to the Salem number would send the other to a distinct conjugate of the same modulus, which is impossible.

For clarity, the following direct argument is the one-prime case of Matveev's determinant method. Write $P_p$ for the monic integer polynomial with roots $t^p$, $p$ prime. In the Salem case these roots are distinct and disjoint from the roots of $P$, since a coincidence with a root of $P$ could be conjugated to a root of modulus $\lambda^p>\lambda$. We have $P_p\equiv P\bmod p$ by the Frobenius congruence for the elementary symmetric functions. Thus $|\operatorname{Res}(P,P_p)|\ge p^d$, by taking the norm of $P_p(t)=p((P_p-P)/p)(t)$. Also $|\operatorname{disc}(P_p)|\ge|\operatorname{disc}(P)|$, since the ratio is the square of a nonzero symmetric integral polynomial in the $t$'s given by the quotient of Vandermonde products. Applying Hadamard’s determinant inequality to the Vandermonde matrix of $PP_p$ gives
$$
 |\operatorname{disc}(P)|^2 p^{2d}
 \ \le\ |\operatorname{disc}(PP_p)|
 \ \le\ (2d)^{2d} M(P)^{(p+1)(4d-2)}.
$$
If $p>2\delta(P)$ this yields
$$
 \log M(P)\ge \frac{\log(p/(2\delta(P)))}{2(p+1)}.
$$
For bounded $\delta(P)$, choose a fixed prime larger than twice the bound. So the mere existence of a gap for bounded weights on the unpadded irreducible Salem polynomial already follows from the discriminant method, in fact with a stronger estimate. The point of the exponential-sum argument is that it also permits extra unit-circle frequencies, for example arbitrary cyclotomic padding in the $A_q$ construction. With such frequencies the restricted sum over the Salem conjugates need no longer consist of integral traces. One cannot apply the displayed resultant argument to that sum without an extra step.

No proof is supplied here that $q$ is bounded for a hypothetical sequence of Salem numbers tending to one. The example in degree 30 rules out the simplest unpadded monic interpolation strategy, while larger leading coefficients and arbitrary padding are still possible. A resolution limited to Salem numbers would still leave reciprocal polynomials having more than one growing conjugate.
