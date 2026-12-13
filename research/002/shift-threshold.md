[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# The threshold for completing every small Erdős–Straus denominator

Write $L=\log X$ and let $\beta_*$ be the unique root in $(0,1)$ of
$$
 1-\beta+\beta\log\beta=\beta\log3 .
$$
The left side decreases from $1$ to $0$ while the right side increases. Put
$$
 \alpha_*=\beta_*\log3=0.3339976579\ldots .
$$

For a prime $p$ and a positive integer $c\equiv-p\bmod4$, put $x_c=(p+c)/4$. The shift $c$ succeeds if there are positive integers $y,z$ with
$$
 \frac4p=\frac1{x_c}+\frac1y+\frac1z .
$$

**Theorem.** Fix $\alpha>0$ with $\alpha\ne\alpha_*$. There is an $\eta>0$ such that, apart from $O_\alpha(X/(\log X)^{1+\eta})$ primes $p\le X$, the following conclusions hold.

* If $\alpha<\alpha_*$, **all** shifts $3\le c\le L^\alpha$, $c\equiv-p\bmod4$, succeed. In fact for each of those shifts and **every** unit $a\bmod c$,
  $$
  \#\{d\mid x_c^2:d\equiv a\bmod c\}
   =\frac{\tau(x_c^2)}{\varphi(c)}\big(1+O_\alpha(L^{-\eta})\big).     \tag{1}
  $$
  Consequently the unordered Type I and Type II counts with this prescribed denominator are, respectively,
  $$
  \frac{\tau(x_c^2)}{\varphi(c)}\big(1+O_\alpha(L^{-\eta})\big),
  \qquad
  \frac{\tau(x_c^2)}{2\varphi(c)}\big(1+O_\alpha(L^{-\eta})\big).
  $$
* If $\alpha>\alpha_*$, at least $L^\eta$ **prime** shifts $L^\alpha/2<c\le L^\alpha$, $c\equiv-p\bmod4$, fail. At each of these shifts there is no completion of either type.

In particular the least failing admissible shift $c\ge3$ has size $(\log p)^{\alpha_*+o(1)}$ in probability over primes. This is a threshold for simultaneous coverage. It does not imply that any prime lacks a solution for every choice of the first denominator. We make no assertion at equality in the threshold.

For background see [Dahan, Theorem 2.6 and Corollary 2.7](https://arxiv.org/pdf/2608.24035) on prescribed denominators, [Jiang, Theorem 1.1 and (1.5)](https://arxiv.org/pdf/2609.09204#page=3) for the exact divisor counts following Bradford, and [Odd quadratic characters explain almost all failures of a prescribed Erdős–Straus denominator](https://hexagonmath.org/pdf/2612.00589v2) on fixed shifts. The key distinction in the growing range is that the number of medium-sized prime factors has a lower tail. Conditional on $R$ such factors, their signed products have $3^R$ choices. Joint approximation for a pair of shifts locates shifts having unusually few such choices. The upper half of the threshold requires controlling the two actual targets even when few choices are available.

## 1. The two targets

We discard $p\le\sqrt X$, and assume $X$ large so that $c<p$ in our range. Write $x=x_c$. Then $(c,px)=1$, $p\nmid x$, and the completion equation is
$$
 (cy-px)(cz-px)=p^2x^2
$$
with positive factors. Either both factors have a single factor $p$, or exactly one is divisible by $p^2$. Writing the first factor as $p d$ or $p^2d$ respectively, with $d\mid x^2$, gives the two targets
$$
 d\equiv-x\bmod c\quad\text{(Type II)},\qquad
 4d\equiv-1\bmod c\quad\text{(Type I)}.                             \tag{2}
$$
In the second case we used $4x\equiv p\bmod c$. In either case the second factor then has the required residue automatically. Type II pairs $d$ with $x^2/d$, without a fixed point since $c\nmid2x$. Type I chooses the unique factor divisible by $p^2$. Type I has exactly one denominator divisible by $p$, Type II has two. Both $y,z$ exceed $px/c>x$. This proves the claimed counts from (1).

## 2. Prime factors in one or two shifts

Put
$$
 t=\log L,\qquad Y=\exp(L^\delta),\qquad Z=\exp(L/t^2),
 \qquad \lambda=\log\log Z-\log\log Y=(1-\delta)t-2\log t,
$$
where $0<\delta<1$ is fixed. Call primes in $(Y,Z]$ medium. Work separately with primes $p\in(\sqrt X,X]$ in either odd class $a_0\bmod4$, with the uniform probability measure. Consider any one or two distinct shifts $c_i\le L^\alpha$ with $c_i\ge3$ and $c_i\equiv-a_0\bmod4$. Record for each shift the multiset of residues modulo $c_i$ of the distinct medium primes dividing $x_{c_i}$.

**Approximation lemma.** For any fixed $A>0$, the law of these multisets has total variation distance $O_{A,\alpha,\delta}(L^{-A})$ from the following independent models, one per shift. Sample $R_i$ from a Poisson distribution of mean $\lambda$, then draw $R_i$ independent uniform elements of $(\mathbb Z/c_i\mathbb Z)^\times$.

**Proof.** We first compare the set of all occurring pairs $(\ell,i)$, with $\ell$ medium and $\ell\mid x_{c_i}$, to a model making an independent choice at each $\ell$. Each possible index $i$ has probability $1/(\ell-1)$ and the remaining probability gives no mark. The relevant residue classes $p\equiv-c_i\bmod\ell$ are distinct and nonzero since $\ell>Y$.

Here are details justifying total variation. Write $S$ for the set of marks, and let $F$ be any function on sets with values in $[0,1]$. By inclusion-exclusion $F(S)=\sum_{T\subseteq S}f(T)$ with $|f(T)|\le2^{|T|}$. Truncate at $|T|<k$, where $k=\lceil C_A t\rceil$ for a sufficiently large constant. The absolute truncation error is bounded by
$$
 (1+3^k)\binom{|S|}{k},
$$
using $\binom{n}{j}\le\binom{n}{k}\binom{k}{j}$ when $j\le k\le n$. For the independent model,
$$
 \mathbb E\binom{|S|}{k}\le\frac{(2t+O(1))^k}{k!}.
$$
Thus the expected truncation error is $O(L^{-A})$ there.

For the comparison of the truncated sum and of the $k$th binomial moment, each compatible $T$ with $|T|\le k$ specifies one primitive class modulo $4d$, where $d$ is the product of its primes. The model probability is $1/\varphi(d)$. There are at most $2^k$ compatible assignments at a given $d$, and
$$
 d\le Z^k=X^{O_A(1/t)}\le X^{1/3}
$$
eventually. The [Bombieri–Vinogradov theorem](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) bounds, for any fixed $B$, the sum over odd $d\le X^{1/3}$ of the maximum discrepancy in these primitive classes from the progression count in $a_0\bmod4$ divided by $\varphi(d)$ by $O_B(X L^{-B})$. This formulation follows by partial summation, the prime number theorem in the fixed class $a_0\bmod4$ and $\sum_{d\le X}1/\varphi(d)\ll\log X$. The omitted primes below $\sqrt X$ cost $O(X^{5/6})$ even trivially. Dividing by the number of primes in the experiment and paying the coefficients, assignment counts and $1+3^k$ costs only $L^{O_A(1)}$ times $X^{-1}$. Taking $B$ large proves the comparison for arbitrary $F$.

At each medium prime the independent choice can be replaced by independent Poisson counts of mean $1/(\ell-1)$ for the possible indices, with error $O(1/\ell^2)$ in total variation, by expanding the probabilities of zero and one mark. The summed error is $O(1/Y)$. Summing these counts separately for each residue and index gives independent Poisson variables. Uniformly for each unit $u\bmod c$,
$$
 \sum_{\substack{Y<\ell\le Z\\\ell\equiv u\bmod c}}
            \frac1{\ell-1}
  =\frac{\lambda}{\varphi(c)}+O_{A,\delta,\alpha}(L^{-A})              \tag{3}
$$
with arbitrary precision $A$, where $\ell$ runs over primes. This follows by partial summation from the [Siegel–Walfisz theorem, Theorem 5.4](https://arxiv.org/pdf/1403.4085#page=12), since $c\le(\log Y)^{\alpha/\delta}$. The change to $1/\ell$ costs $O(1/Y)$. The same estimate applies on $(Z,X]$ with mean $\log\log X-\log\log Z=2\log t$ in place of $\lambda$.

Changing a Poisson mean costs at most its absolute change in total variation, by adding an independent Poisson variable of the difference. Increasing $A$ in (3) covers the sum over all residues. Independent Poisson counts of equal means are exactly the stated model, by conditioning on their total. This proves the lemma.

We may discard any primes $p$ with $\ell^2\mid x_c$ for some $\ell>Y$ and some admissible $c\le L^\alpha$. Even counting integers, their number is
$$
 \ll L^\alpha(X/Y+\sqrt X)\ll_A X L^{-A}.
$$
Finally, for each fixed $0<\beta<1-\delta$ and $R$ Poisson of mean $\lambda$, Stirling's formula and the ratio of successive probabilities give
$$
 P_\beta:=\Pr(R\le\beta t)=L^{-I_\delta(\beta)+o(1)},\qquad
 I_\delta(\beta)=1-\delta-\beta+\beta\log\frac\beta{1-\delta}.
 \tag{4}
$$


## 3. Below the threshold

Assume $\alpha<\alpha_*$. Choose $\beta<\beta_*$ with $\beta\log3>\alpha$, then choose $\delta>0$ small enough that
$$
 \beta<1-\delta,\qquad I_\delta(\beta)>\alpha,\qquad
 \tfrac49(1-\delta)>\alpha.
$$
This is possible since $I_0(\beta_*)=\alpha_*$ and $\alpha_*<4/9$. By (4), the approximation lemma and a union bound, the probability of some shift having fewer than $\beta t$ medium factors is $O(L^{-\eta})$ for some $\eta>0$. We will decrease $\eta$ as necessary.

For one shift write $G=(\mathbb Z/c\mathbb Z)^\times$, $N=|G|$. In the model let $g_1,\dots,g_R$ be the uniform elements. For a fixed list, consider the distribution of
$$
 \prod_{i=1}^R g_i^{\varepsilon_i},
 \qquad \varepsilon_i\ \text{independent and uniform in }\{-1,0,1\}.
$$
By character orthogonality the relative error of its mass at $a\in G$ from $1/N$ is
$$
 E(a)=\sum_{\chi\ne1}\overline{\chi(a)}
                \prod_{i=1}^R h(\chi(g_i)),\qquad
 h(z)=\frac{1+z+\overline z}{3}.
 \tag{5}
$$
If the absolute error in this relative sense is at most $\epsilon$ everywhere, the bound is preserved under convolution with any probability distribution on $G$. On the integers in question the medium factors have exponent one in $x_c$. Thus adjoining the other prime factors with their actual signed exponent ranges, then translating by $x_c$, gives (1) with relative error at most $\epsilon$.

We bound (5) in two parts. For any fixed $Q$ the number of characters of order at most $Q$ is at most $\sum_{j\le Q}j^{\omega(c)}=L^{o(1)}$, where $\omega$ counts distinct prime factors. This follows from cyclicity at odd prime powers and $\omega(c)!\le c$. For a nontrivial character,
$$
 \mathbb E_{g\in G}|h(\chi(g))|^2
 =\begin{cases}5/9&\chi^2=1,\\1/3&\chi^2\ne1.\end{cases}
$$
Averaging also over $R$ bounds the mean square of its product in (5) by
$$
 \exp(-4\lambda/9)=L^{-(4/9)(1-\delta)+o(1)}.
$$
The second moment of the sum of absolute values over these bounded orders is at most the same bound times $L^{o(1)}$. This controls every target at once. By Markov's inequality and a union bound over $c$ the contribution is $O(L^{-\eta})$ with probability $1-O(L^{-\eta})$, for small enough $\eta>0$.

### High orders

Write $E_{>Q}(a)$ for the remaining sum. We prove that, for some fixed even $k$ and fixed $Q$, uniformly in $a,c$ and all $R\ge\beta t$,
$$
 \mathbb E\big(|E_{>Q}(a)|^k\mid R\big)
           \le L^{-2\alpha-2+o(1)}.                          \tag{6}
$$
Expand the moment, using $k/2$ copies and $k/2$ conjugate copies. Since $h$ is real, the contribution of a tuple $\chi_1,\dots,\chi_k$ in absolute value is bounded by $P^R$, where
$$
 P=\mathbb E_{g\in G}\prod_{j=1}^k h(\chi_j(g))
   =\Pr_{\varepsilon}\left(\prod_{j=1}^k\chi_j^{\varepsilon_j}=1\right).
$$
Here the exponents are again independent uniform choices from $\{-1,0,1\}$, and the equality inside the probability is one of characters. We use two bounds for $P$.

First take a maximal subset of positions $I$ in which there is no nontrivial relation
$$
 \prod_{i\in I}\chi_i^{b_i}=1,\qquad b_i\in\{-2,-1,0,1,2\}.
$$
Writing $m=|I|$, we have $P\le3^{-m}$ because the choices outside $I$ permit at most one assignment of the exponents on $I$. Moreover there are at most
$$
 N^m L^{o(1)}
$$
tuples with this value of $m$, for fixed $k$. Indeed choose $I$ and its characters. Each further character or its square must equal a product of the selected characters with exponents between $-2$ and $2$, by maximality. There are at most $2^{\omega(c)}=L^{o(1)}$ square roots of a character.

Second, for any fixed $0<\rho<1$ we can take $k$ even and sufficiently large and then $Q$ sufficiently large that $P\le\rho$ for every such tuple. In fact Hölder's inequality bounds $P$ by the geometric mean of the $k$ quantities
$$
 \mathbb E_g|h(\chi_j(g))|^k.
$$
As the order tends to infinity these converge to the circle average of $|h|^k$, which tends to zero as $k$ tends to infinity, by dominated convergence.

Choose an integer $m_0$ with $m_0(\beta\log3-\alpha)>2\alpha+2$. The terms with $m\ge m_0$ contribute at most
$$
 L^{o(1)}\sum_{m=m_0}^k (N3^{-R})^m\le L^{-2\alpha-2+o(1)}.
$$
Choose $\rho$ so small that $m_0\alpha+\beta\log\rho<-2\alpha-2$, then fix $k,Q$ as above. The terms with $m<m_0$ contribute at most $L^{m_0\alpha+o(1)}\rho^R$. This proves (6).

Taking $k\eta<1$, (6) and a union bound over at most $L^{2\alpha}$ pairs $(c,a)$ give the required high-order estimate. All these probability bounds apply to individual shifts and then sum over them. No joint model for the entire collection of shifts is needed. By the approximation lemma and the preceding convolution argument they prove (1).


## 4. Above the threshold

Assume $\alpha>\alpha_*$. Take $\beta=\beta_*$ and $\delta>0$ sufficiently small that
$$
 \beta<1-\delta,\qquad
 I_\delta(\beta)<\alpha,\qquad
 2\delta+\beta\log3<\alpha,\qquad 3\delta<\alpha.               \tag{7}
$$
Put $H=L^\alpha$ and let $\mathcal C$ be the primes $H/2<c\le H$ in the class $-a_0\bmod4$, so $|\mathcal C|\asymp H/\log H$. Call $c\in\mathcal C$ sparse at $p$ when at most $\beta t$ distinct medium primes divide $x_c$.

Write $M(p)$ for the number of these sparse shifts. Applying the approximation lemma to one and two shifts gives, with arbitrary $A$,
$$
 \mathbb E M=|\mathcal C|P_\beta+O_A(H L^{-A}),\qquad
 \operatorname{Var} M\ll |\mathcal C|P_\beta+O_A(H^2L^{-A}).
$$
Since $|\mathcal C|P_\beta=L^{\alpha-I_\delta(\beta)+o(1)}$, Chebyshev's inequality gives
$$
 M(p)\ge \tfrac12|\mathcal C|P_\beta                         \tag{8}
$$
apart from probability $O(L^{-\eta})$ for some $\eta>0$. We show that the expected number of *successful* sparse shifts is $O(|\mathcal C|P_\beta L^{-\gamma})$ for some $\gamma>0$. Markov's inequality will then give the claimed many failures.

### Removing a large prime

We already discarded repeated prime factors above $Y$. We can also discard primes $p$ for which some $x_c$ has no prime factor exceeding $Z$. Indeed, setting $\sigma=1-1/\log Z$, the number of such integers $x_c\le X$ for a fixed shift is bounded by
$$
 X^\sigma\prod_{\ell\le Z}(1-\ell^{-\sigma})^{-1}
 \le X\exp(-t^2+O(t)),
$$
where the product runs over primes and $\ell^{1/\log Z}\le e$. Both discards cost $O_A(L^{-A})$ in probability for every fixed $A$, so even their contribution to the expected number of successes is negligible.

For a remaining $p$, write $x_c=vq$ where $q>Z$ is its largest prime factor. Fix $v$ and a unit $u\bmod c$. Put $T=X/v$, so $T>Z$. The number of primes $q$ with
$$
 Z<q\le T,\qquad q\equiv u\bmod c,\qquad
 p=4vq-c>\sqrt X\ \text{prime}
$$
is at most
$$
 \ll \frac{X L^{o(1)}}{v\varphi(c)L^2}.                       \tag{9}
$$
For details, in the variable parametrizing $q\equiv u\bmod c$ sieve the two distinct roots of $q$ and $4vq-c$ modulo each prime $\ell<Z^{1/10}$ not dividing $2cv$. The [fundamental lemma of sieve theory, Corollary 19 in Tao's Notes 4](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/), with level $Z^{1/3}$ and local densities $2/\ell$ at these primes, gives the bound
$$
 \ll (T/c+1)\prod_{\substack{\ell<Z^{1/10}\\ \ell\nmid 2cv}}
                     (1-2/\ell)+ Z^{1/3}\log(2Z).
$$
The sieve dimension bound follows from Mertens' theorem, and the interval discrepancies are bounded by $2^{\omega(d)}$ at each squarefree $d$. Since $1-2/\ell\le(1-1/\ell)^2$, the product is at most
$$
 \ll \frac1{(\log Z)^2}\left(\frac{2cv}{\varphi(2cv)}\right)^2
 \le L^{-2+o(1)}.
$$
Here $m/\varphi(m)\ll\log\log(3m)$, and the discrepancy is negligible since $T>Z$. This proves (9).

### A positive majorant retaining all residue information

We spell out the weighting induced by (9), since bounding the two real targets in (2) requires the residues of the remaining factors too. For each fixed $c$ consider the event that the shift is sparse and at least one of (2) holds. For fixed $v$ coprime to $c$ and $q\nmid v$, this event depends only on the residue $u$ of $q$, with $q$ treated as one extra prime factor. Hence summing (9) over $v$ and $u$ and dividing by the number of primes in our experiment gives an upper bound
$$
 \ll \frac{L^{o(1)}}{L}\sum_v\frac1v\
          \Pr_u(\text{sparse and successful at }v,u),         \tag{10}
$$
where $u$ is uniform on the units. We can extend the sum to all positive integers $v$ supported on primes up to $X$, squarefree above $Y$. The event is defined formally by using $u$ as an extra prime with exponent one regardless of $v$. It is set to false when $(v,c)>1$. This enlargement uses nonnegativity only.

The sum of the weights $1/v$ over the extended range is at most $\prod_{\ell\le X}(1-1/\ell)^{-1}\ll L$. After normalization the exponents are independent. At primes $\ell\le Y$ the exponent $\nu_\ell$ has probabilities $(1-1/\ell)\ell^{-j}$ for $j\ge0$. At primes $Y<\ell\le X$ it is Bernoulli with parameter $1/(\ell+1)$. Write
$$
 U=\prod_{\ell\le Y}\ell^{\nu_\ell}.
$$
Its law is common to all shifts. As in the proof of (3), the primes above $Y$ can be replaced, at cost $O_A(L^{-A})$ in event probability, by two independent sets of uniform residues, of sizes
$$
 R\sim{\rm Poisson}(\lambda),\qquad W\sim{\rm Poisson}(2\log t)
$$
from $(Y,Z]$ and $(Z,X]$, respectively. Indeed the change from $1/(\ell+1)$ to $1/\ell$ and the Poisson replacement together cost $O(1/Y)$. These residues and the extra $u$ are independent of $U$. The event is bounded, so the approximation is applied before any estimates for the number of divisor choices.

### Counting the ways to hit a target

In this majorizing model, sparseness is $R\le\beta t$. Denote the $R+W+1$ uniform residues, including the extra $u$, by $g_j$. Assume $c\nmid U$, since otherwise the event is false. For $d_0\mid U^2$, the target congruences (2) become
$$
 \frac{d_0}{U}\prod_j g_j^{e_j}=-1,\quad e_j\in\{-1,0,1\},
 \qquad
 4d_0\prod_j g_j^{f_j}=-1,\quad f_j\in\{0,1,2\}
$$
in the unit group. For either equation, any choice with an exponent different from zero has probability at most $2/(c-1)$ by conditioning on the other residues. This uses that $c$ is prime. By a union bound the contribution of these choices to the probability, including sparseness, is at most
$$
 \ll \frac{P_\beta}{c}\,
        \mathbb E\tau(U^2)\,3^{\beta t}\,\mathbb E 3^W
 \ll P_\beta L^{2\delta+\beta\log3-\alpha+o(1)}.              \tag{11}
$$
Indeed $\mathbb E3^W=t^4$ and
$$
 \mathbb E\tau(U^2)=
       \prod_{\ell\le Y}\frac{1+1/\ell}{1-1/\ell}
       \ll (\log Y)^2=L^{2\delta}.
$$

With all the exponents zero, a hit requires $c\mid d_0+U$ or $c\mid 4d_0+1$. For fixed $U$ these positive integers have altogether at most $O(\tau(U^2)(1+\log U))$ distinct prime divisors, summed over $d_0\mid U^2$. The common law of $U$ lets us sum over the prime shifts first. Thus this contribution, **summed over** $c\in\mathcal C$, is
$$
 \ll P_\beta\,\mathbb E\big[\tau(U^2)(1+\log U)\big]
 \ll P_\beta L^{3\delta}.                                    \tag{12}
$$
For the last estimate expand $\log U=\sum_{\ell\le Y}\nu_\ell\log\ell$. The $\ell$th term in the expectation is $O((\log\ell)/\ell)$ times $\mathbb E\tau(U^2)$ by the geometric law. Now use $\sum_{\ell\le Y}(\log\ell)/\ell\ll\log Y$.

Combining (10)–(12), including the probability errors with arbitrarily large $A$, gives the required bound $O(|\mathcal C|P_\beta L^{-\gamma})$ by (7). Together with (8), outside a set of probability $O(L^{-\eta})$ there are at least $\tfrac14|\mathcal C|P_\beta\ge L^\eta$ failing prime shifts for a sufficiently small $\eta>0$. The prime number theorem in the two odd classes modulo four converts the bounds to the stated number of exceptions. This completes the proof.
