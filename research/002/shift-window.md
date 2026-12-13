[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Locating the first failed shift within a constant factor in probability

For a prime $p$ let $F(p)$ be the least $c\ge3$ with $c\equiv-p\bmod4$ for which $x=(p+c)/4$ has no completion
$$
 \frac4p=\frac1x+\frac1y+\frac1z,\qquad y,z\in\mathbb N.
$$
One may set $F(p)=+\infty$ if necessary. This note gives a quantitative location for $F(p)$ for typical primes.

Let $\beta$ be the unique root in $(0,1)$ of $1-\beta+\beta\log\beta=\beta\log3$. Put
$$
 \alpha=\beta\log3,\quad
 \rho=-\frac{\log\beta}{\log3},\quad
 \kappa=\frac1{2(1+\rho)},\qquad
 H_*(X)=(\log X)^\alpha(\log\log X)^\kappa .
$$
Thus $\alpha=0.33399765\ldots$, $0<\rho<2$ and
$$
 (1+\rho)\alpha=1-\beta,\qquad (1+\rho)\kappa=1/2.         \tag{1}
$$

**Theorem.** For a prime chosen uniformly in $(X/2,X]$, even in either fixed odd class modulo four, one has
$$
 \lim_{A\to\infty}\limsup_{X\to\infty}
 \Pr\big(F(p)<H_*(X)/A\ \text{or}\ F(p)>A H_*(X)\big)=0.    \tag{2}
$$
In the lower range, with probability tending to one in these limits, both Type I and Type II completions exist at **every** admissible $3\le c\le H_*/A$. In the upper range a failed shift can be found in $(A H_*/2,A H_*]$.

In particular $\log F(p)-\alpha\log\log p-\kappa\log\log\log p$ is bounded in probability. No limiting distribution is asserted. This describes the first failure among prescribed denominators. The Erdős–Straus problem itself requires just one success for each prime.

For the background on fixed denominators see [Dahan, Theorem 2.6 and Corollary 2.7](https://arxiv.org/pdf/2608.24035), [Jiang, Theorem 1.1 and (1.5)](https://arxiv.org/pdf/2609.09204#page=3) for the two separate divisor targets, and [Odd quadratic characters explain almost all failures of a prescribed Erdős–Straus denominator](https://hexagonmath.org/pdf/2612.00589v2). We use the divisor criterion and two standard sieve results stated below. The proof of (2) is independent of any asymptotic formula for the number of completions.

## 1. Setup

Write $L=\log X$, $t=\log L$, $H_*=L^\alpha t^\kappa$. Work throughout with $p$ in one odd class $a_0\bmod4$, and restrict $c\equiv-a_0\bmod4$. All our shifts have $3\le c\le L^{2/5}$ for sufficiently large $X$ at fixed $A$. Write $x=(p+c)/4$, so $(cx,p)=1$ and $(x,c)=1$. The identity
$$
 (cy-px)(cz-px)=p^2x^2
$$
shows that success is equivalent to at least one of the following two tests with $d\mid x^2$:
$$
 d/x\equiv-1\bmod c\quad(\text{Type II}),\qquad
 d\equiv-1/4\bmod c\quad(\text{Type I}).                    \tag{3}
$$
Indeed, the first factor is $pd$ when both factors have a single factor $p$, or can be chosen as $p^2d$ otherwise. Its residue must be $-px\bmod c$, which gives (3) since $4x\equiv p\bmod c$. The other factor then has the same required residue. Conversely each choice gives a completion by adding $px$ to the factors and dividing by $c$.

In the Type II test each prime factor of exponent $a$ in $x$ occurs with exponent from $-a$ to $a$ in the product being tested. In Type I the range is from $0$ to $2a$. In particular both allow exponent zero independently at each prime.

We use the [fundamental lemma of sieve theory, Corollary 19 in Tao's Notes 4](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/). In our applications it takes the following form. If the count imposing all local conditions indexed by primes of a squarefree $d$ is $M g(d)+r_d$ for multiplicative $g$, then the count avoiding all conditions below $z$ is
$$
 (1+O(e^{-s}))M\prod_{\ell<z}(1-g(\ell))
       +O\left(\sum_{d\le D,\ \mu^2(d)=1}|r_d|\right),
 \qquad s=\frac{\log D}{\log z}\ge1.                          \tag{4}
$$
We use $g(2)=0$ and $0\le g(\ell)\le3/\ell$ for odd primes, always bounded away from $1$. Thus the sieve dimension bound follows from Mertens' theorem with absolute constants. Letters $\ell,q$ denote primes where used in prime sums or products.

We also use the [Bombieri–Vinogradov theorem, Theorem 17 in Tao's Notes 3](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/). If $\Delta(m)$ is the maximum over primitive classes of the absolute discrepancy of their prime counts in $(X/2,X]$ from $\int_{X/2}^X du/\log u$ divided by $\varphi(m)$, then for any fixed $K,B>0$
$$
 \sum_{m\le X^{2/5}}\tau(m)^K\Delta(m)\ll_{K,B} X L^{-B}.       \tag{5}
$$
The version without divisor weights follows by partial summation, the prime number theorem for the ordinary mean and trivial treatment of prime powers. For the weighted version use Cauchy–Schwarz, $\Delta(m)\ll X\tau(m)/m$ in this range, and $\sum_{m\le X}\tau(m)^{2K+1}/m\ll_K L^{O_K(1)}$ by the Euler product.


## 2. A majorant for the factorization of $x$

Put $Y=L^{10}$ and $C(n)=n/\varphi(n)$. We give a probability upper bound that retains the contribution of the small prime factors. This precision will matter for the power of $t$ in (2).

For each shift we can discard primes of total probability $O(L^{-8})$ for which either a prime above $Y$ occurs twice in $x$, or the largest prime factor $q$ of $x$ is at most $X^{1/(\lfloor t^2\rfloor+1)}$. The first assertion follows by counting integers, using $O(X/Y+\sqrt X)$ and dividing by $\gg X/L$. For the second, put $V=X^{1/(\lfloor t^2\rfloor+1)}$, $\sigma=1-1/\log V$. The integer count is at most
$$
 X^\sigma\prod_{\ell\le V}(1-\ell^{-\sigma})^{-1}
       \le X\exp(-t^2+O(t)),
$$
by $\ell^{1/\log V}\le e$ and Mertens' theorem.

Write $x=vq$, and group the remaining primes by
$$
 W^{\,j/(j+1)}<q\le W,\qquad
 W=X^{1/j},\qquad 1\le j\le\lfloor t^2\rfloor.
$$
Here $W$ depends on $j$. For any fixed $v$ and any given unit class $u\bmod c$ for $q$, the number of possibilities for $q$ such that $4vq-c$ is prime in the stated interval is
$$
 \ll \frac{X}{v\varphi(c)L^2}\,(j+1)^2 C(c)^2 C(v)^2.       \tag{6}
$$
In fact let $T=X/v$, so $T\ge X^{1/(j+1)}$ whenever the count is nonzero. Sieve the progression $q\equiv u\bmod c$, $q\le T$, against the roots of $q$ and $4vq-c$ at primes below $X^{1/(10(j+1))}$ not dividing $2cv$. The two roots are distinct. Neither prime being counted can equal a sieving prime. In (4) take level $D=X^{1/(3(j+1))}$ and use the counting error at most $2^{\omega(d)}$ on each squarefree $d$. This gives a total error $O(D\log(2D))$, negligible here. The product is $\ll (j+1)^2 C(c)^2 C(v)^2/L^2$ since $1-2/\ell\le (1-1/\ell)^2$. This gives (6).

### The weighted model

Write $b_\ell=(1-1/\ell)^{-2}$ and $z_\ell=\ell^{-1+1/\log W}$. Define a random $v$ by independent prime exponents $\nu_\ell$ at $\ell\le W$. At $\ell\le Y$ use weights
$$
 w_\ell(0)=1,\qquad w_\ell(k)=b_\ell z_\ell^k\quad(k\ge1)
$$
normalized to total probability one. At larger primes $\ell\le W$ use the same weights restricted to $k=0,1$. Use an additional independent uniform residue $u$ in the unit group $G=(\mathbb Z/c\mathbb Z)^\times$ for $q$. In a test on the factorization, $u$ is a formal extra prime of exponent one.

The normalization factor for $v$ is $\ll\log W=L/j$, since
$$
 \sum_{\ell\le W}\frac{\ell^{1/\log W}-1}{\ell}
    \ll \frac1{\log W}\sum_{\ell\le W}\frac{\log\ell}{\ell}\ll1. \tag{7}
$$
For any event under consideration it suffices to find a condition $\mathcal E$ on these formal factors which is necessary for that event in the original range. We take all such conditions to require $(v,c)=1$. By (6), the probability of the original event is at most
$$
 O(L^{-8})+O\left(C(c)^2
            \sum_{j\le t^2} j e^{-j}\,\Pr_j(\mathcal E)\right),       \tag{8}
$$
where $\Pr_j$ means probability in this model. Indeed $v\ge X/(8W)$ in the original range, so $1\ll e^{-j}v^{1/\log W}$. Multiply the bound (6) by this majorant, sum over $v$ and $u$, and divide by $\gg X/L$. Extending the sums in the formal model uses nonnegativity. The factor $(j+1)^2/j$ is $O(j)$.

### The larger prime factors in the model

Let $U=\prod_{\ell\le Y}\ell^{\nu_\ell}$. The residues of the remaining factors of $v$ may be replaced, at cost $O(1/Y)$ in probability, by $R$ independent residues $g_i$ in $G$, drawn after sampling
$$
 R\sim{\rm Poisson}(\lambda_j),\qquad
 \lambda_j=\sum_{Y<\ell\le W} b_\ell z_\ell
           =t-\log j-\log t+O(1).
$$
A single $g_i$ is the residue of a prime $\ell\in(Y,W]$ sampled with weight $b_\ell z_\ell$. Indeed replacing the Bernoulli factors by independent Poisson counts of these means costs $O(\sum_{\ell>Y}\ell^{-2})$ in total variation, and (7) gives the mean formula. We apply this replacement to probabilities of events before bounding them by any unbounded quantity.

Two uniform estimates for this residue law suffice. Write $N=|G|=\varphi(c)$. Then
$$
 \Pr(g_i=a)\ll1/N,\qquad
 \Re\mathbb E\chi(g_i)\le O(1/t)\quad(\chi\ne1).                 \tag{9}
$$
For the first, the bound $\pi(y;c,a)\ll y/(\varphi(c)\log y)$ for $y\ge Y$ follows by the Brun–Titchmarsh inequality, or by applying (4) to a single progression with $c\le y^{1/10}$, level $y^{1/3}$ and sifting limit $y^{1/10}$. Partial summation and $b_\ell z_\ell\ll1/\ell$ give the assertion since $\lambda_j\asymp t$.

For the second, (7) reduces the question to
$$
 \sum_{Y<\ell\le W}\frac{\Re\chi(\ell)}{\ell}\le O(1).          \tag{10}
$$
We include the argument since the one-sided estimate avoids a uniform prime number theorem in a short range. We may use the inducing primitive character $\psi$ of conductor $d\le c$, since $Y>c$. For $T\ge3$ the Euler product gives
$$
 \log|L(1+1/\log T,\psi)|
 =\sum_{\ell\le T}\frac{\Re\psi(\ell)}{\ell}+O(1).
$$
Indeed higher powers contribute a bounded amount, the change in weights below $T$ costs $O(1)$ as in (7), and the tail above $T$ costs $O(1)$ by partial summation using $\pi(y)\ll y/\log y$.

For $1<\sigma\le2$, $\Re(L'/L)(\sigma,\psi)\ge-\tfrac12\log d-O(1)$ by the Hadamard logarithmic derivative, as in [Zaman, Lemmas 2.2–2.3](https://arxiv.org/pdf/1502.05679#page=7) specialized to the rational field. For clarity, form the product of the completed functions for $\psi$ and $\overline\psi$ centered at $1/2$. By the [functional equation](https://dlmf.nist.gov/25.15) this is an even entire function of order one. Pairing its zeros $z,-z$ in the Hadamard product removes the linear exponential factor by evenness. At real $u=\sigma-1/2>1/2$, the logarithmic derivative has nonnegative real part, as each zero has real part at most $1/2$ and $\Re(1/(u-z))\ge0$. The paired series converges and a central zero gives a nonnegative contribution as well. Removing the two gamma and conductor factors gives the stated bound. Integrating between $1+1/\log W$ and $1+1/\log Y$ proves (10), since $\log d\le\log Y$. This proves (9).


## 3. No failures far below the threshold

We apply (8) to the failure of either individual test in (3). We may set the exponent of $q$ to zero in the product being tested. We will also use just a portion of the small factor $U$.

### Retaining the small factors

For $c\ge L^{1/4}$ select a divisor $U_0$ of $U$ with $U_0^2<c$, so that, writing $s=\tau(U_0^2)$, one has
$$
 \mathbb E_j s^{-\rho}\ll t^{-(1-\beta)}.                     \tag{11}
$$
This selection can be made from $U$ before sampling $R$ or the $g_i$. For smaller $c$ we simply use $U_0=1$.

Here are details. For $1\le k\le\lfloor t/4\rfloor$ let $V_k=\exp(t/k)$ and $U_k=\prod_{\ell\le V_k}\ell^{\nu_\ell}$. Use the first $k$ with $U_k^2<c$, choosing $U_0=1$ if none exists. The independent small-factor laws give
$$
 \mathbb E_j\tau(U_k^2)^{-\rho}\ll (t/k)^{-(1-\beta)}.         \tag{12}
$$
Indeed at each prime the relative weight for exponent one is multiplied by $3^{-\rho}=\beta$. The local mean is
$$
 1-\frac{1-\beta}{\ell}
    +O\left(\ell^{-2}+\frac{\ell^{1/\log W}-1}{\ell}\right),
$$
and Mertens' theorem and (7) apply. The same bound in (12) holds with the extra factor $U_{k-1}^{(k-1)/t}$ inside the expectation when $k\ge2$. To see this, at primes $\ell\le V_{k-1}$ the change in first powers has sum $O(1)$ as in (7) with $V_{k-1}$ in place of $W$. Higher powers have bounded total contribution since $(k-1)/t\le1/4$ and $1/\log W=o(1)$.

For selection at $k\ge2$ we have $\log U_{k-1}\ge(\log c)/2\ge t/8$. Thus the contribution from that $k$ is $\ll e^{-(k-1)/8}(t/k)^{-(1-\beta)}$. If no $k$ works, $\log U_{\lfloor t/4\rfloor}\ge t/8$, of probability $O(e^{-c_0 t})$ for some absolute $c_0>0$ by the same moment estimate without the divisor weight. Summation gives (11).

Conditional on $U$ coprime to $c$, the small part of either test using $U_0$ has $s$ distinct residues, since the divisors of $U_0^2$ are distinct modulo $c$. Denote their uniform distribution by $\nu$, translating by $U_0^{-1}$ in the signed test. Its Fourier coefficients $F_\chi=\sum_{a\in G}\nu(a)\chi(a)$ satisfy
$$
 |F_\chi|\le1,\qquad \sum_\chi |F_\chi|^2=N/s.                 \tag{13}
$$

### Two independent factors probe the missing residues

Suppose first $2\le R\le10t$. Take the products from the small part and the first $R-2$ residues $g_i$, using independent uniform exponents from $\{-1,0,1\}$ or $\{0,1,2\}$ as appropriate. For the realized residues let $\theta$ be the fraction of $G$ missing from the support of this distribution. By Parseval,
$$
 \theta\le \sum_{\chi\ne1}|F_\chi|^2
                 \prod_{i=1}^{R-2} h(\chi(g_i))^2,\qquad
 h(z)=(1+z+\overline z)/3.                                  \tag{14}
$$
Indeed each missing residue contributes $1/N$ to the mean squared relative error from uniformity. The two exponent sets give local Fourier coefficients of the same absolute value.

If the target fails, dividing it by $g_{R-1}$ or by $g_R$ must in **both** cases give a missing residue, since exponent one is allowed on either of those factors with exponent zero on the other. Conditional on the earlier choices, (9) bounds this probability by $O(\theta^2)$.

We bound the expected square of (14), given $R,U$. There are $L^{o(1)}$ characters of order at most four, since the number of characters of order dividing any fixed $d$ is at most $d^{\omega(c)}$ for odd $c$, and $\omega(c)!\le c$. For a nontrivial character,
$$
 \mathbb E h(\chi(g_i))^2\le 5/9+O(1/t).
$$
Indeed the Laurent polynomial $h^2$ has nonnegative coefficients and the terms giving the principal character have total coefficient at most $5/9$, attained at order two. All others are bounded above using the real-part estimate (9), pairing conjugate terms. Each product in (14) is at most one. Thus the squared sum for these low orders has expectation at most $L^{o(1)}(5/9)^R$, since $R\le10t$.

For two characters $\chi,\psi$ of orders exceeding four,
$$
 \mathbb E h(\chi(g_i))^2h(\psi(g_i))^2
       \le 1/9+O(1/t)
$$
unless $\chi^a\psi^b=1$ for some nonzero $a,b$ with $|a|,|b|\le2$. Outside these exceptions only the constant terms contribute to the principal coefficient. There are at most $N L^{o(1)}$ exceptional ordered pairs, since a character has at most $2^{\omega(c)}$ square roots. For these pairs Cauchy–Schwarz bounds the mean by $19/81+O(1/t)$, as the constant coefficient of $h^4$ is $19/81$ and the character orders exceed four.

By (13), squaring (14) and using independence therefore bounds the conditional failure probability by
$$
 \ll \min\big(1,(N/s)^2 9^{-R}\big)
  + L^{o(1)}\big((5/9)^R + N(19/81)^R\big).                    \tag{15}
$$
We used $(a+O(1/t))^{R-2}\ll_a a^R$ for the fixed positive bases and $R\le10t$. This bound also suffices for $R<2$, after increasing the absolute constant, since $s\le N$. The probability $R>10t$ is $O(L^{-10})$ by the Poisson tail bound.

### Averaging the first term

For $R$ Poisson of mean $\lambda_j$ and $B>0$,
$$
 \mathbb E\min(1,B^2 9^{-R})
   \ll t^{-1/2} B^\rho\exp(-(1-\beta)\lambda_j).               \tag{16}
$$
In fact $\min(1,x^2)\le x^\rho e^{-\min(\rho,2-\rho)|\log x|}$. With $x=B3^{-R}$, weighting the Poisson probabilities by $\beta^R$ gives $\exp(-(1-\beta)\lambda_j)$ times probabilities at mean $\beta\lambda_j$. Their maximum is $O(t^{-1/2})$ by Stirling's formula, since $\lambda_j\sim t$ uniformly. The sum of the remaining exponential factors over integer $R$ is bounded independently of $B$.

We use the restriction $(U,c)=1$ as an indicator. After obtaining (15) for each coprime $U$, we drop the indicator when averaging the nonnegative upper bound, without dividing by the probability of coprimality. By (11), (15), (16) and the formula for $\lambda_j$, the model failure probability for $c\ge L^{1/4}$ is bounded by
$$
 \ll j^{1-\beta} t^{-1/2} c^\rho L^{-(1-\beta)}
   +L^{-4/9+o(1)}+cL^{-62/81+o(1)}.                          \tag{17}
$$
The last two terms use the Poisson generating function. For smaller $c$ we lose a factor $t^{1-\beta}$ in the first term.

For every fixed $a>0$, $\sum_{n\le u}C(n)^a\ll_a u$. This follows by expanding the product of $1+((1-1/\ell)^{-a}-1)$ over primes dividing $n$, since the extra terms are $O_a(1/\ell)$. Inserting (17) into (8) and summing over admissible $c\le H_*/A$, the two error terms tend to zero since $\alpha<4/9$ and $2\alpha<62/81$. The shifts $c<L^{1/4}$ also contribute $o(1)$ by $1/4<\alpha$. The main contribution is
$$
 \ll t^{-1/2}L^{-(1-\beta)}(H_*/A)^{1+\rho}=A^{-(1+\rho)}
$$
by (1). This proves the lower side of (2) for both tests.


## 4. Finding shifts with unusually few factors

Set $H=A H_*$ for fixed $A>1$ and let $\mathcal C$ be all admissible shifts in $(H/2,H]$. Thus $|\mathcal C|\sim H/8$. The use of all these shifts, including composite ones, matters for the power of $t$.

Take two large fixed integers $D_0,g$, each at least $20$, to be chosen before $A$. For each $c$ record the primes
$$
 D_0<\ell\le z=X^{1/g},\qquad \ell\mid x_c,\qquad x_c=(p+c)/4.
$$
Write $R_c$ for their number and $d_c$ for their product. Set
$$
 r=\left\lfloor \beta t+\frac{\kappa\log t}{\log3}\right\rfloor.
$$
We count candidate shifts with $R_c\le r$ and $d_c\le X^{1/8}$. Put
$$
 \lambda=\sum_{D_0<\ell\le z}\frac1{\ell-1}
            =t+O_{D_0,g}(1),\qquad
 P_0=\Pr({\rm Poisson}(\lambda)\le r).
$$
Stirling's formula and the ratio of successive terms give
$$
 P_0\asymp_{D_0,g} H_*^{-1}.                                 \tag{18}
$$
Indeed the logarithm of the last probability mass is
$-\alpha t+(\rho\kappa-1/2)\log t+O_{D_0,g}(1)$, and (1) gives $\rho\kappa-1/2=-\kappa$.

### A relative comparison for a pair of shifts

For one or two distinct shifts, use a comparison model choosing independently at each recorded prime in the range $(D_0,z]$ a uniform nonzero residue for $p$. Record exactly those shifts for which the residue equals $-c\bmod\ell$. For any event defined by the exact record and requiring each $d_c\le X^{1/8}$, its true probability equals
$$
 (1+O(e^{-g/8}))\Pr_{\rm model}(\text{event})+O_B(L^{-B})       \tag{19}
$$
for arbitrary fixed $B$. The multiplicative error has an absolute constant.

To verify this, first fix a compatible record. Let $d$ be the product of the primes occurring in at least one of the recorded lists. Then $d\le X^{1/4}$, and the record prescribes a primitive class modulo $4d$, also respecting $a_0\bmod4$. At each prime of $(D_0,z]$ not dividing $d$, exclude the distinct nonzero residues $-c$ for the shifts in use. There are $b_\ell'\le2$ such residues, giving sieve density $b_\ell'/(\ell-1)$. Apply (4) with level $X^{1/8}$ to the primes in the specified class. The main mass before sifting is $\int_{X/2}^X du/\log u$ divided by $\varphi(4d)$. The product after sifting is exactly the model avoidance probability at the unrecorded primes. Here and below a strict endpoint in (4) can be replaced by including the prime at that endpoint, or by increasing the sifting limit infinitesimally.

For a squarefree sieve divisor $e\le X^{1/8}$ the discrepancy is at most $2^{\omega(e)}\Delta(4de)$, since each prime of $e$ requires a choice of one of at most two classes. Summing over records and sieve divisors costs only a fixed divisor weight in (5), as each prime of $de$ is designated either recorded, with at most two possible nonzero classes, or a sieve prime, again with at most two choices. We have $4de\le4X^{3/8}\le X^{2/5}$ eventually. Normalization by the prime count in the class $a_0$ proves (19).

### Single and pair probabilities in the comparison model

For one shift, each eligible prime $\ell\nmid c$ is recorded independently with probability $p_\ell=1/(\ell-1)$. Removing primes dividing $c$ can only help both candidate conditions. To give a lower bound, use the larger experiment including all the primes of $(D_0,z]$. For any $k\le r$ the probability of exactly $k$ records in that experiment equals
$$
 \prod_\ell(1-p_\ell)\frac{\mu^k}{k!}
    \Pr(\text{the }k\text{ draws are distinct}),\qquad
 \mu=\sum_\ell\frac{p_\ell}{1-p_\ell},
$$
where the draws are independent, with weights proportional to $p_\ell/(1-p_\ell)$. We have $\mu=\lambda+O(1/D_0)$ and $\sum_\ell p_\ell^2\ll1/D_0$. The probability of a collision is $O(k^2/(D_0\mu^2))=O(1/D_0)$, so the count probability is $(1+O(1/D_0))$ times the Poisson probability of mean $\lambda$. Conditional on $k$ records, their product has expected logarithm $O(\log z)$, since before conditioning on distinctness it is
$$
 \frac{k}{\mu}\sum_\ell\frac{p_\ell\log\ell}{1-p_\ell}
       \ll\log z.
$$
Thus the product restriction loses at most an $O(1/g)$ fraction by Markov's inequality. Each shift has model candidate probability at least $(1-O(1/D_0+1/g))P_0$.

For two distinct shifts $c,c'$ ignore the product restrictions and all primes dividing $cc'(c-c')$. On each remaining prime the two possible records are disjoint, each with probability $p_\ell$. Put
$$
 B(c,c')=\sum_{\substack{D_0<\ell\le z\\\ell\mid cc'(c-c')}}p_\ell.
$$
The probability of $k,l\le r$ respective records in the reduced experiment is bounded by
$$
 e^{-2\lambda+2B(c,c')}
 \frac{(\lambda+O(1/D_0))^{k+l}}{k!\,l!}.
$$
Indeed the no-record product is at most the exponential factor, and dropping distinctness in the expansion gives weights $p_\ell/(1-2p_\ell)$ whose sum is at most $\lambda+O(1/D_0)$. Thus the joint candidate probability is at most
$$
 (1+O(1/D_0))e^{2B(c,c')}P_0^2.                        \tag{20}
$$

The average of $e^{2B(c,c')}$ over distinct pairs is at most $1+O(1/D_0)$. To see this, for an integer $n\ne0$ take
$$
 b(n)=\prod_{\substack{\ell\mid n\\\ell>D_0}}e^{6/(\ell-1)}.
$$
Expanding the product shows $\sum_{n\le H}(b(n)-1)\ll H/D_0$, the sum over positive integers, by $\prod_{\ell>D_0}(1+O(1/\ell^2))=1+O(1/D_0)$. This gives the same mean bound for $b(c)-1$, $b(c')-1$ and $b(c-c')-1$ since each nonzero difference arises $O(H)$ times. Hölder's inequality proves the claim.

### Concentration from below

Let $M(p)$ count candidates. By (19), the single-shift estimate, (20) and averaging over pairs, for $m_0=|\mathcal C|P_0$ and $\epsilon_0=1/D_0+1/g+e^{-g/8}$ we have
$$
 \mathbb E M\ge(1-O(\epsilon_0)-o(1))m_0,\qquad
 \mathbb E M(M-1)\le(1+O(\epsilon_0)+o(1))m_0^2.
$$
Here $m_0\asymp_{D_0,g}A$. These imply
$$
 \Pr(M<m_0/2)\ll \epsilon_0+O_{D_0,g}(1/A)+o(1)              \tag{21}
$$
for $A$ sufficiently large. Indeed expand $\mathbb E(M-m_0)^2$ and use the lower bound on $\mathbb E M$ with its negative coefficient $1-2m_0$. The constants on $\epsilon_0$ are absolute. All $o(1)$ terms here tend to zero at fixed $D_0,g,A$ as $X$ tends to infinity.


## 5. Few candidates can be successful

We prove that the expected number of successful candidates among $\mathcal C$ is $O_{D_0,g}(1)+o(1)$, with the main bound independent of $A$.

Use the upper model of Section 2, keeping the formal factor $u$ for the removed prime $q$. Set
$$
 S=\#\{\ell>D_0:\ell\mid U\}.
$$
Each candidate necessarily has
$$
 S+R\le r+g,                                               \tag{22}
$$
since at most $g$ distinct primes above $X^{1/g}$ can divide $x\le X$. In (22) the omitted $q$ is simply ignored. The model only needs this necessary condition, so we discard the extra product restriction from Section 4.

For the small factor one has uniformly in $j$
$$
 \begin{aligned}
 \mathbb E_j\beta^S &\ll_{D_0} t^{-(1-\beta)},\\
 \mathbb E_j\big[\beta^S 3^{-S}\tau(U^2)\big]
     &\ll_{D_0} t^{-(1-\beta)},\\
 \mathbb E_j\big[\beta^S U^{1/\log Y}\big]
     &\ll_{D_0} t^{-(1-\beta)},\\
 \mathbb E_j\tau(U^2)&\ll t^2.
 \end{aligned}                                             \tag{23}
$$
For the first two bounds, each prime $\ell>D_0$ up to $Y$ contributes $1-(1-\beta)/\ell$ up to a summable $O(\ell^{-2}+(\ell^{1/\log W}-1)/\ell)$, as in (12). For the third the additional weights in first powers cost only a bounded factor by (7) for $Y$, and higher powers still have bounded total contribution. The last bound follows from local factors $1+2/\ell$ up to the same summable errors.

By the Poisson law and the maximum mass estimate at mean $\beta\lambda_j$,
$$
 \Pr_j(R\le r+g-S\mid U)
   \ll_g t^{-1/2}\beta^{-r}e^{-(1-\beta)\lambda_j}\beta^S
   \ll_g \frac{j^{1-\beta} t^{1-\beta}}{H_*}\,\beta^S.        \tag{24}
$$
Indeed, express the original probabilities as $\beta^{-k}e^{-(1-\beta)\lambda_j}$ times probabilities at the new mean, and sum the geometric bound up to $k=r+g-S$. The second inequality follows by (1).

### Products involving a large residue

For $d_0\mid U^2$, the two target equations are
$$
 \frac{d_0}{U}\prod_{i=1}^{R+1}g_i^{a_i}=-1,\quad
      a_i\in\{-1,0,1\},\qquad
 4d_0\prod_{i=1}^{R+1}g_i^{b_i}=-1,\quad b_i\in\{0,1,2\}
$$
in $G$, with $g_{R+1}=u$. We always require $(U,c)=1$. For any assignment with an exponent $1$ or $-1$, the probability of hitting the target is $O(1/\varphi(c))$ by conditioning on the other residues and using (9). With at least one exponent $2$ and all others in $\{0,2\}$, this bound becomes $O(2^{\omega(c)}/\varphi(c))$ since $c$ is odd.

Therefore the probability of (22) and a hit using at least one nonzero exponent is at most a constant times
$$
 \frac{j^{1-\beta} t^{1-\beta}}{H_*\varphi(c)}
 \left(3^{r+g+1}\mathbb E_j[\beta^S 3^{-S}\tau(U^2)]
 +2^{\omega(c)}\,2^{r+g+1}\mathbb E_j\tau(U^2)\right),       \tag{25}
$$
where the constant can depend on $g$. Here we used the number of assignments for each fixed $U$ on the event $R\le r+g-S$, followed by (24). Since $3^r\le H_*$ and $2^{\omega(c)}(2/3)^r=L^{-\beta\log(3/2)+o(1)}$, (23) bounds (25) by $O_{D_0,g}(j^{1-\beta}/\varphi(c))$.

In (8) the sum of these bounds over $c\in\mathcal C$ is $O_{D_0,g}(1)$, since $\sum_{H/2<c\le H} C(c)^2/\varphi(c)\ll1$ by the bounded mean of $C(c)^3$.

### Products using only the small factors

If every exponent above is zero, a hit requires $c\mid d_0+U$ or $c\mid4d_0+1$. The law of $U$ for fixed $j$ is common to all shifts. We use this to sum over $c$ first.

When $\log U> t\sqrt{\log t}$ we use (24) and the third estimate in (23) to see that this case has probability at most
$$
 \ll_{D_0,g}\frac{j^{1-\beta}}{H_*}\exp(-\sqrt{\log t}/10)
$$
together with (22). After (8) this contributes $o(1)$ summed over $\mathcal C$, for fixed $A$.

For $\log U\le t\sqrt{\log t}$ the number of possible $c$, for that $U$, is at most
$$
 \sum_{d_0\mid U^2}\big(\tau(d_0+U)+\tau(4d_0+1)\big)=L^{o(1)}.
$$
This follows uniformly by the elementary divisor bound $\tau(n)\le\exp(O(\log(2n)/\log\log(3n)))$. Even weighting by $C(c)^2$ preserves $L^{o(1)}$. Thus summing first over $c$ and then using (24) gives a negligible contribution in (8), since $H_*=L^{\alpha+o(1)}$. The errors in (8) and the Poisson approximation are negligible after summing as well. This completes the bound on successful candidates.

## 6. Combining the estimates

By (18) and (21), apart from probability $O(\epsilon_0)+O_{D_0,g}(1/A)+o(1)$ there are at least $m_0/2$ candidates, with $m_0\asymp_{D_0,g}A$. By Section 5 and Markov's inequality, the probability of at least $m_0/2$ successful candidates is $O_{D_0,g}(1/A)+o(1)$. Hence the probability of no failure in $(A H_*/2,A H_*]$ is bounded by the same combined errors. First let $X$ tend to infinity at fixed $D_0,g,A$, then let $A$ grow, and finally let $D_0,g$ grow. This proves the upper side of (2). The bound in Section 3 gives its lower side.
