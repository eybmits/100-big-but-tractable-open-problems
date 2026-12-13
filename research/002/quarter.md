[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Large moduli are necessary in all seven Erdős–Straus congruence families

**Research note, 13 December 2026.** The result below concerns the size of congruence certificates. It leaves the existence of solutions to the Erdős–Straus equation open.

## Statement

For positive integers $a,b,c,d,e,f$ consider the seven rows in [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/pdf/1107.1010). A certificate for $p$ consists of a row and parameters satisfying that row. The last column specifies exactly which modulus is measured, including both factors when a row contains two congruences.

| Row | Conditions on $p$ | Conditions on the parameters | Modulus |
|---|---|---|---|
| I.1 | $p\equiv-f\bmod 4ad$ | $f\mid 4a^2d+1$ | $4ad$ |
| I.2 | $p\equiv-f\bmod 4ac$, $ap\equiv-c\bmod f$ | $(4ac,f)=1$ | $4acf$ |
| I.3 | $p\equiv-f\bmod 4cd$, $p^2\equiv-4c^2d\bmod f$ | $(4cd,f)=1$ | $4cdf$ |
| I.4 | $ep\equiv-1\bmod 4ab$ | $e\mid a+b$, $(e,4ab)=1$ | $4ab$ |
| II.1 | $p\equiv-e\bmod 4ab$ | $e\mid a+b$, $(e,4ab)=1$ | $4ab$ |
| II.2 | $p\equiv-4a^2d\bmod f$ | $4ad\mid f+1$ | $f$ |
| II.3 | $p\equiv-4a^2d-e\bmod 4ade$ | $(4ad,e)=1$ | $4ade$ |

Here $(u,v)$ denotes the greatest common divisor. In II.2 put $t=(f+1)/(4ad)$. The condition becomes $f\mid pt+a$, with $at\mid(f+1)/4$. Thus the modulus for II.2 is exactly the Type II divisor in [Dahan, Theorem 3.9](https://arxiv.org/pdf/2608.24035).

**Theorem.** Suppose $0<\alpha<1/4$ and $\varepsilon>0$ with $(4+\varepsilon)\alpha<1$. For every sufficiently large $X$ there are at least

$$
 X\exp\!\left(-C_{\alpha,\varepsilon}(\log X)^{(3+\varepsilon)\alpha}\right)
$$

primes $p\in(X/2,X]$ with $p\equiv1\bmod840$ for which **none** of the seven rows gives a certificate of modulus at most

$$
 B=\left\lfloor\exp\big((\log X)^\alpha\big)\right\rfloor.
$$

There is no hypothesis on zeros of $L$-functions. The theorem is compatible with every one of these primes having many decompositions. It gives no lower bound for the shift $4x-p$ of a first denominator $x$.

### Relation to previous work

[Murakami, *A one-quarter exponent for Type II witness moduli*](https://hexagonmath.org/pdf/2612.00878v1) states the same cutoff $B$ under Dirichlet GRH for row II.2 alone. His Theorem 1 gives a loss exponent $(4+\varepsilon)\alpha$ for some admissible $\varepsilon$, compared with $(3+\varepsilon)\alpha$ here. We follow the structure of that argument, especially the small-prime square restriction, the moment expansion with a least common multiple, the local lemma, and the approximation by functions of bounded conductor. Sections 1–3 below treat all seven rows together. Section 4 includes an elementary proof of the required form of the approximation result. Section 5 uses the log-free zero-density theorem in place of GRH. We bound each individual Fourier coefficient at the scale of the actual mean. A possible exceptional character supported entirely on small primes has small conductor even though the full modulus includes high powers.

We use natural logarithms. Implied constants may depend on fixed exponents. Put $L=\log(2B)$, choose $0<\delta<\min(1/4,\varepsilon/4)$, and set

$$
 y=H=L^{3+\delta}.
$$

## 1. Counting forbidden unit classes

Let $\mathcal W_m$ be the union of the unit classes in the table of modulus exactly $m$, and put $\rho(m)=|\mathcal W_m|$. No class in $\mathcal W_m$ is a square unit modulo $m$. Indeed, by the converse statements of Elsholtz–Tao, Proposition 1.9 each such class has polynomial solutions. The odd-square obstruction stated there just before Proposition 1.9 excludes a square unit. We only use this obstruction for primitive classes.

Write $\tau$ for the number of divisors, $\tau_j$ for the number of ordered $j$-factor products, and $\omega$ for the number of distinct prime factors. For odd $f$ write $r_d(f)$ for the number of unit roots of $x^2\equiv-d\bmod f$, with $r_d(1)=1$. This is also the number of roots of $dx^2\equiv-1\bmod f$, by inversion. At odd prime powers it is at most two and any unit root lifts uniquely to each higher power. We have

$$
\begin{aligned}
 \rho(m)\ll{}&\tau_3(m)+\tau_3(m+1)
 +\sum_{a\mid m}\tau(ma+1)\\
 &+\sum_{ab=m}\tau(4a+b)
 +\sum_{\substack{cdf=m\\f\ {\rm odd}}} r_d(f).
\end{aligned}
\tag{1}
$$

Rows I.2 and II.3 each contribute at most $\tau_3(m)$, and II.2 contributes at most $\tau_3(m+1)$. The third term comes from I.1. For I.4 and II.1 replace the original $b$ by $4b$ and use $\tau(a+b)\le\tau(4a+4b)$. For I.3 absorb $4$ into $c$ after removing the unit square $(2c)^2$ modulo $f$.

We need two estimates. The first is a bound with unspecified powers of logarithms, valid for every fixed integers $A\ge0$ and $j\ge1$,

$$
 \sum_{m\le U}\frac{\tau(m)^A\rho(m)^j}{m}
 \ \ll_{A,j}\ (\log(2U))^{O_{A,j}(1)}.
 \tag{2}
$$

The second has a precise exponent. Uniformly for $1\le n\le B$,

$$
 \sum_{n^3\le t\le B/n}\frac{\rho(nt)}{t}
 \ \ll\ \tau(n)^{O(1)}\log(2n)L^3.
 \tag{3}
$$

### Proof of (2)

The elementary estimate $\sum_{u\le U}\tau(u)^j/u\ll_j(\log(2U))^{O_j(1)}$ follows from the Euler product, since the nonconstant terms at a prime $\ell$ contribute $O_j(1/\ell)$. We will also use a uniform bound for moments of $\tau(P(b))$ for $1\le b\le V$, $V\ge2$, when $1\le P(b)\le V^K$ and $P$ has at most $C$ roots modulo each prime power. In this case

$$
 \sum_{b\le V}\tau(P(b))^j\ll_{K,C,j} V(\log(2V))^{O_{K,C,j}(1)}.
 \tag{4}
$$

To see this take $K$ integral. A number $u\le V^K$ has at most $K$ prime factors greater than $V$, counted with multiplicity. Greedily group its remaining prime factors into consecutive products at most $V$, starting a new group when the next factor no longer fits. Two consecutive complete groups have combined product greater than $V$, so there are at most $2K+1$ groups. By submultiplicativity,

$$
 \tau(u)^j\le 2^{Kj}\sum_{\substack{d\mid u\\d\le V}}\tau(d)^{(2K+1)j}.
$$

A divisor $d\le V$ appears for at most $2VC^{\omega(d)}/d$ arguments. The resulting Euler product proves (4).

The first, second and last terms of (1) now give (2) by divisor moments, Cauchy–Schwarz and $\tau_k(u)\le\tau(u)^{k-1}$. In the last term use $r_d(f)\le\tau(f)$. For either divisor sum in the middle of (1), a $j$-th power is bounded by the sum of the $j$-th powers of the summands times $\tau(m)^{j-1}$ for $j\ge1$. Cauchy–Schwarz removes the remaining powers of $\tau(m)$ using their ordinary moments, at the cost of doubling the moment of each summand. It therefore suffices to bound the weighted sums over $ab\le U$ of fixed powers of $\tau(a^2b+1)$ and $\tau(4a+b)$, with weight $1/(ab)$. Divide $a,b$ into dyadic intervals and fix the variable of smaller scale. In the first sum apply (4) in the larger variable. The polynomial is linear or quadratic with constant term one and has at most four roots modulo any prime power, including powers of two. In the second sum the same bound follows from the ordinary divisor moment on an interval from $1$ to a constant times the larger scale. Each rectangle costs a power of $\log(2U)$, and there are $O((\log(2U))^2)$ rectangles. This proves (2).

### Proof of (3)

For $\tau_3(nt)$ the assertion follows from submultiplicativity and the harmonic sum of $\tau_3(t)$. For $\tau_3(nt+1)$ split $t$ into intervals $T\le t<2T$ meeting $t\ge n^3$. The two smallest entries of an ordered triple with product $nt+1$ have product at most $(nt+1)^{2/3}\ll T^{8/9}$. Thus the sum before weighting is at most a constant times

$$
 \sum_{d\ll T^{8/9}}\tau(d)(T/d+1)\ll T(\log(2T))^2.
$$

Here each divisor requires $(n,d)=1$ and fixes one class modulo $d$. Summing the weighted bounds proves (3) for these terms.

In the third term of (1) write $a=a_0u$, $a_0\mid n$, $uv=t$, allowing overcounting. For each dyadic rectangle of scales $U,V$ meeting $uv\ge n^3$, we have $na_0\le n^2\ll (UV)^{O(1)}$. By Elsholtz–Tao, Proposition 1.4,

$$
 \sum_{u<2U,\,v<2V}\tau(na_0u^2v+1)
 \ll UV\log(2UV)\log(2n).
$$

After weighting, summing over the rectangles and then over $a_0$ gives the desired bound. In the fourth term put $a=a_0u$, $b=b_0v$, $a_0b_0=n$, $uv=t$. Apply Elsholtz–Tao, Corollary 7.4 to $4a_0u+b_0v$ in the variable of larger scale. The coefficients are polynomially bounded in that scale and their greatest common divisor divides $4a_0$ or $b_0$, according to the variable used. This yields $O(\tau(4n)UV\log(2UV))$ per rectangle before weighting.

For the last term in (1), distribute $n$ among $c,d,f$ as $c_0d_0f_0=n$ and write $c=c_0u$, $d=d_0v$, $f=f_0w$, $uvw=t$. Hensel lifting gives $r_{d_0v}(f_0w)\le \tau(f_0)r_{d_0v}(w)$ for odd $f_0w$. The estimate in Elsholtz–Tao, equation (7.10), gives

$$
 \sum_{v\le V}\ \sum_{\substack{w\le B\\w\ {\rm odd}}}
 \frac{r_{d_0v}(w)}{w}\ll V L\log(2d_0)
$$

for $2\le V\le B$ since $d_0\le B$. Dyadic summation in $v$ with weight $1/v$ and the harmonic sum over $u\le B$ give (3). All decompositions of a divisor of $nt$ used here exist prime by prime, and only upper bounds are needed.

### Verification of the root estimate

For completeness, here is a direct proof of the form of (7.10) just used. It also supplies the root estimate in Proposition 1.4 through their Theorem 7.1. For odd $w$, using the Jacobi symbol,

$$
 r_{kv}(w)\le\sum_{d\mid w}\left(\frac{-kv}{d}\right).
$$

On a prime power the right side is a nonnegative geometric sum. Whenever a unit root exists it is at least two. The inequality follows by multiplication. Summing with weight $1/w$ reduces the desired bound to the sum over odd $d\le B$ of $\sum_{v\le V}(-kv/d)$ in Jacobi notation with decreasing weights

$$
 \frac1d\sum_{\substack{h\le B/d\\h\ {\rm odd}}}\frac1h .
$$

For nonsquares $d<V$ the $v$-sum is $O(d)$ by complete periods of the nonprincipal character, or zero if $(k,d)>1$. Squares cost at most $V$ each and their reciprocals have bounded sum. This first range costs $O(VL)$. For $V\le d\le kV$ use the trivial bound $V$, at a cost $O(VL\log(2k))$. Finally for $d>kV$ fix $v$ first. As a function of $d$, the Jacobi symbol on odd arguments, extended by zero on even ones, is an odd character of period $8kv$ by quadratic reciprocity. Its complete periods sum to zero. Partial summation over the final range gives $O(kvL/(kV))=O(L)$ for each $v$. This proves the claimed bound with $k=d_0$. To include even $w$ in the quadratic polynomial estimate, removing its power of two costs a factor of at most four for the roots and a convergent geometric sum for the weights.

## 2. Selecting the small-prime residues

Let $P=\operatorname{lcm}(1,\ldots,B)$ and $M=\prod_{\ell\le y}\ell^{b_\ell}$ over primes, with $b_\ell=\lfloor\log B/\log\ell\rfloor$. Then $P=MN$ with $(M,N)=1$ and $\log M\le yL$. First take $z$ uniformly among square units modulo $M$ with $z\equiv1\bmod840$. This set is nonempty for large $B$. For any $d\mid M$ and any $v\bmod d$,

$$
 \Pr(z\equiv v\bmod d)\le K(d):=1680\,2^{\omega(d)}/\varphi(d).
 \tag{5}
$$

Reduction of square units is uniform on the smaller square subgroup, of index at most two at each odd prime and at most four at $2$. Conditioning on $1\bmod840$ costs a factor at most $\varphi(840)$.

For $m\le B$ factor $m=sr$ with $s\mid M$, $r\mid N$. For a constant $c>1$ to be chosen close to one put

$$
 x_m(z)=\frac{c^{\omega(r)}}{\varphi(r)}
 \#\{u\in\mathcal W_m:u\equiv z\bmod s\},\qquad
 A_q(z)=\sum_{\substack{m\le B\\q\mid r}}x_m(z).
$$

Here $q$ is a prime above $y$ or the dummy index $1$, so $A_1$ is the total. If $r=1$ the weight is zero by the square obstruction.

We will prove the existence of a single $z$ with

$$
 A_1(z)\le H,\qquad A_q(z)\le\lambda\quad(q>y\text{ prime}),
 \qquad \lambda=\min(1/16,(\log c)/4).
 \tag{6}
$$

For $U\ge2$ define

$$
 J_U(n)=\sum_{t\le U/n}\frac{c^{\omega(t)}\rho(nt)}t,\qquad
 K_U(n)=\sum_{t\le U/n}\frac{\tau(t)\rho(nt)}t.
$$

For $1<c\le2$, $J_U\le K_U$. For fixed integers $a\ge0$, $h\ge1$,

$$
 \sum_{n\le U}\frac{\tau(n)^a K_U(n)^h}{n}
 \ll_{a,h}(\log(2U))^{O_{a,h}(1)}.
 \tag{7}
$$

Indeed by Hölder for the weights $1/t$, and then grouping $nt=m$, the left side is at most

$$
 (1+\log U)^{h-1}
 \sum_{m\le U}\frac{\tau(m)^{a+h+1}\rho(m)^h}{m},
$$

so (2) applies.

### The moment expansion

For any fixed integer $j\ge1$ we claim

$$
 \mathbb E A_q^j
 \le L^{o(1)}q^{-j}
 \sum_{\substack{s\mid M\\sq\le B}}\frac{\tau(s)^{j+1}}s J_B(sq)^j .
 \tag{8}
$$

As in Murakami's moment argument, a tuple of compatible tests on $z$ specifies one class modulo the least common multiple of its small parts. An inconsistent tuple has probability zero. By (5), allowing all multiples $d\mid M$ of the least common multiple in the bound gives

$$
 \mathbb E A_q^j
 \le\sum_{d\mid M}K(d)
 \left(\sum_{s\mid d}
 \sum_{\substack{r\mid N,\ sr\le B\\q\mid r}}
 \frac{c^{\omega(r)}\rho(sr)}{\varphi(r)}\right)^j .
$$

Write $r=qt$, allow all $t\le B/(sq)$ and use $r/\varphi(r)\ll\log(2L)$ by Mertens' estimate. The inner expression is at most $O(\log(2L)/q)\sum_{s\mid d}J_B(sq)$. The power of this last sum costs $\tau(d)^{j-1}$ times the sum of the powers. Now $K(d)\ll\tau(d)^2/d$ and

$$
 \sum_{s\mid d\mid M}\frac{\tau(d)^{j+1}}d
 \le \frac{\tau(s)^{j+1}}s\sum_{u\mid M}\frac{\tau(u)^{j+1}}u
 \le \frac{\tau(s)^{j+1}}s(\log(2y))^{O_j(1)} .
$$

The final inequality follows from the Euler product over primes $\le y$. This proves (8).

### Estimating the moments

Choose an integer $k>8/\delta$. We handle $j=1$ with $q=1$ alone, and $j=k$ summing over primes $q>y$. We obtain, for a suitable fixed $c>1$,

$$
 \sum_q\mathbb E A_q^j\ll y^{1-j} L^{(3+\delta/3)j}
 \quad (j=1,k)
 \tag{9}
$$

with the indicated conventions. For the proof let $Z=\exp((\log L)^3)$ and $a=j+1$. The integers $n=sq$ in either sum are distinct as pairs $(s,q)$ vary, since $s$ has only prime factors at most $y$.

When $j=k$, the contribution of $q>Z$ in (8) is at most $Z^{1-j}L^{O_j(1)}$ by (7). Otherwise use $q^{-j}\le y^{1-j}/q$, which also holds for the dummy pair $j=q=1$. After removing $y^{1-j}$ we use the weights $w(s,q)=\tau(s)^a/(sq)$. The contribution of $s>Z$ is negligible. In fact

$$
 \sum_{\substack{s\mid M\\s>Z}}\frac{\tau(s)^a}s
 \ll \exp\!\left(-\frac{\log Z}{\log y}\right)(\log(2y))^{O_a(1)}.
$$

This follows by inserting $(s/Z)^{1/\log y}$ and using the Euler product. The nonconstant terms at $\ell\le y$ sum to $O_a(1/\ell)$, uniformly for large $y$. Even multiplied by $\sum_{q\le B}1/q\le1+\log B$ this decays faster than any power of $1/L$. Cauchy–Schwarz and (7) with $h=2j$ now remove this tail, including its factor $J_B(sq)^j$.

For $s,q\le Z$ we have $n=sq\le Z^2$. The terms of $J_B(n)$ with $t<n^3$ are bounded by $K_{Z^8}(n)$ and contribute at most $L^{o(1)}$ to the weighted $j$-th moment by (7). The other terms admit interpolation. Choose $0<\theta<1$ and $c=2^\theta$. Then $c^{\omega(t)}\le\tau(t)^\theta$, so by Hölder and (3),

$$
 \sum_{n^3\le t\le B/n}\frac{c^{\omega(t)}\rho(nt)}t
 \le
 \big(C\tau(n)^{C}\log(2n)L^3\big)^{1-\theta}
 K_B(n)^\theta .
$$

The weighted $j$-th moment of the first factor before the power $1-\theta$ is at most $L^{3j+o(1)}$. Indeed $\log(2n)=L^{o(1)}$, $\tau(n)\le2\tau(s)$, and sums of fixed powers of $\tau(s)$ with weight $1/s$ over $s\mid M$ are powers of $\log(2y)$. The sum of $1/q$ up to $Z$ is at most $1+\log Z=L^{o(1)}$. The other weighted $j$-th moment is at most $L^{C_j}$ by (7). Hölder therefore gives an upper bound $L^{3j+C_j\theta+o(1)}$. Taking $\theta$ sufficiently small for both fixed values of $j$ proves (9).

In (9), $\mathbb E A_1=o(H)$ and $\sum_{q>y}\mathbb E A_q^k=o(1)$ since $3+\delta-2k\delta/3<0$. Markov's inequality and a union bound give (6) with probability $1-o(1)$. Write $\mathcal Z$ for the set of good $z$. In particular

$$
 \frac{|\mathcal Z|}{\varphi(M)}\ge \exp(-O(y))
$$

since each odd prime square restriction costs a factor of two, the power of two costs at most four, and the extra condition modulo $840$ costs a bounded factor.

## 3. Simultaneous avoidance on the remaining unit groups

Fix such a $z$ and take $u$ uniform on $G=(\mathbb Z/N\mathbb Z)^\times$. Let $E_m$ be the event that the integer class given by $z\bmod M$ and $u\bmod N$ belongs to $\mathcal W_m\bmod m$. This event depends only on the free primes dividing $r$ and has probability at most $c^{-\omega(r)}x_m(z)$. Declare two events neighbors when they share such a prime. Each nonzero $x_m$ is at most $\lambda$, and the sum of its neighbors' weights is at most $\lambda\omega(r)$. Hence

$$
 \Pr(E_m)\le x_m \prod_{m'\sim m}(1-x_{m'}).
$$

Indeed the product is at least $\exp(-2\lambda\omega(r))\ge c^{-\omega(r)}$. The asymmetric Lovász local lemma gives, for the indicator $F$ of avoiding all events,

$$
 \mu=\mathbb E_G F\ge\prod_m(1-x_m)\ge e^{-2H}.
 \tag{10}
$$

We also record that for every nonprincipal character $\chi$ on $G$,

$$
 |\mathbb E_G F\chi|\le(e^{2\lambda}-1)\mu.
 \tag{11}
$$

Choose a free prime $q$ on which $\chi$ is nontrivial. Let $F_0$ be the indicator of avoiding just the events independent of that prime, omitting all $m$ with $q\mid r$. Then $\mathbb E F_0\chi=0$. The usual conditional form of the local lemma gives $\mu\ge \mathbb E F_0\prod_{m:\ q\mid r}(1-x_m)\ge e^{-2\lambda}\mathbb E F_0$. This proves (11) by $F_0\ge F$. For both applications the conditional form follows by induction. The probability of an event conditioned on avoiding a set of other events is at most its unconditioned probability divided by the product of $1-x_{m'}$ over conditioned neighbors. In the numerator discard conditioned neighbors and use independence from all nonneighbors together. In the denominator apply the induction hypothesis to the neighbors one at a time. This gives the bound $x_m$ and the product estimates above.

## 4. A pointwise lower approximation with bounded conductor

Murakami, Section 7, uses a weighted finite-alphabet approximation for the union of forbidden congruences. We include a proof sufficient here, allowing an extra logarithmic factor in the cost. The ingredients are the switching-lemma argument for Boolean formulas, the squared-error Fourier tail argument, and a pointwise correction. For background on low-degree approximation of disjunctions of conjunctions see [Bazzi, *Polylogarithmic Independence Can Fool DNF Formulas*](https://doi.org/10.1137/070691954).

**Lemma.** On a product of independent uniform finite sets, let $f$ be the indicator of avoiding $m$ events. Each event is a conjunction of tests on single coordinates. The coordinates have costs $w_i\in[1,W]$ and the sum of the costs in each event is at most $W$. For $0<\xi<1/2$ there exists a real function $Q\le f$ with $\mathbb E(f-Q)\le\xi$ which is a sum of functions depending on coordinate sets of cost at most

$$
 O\big(W\log(2W)\log((m+2)(W+2)/\xi)\big).
 \tag{12}
$$

**Proof.** We first give the unweighted squared-error bound, where each conjunction uses at most $b$ coordinates and $b\ge1$. On independent fair bits the complement of $f$ is a disjunction of terms of width at most $b$. Under a random restriction leaving each bit free with probability $\sigma=1/(64b)$ and otherwise fixing it to a fair value, the probability that the restricted function has decision-tree depth at least $s$ is at most $2\cdot4^{-s}$.

Here is the encoding proof. Fix an order on the terms and on each term's literals, discarding contradictory terms. At each step take the first term not yet falsified and query all its free variables. Stop if that term is already satisfied or there is no such term. For a restriction whose tree has a path of length at least $s$, choose such a path deterministically and take the shortest sequence of whole query groups reaching length $t\ge s$. Replace those $t$ stars by the values satisfying their respective terms. Record each queried position within its term, an end-of-group bit, and its bit value on the original path. This gives at most $(4b)^t$ records. The modified restriction and record determine the original. The first chosen term is the first satisfied term since all earlier terms were falsified without using the queried stars. Restore the first group's path values, repeat to find the next term, and finally turn all recorded positions back to stars. For each fixed record the ratio of original to modified probability is $(2\sigma/(1-\sigma))^t$. Summing over $t\ge s$ gives the asserted bound.

In the normalized Fourier expansion on fair bits, the expected squared mass on levels at least $s$ after restriction equals

$$
 \sum_S |\widehat f(S)|^2\,\Pr\{\operatorname{Bin}(|S|,\sigma)\ge s\}.
$$

Indeed, averaging the fixed bit values cancels cross terms. A decision tree of depth below $s$ gives a polynomial of degree below $s$, and the total squared mass is at most one. For $|S|\ge 2s/\sigma$ and $s\ge4$, the binomial probability is at least $1/2$ by the elementary binomial tail bound. Thus the original mass above this cutoff is at most $4\cdot4^{-s}$.

The same conclusion with twice the cutoff and twice the bound holds for finite alphabets. Take independently two uniform values of each coordinate, with replacement, and restrict to the random Boolean cube obtained by choosing one of the two values at each position. The width stays at most $b$. Use a real orthonormal basis containing the constant one on each alphabet. For a nonconstant basis element $\phi$, its coefficients on the selected bit are
$(\phi(X_0)+\phi(X_1))/2$ and $(\phi(X_0)-\phi(X_1))/2$. Each has second moment $1/2$, and the expected cross products for distinct basis elements vanish. The constant transfers only to the constant. Independence now shows that the expected Boolean mass on levels at least $u$ equals the original squared mass weighted by $\Pr\{\operatorname{Bin}(|S|,1/2)\ge u\}$, where $S$ denotes the coordinates carrying nonconstant basis elements. This probability is at least $1/2$ for $|S|\ge2u$.

For varying costs, partition coordinates into buckets $2^h\le w_i<2^{h+1}$. In one bucket, fixing all others, each event has width at most $\lfloor W/2^h\rfloor$. Apply the preceding estimate and average over the fixed coordinates. By orthogonality the result controls exactly the squared mass of terms involving too many coordinates of this bucket. A union bound over the $O(\log(2W))$ buckets shows that truncation to total cost $O(Ws\log(2W))$ leaves squared error $O(\log(2W)4^{-s})$. Choose $s=O(\log((m+2)(W+2)/\xi))$ sufficiently large. The resulting orthogonal projection $Q_0$ includes the constant and has error $\nu=\mathbb E(f-Q_0)^2\le\xi^2/(16(m+1))$.

Let $T$ count the true forbidden events, $R=4/\xi$ and put

$$
 Q=1-(1-Q_0)^2-RQ_0^2 T-1/R.
$$

On a forbidden input $T\ge1$, so $Q\le 2Q_0-(1+R)Q_0^2-1/R\le0$. Elsewhere $Q\le1$. Since the projection preserves the constant, $\mathbb E(1-Q_0)^2=1-\mathbb E f-\nu$, and $\mathbb E(TQ_0^2)\le m\nu$ because $f=0$ when $T>0$. Hence $\mathbb E(f-Q)\le Rm\nu+1/R\le\xi$. Multiplication adds at most the sum of the costs, giving (12). This proves the lemma.

### Application to unit classes

Use the prime-power blocks from Murakami's conductor argument. On each free prime power $\ell^{b_\ell}$ the least significant digit is uniform on $\{1,\ldots,\ell-1\}$, and the other digits are independent uniform digits. Group digits from the least significant end into successive blocks with last positions $1,2,4,8,\ldots$, cutting the last block at $b_\ell$. A block ending at $h$ has cost $h\log\ell$. Reading a residue modulo $\ell^a$ needs blocks of total cost at most $4a\log\ell$, counting the full block even if only part is tested. For large $B$ these costs are at least one.

Each compatible class in the table gives one event, using at most $4L$ in cost. There are at most $\sum_{m\le B}m\le B^2$ such events after identifying duplicates at the same modulus. Apply the lemma with $\xi=e^{-10H}$ to obtain $Q\le F$. Each summand of $Q$ uses blocks of total cost $O(LH\log(2L))$. At a given prime it factors through reduction modulo the power determined by the largest block endpoint used there. Thus it factors through a modulus with logarithm at most the total cost. Averaging over fibers of reduction shows that only characters factoring through that same modulus occur in its Fourier expansion.

For each $z\in\mathcal Z$ make this construction separately and write $Q_z,F_z,\mu_z$ for the corresponding functions and mean. On the unit group modulo $P=MN$ set

$$
 V(v)=\sum_{z\in\mathcal Z}\boldsymbol 1_{v\equiv z\bmod M}\,Q_z(v\bmod N).
$$

The supports in $v\bmod M$ are disjoint, so $V$ is a pointwise lower bound for the indicator of the desired conditions. By $\log M\le yL$ and the preceding paragraph, every character occurring in $V$ has conductor at most

$$
 D=\exp\big(L^{4+2\delta}\big)
 \tag{13}
$$

for sufficiently large $B$. Write $a_\chi=\mathbb E V\overline\chi$ and $a_0=\mathbb E V$, with averages over all units modulo $P$. The constant coefficient satisfies

$$
 a_0=\frac{1}{\varphi(M)}\sum_{z\in\mathcal Z}\mathbb E_G Q_z
 \ge\frac{|\mathcal Z|}{\varphi(M)}(e^{-2H}-e^{-10H})\ge\exp(-O(H)).
$$

For every character we have $|a_\chi|\le\mathbb E|V|\le2a_0$ by (10), $Q_z\le F_z$ and $\mathbb E(F_z-Q_z)\le e^{-10H}$. If $\chi$ is nontrivial at any free prime then (11) gives the stronger estimate $|a_\chi|\le a_0/3$ for large $B$, by summing the estimates for each $z$. Otherwise $|a_\chi|\le a_0$ exactly since all $\mathbb E_G Q_z$ are positive. In particular, if this last character is real, its conductor is at most

$$
 8\prod_{\ell\le y}\ell\le\exp(O(y\log(2y))).
 \tag{14}
$$

This follows since a quadratic character modulo an odd prime power factors through the prime, and the power of two in its conductor is at most eight.

## 5. Transfer to primes without GRH

We spell out the analytic step since a separate error estimate for each residue class would be insufficient here. We use [Montgomery and Vaughan, *Multiplicative Number Theory III*, Section 28.7, especially Theorem 28.14 and (28.62)–(28.64)](https://personal.science.psu.edu/rcv4/571s25/Vol3.pdf#page=224). See also [Thorner and Zaman, equations (1.1)–(1.5) and Theorem 2.6](https://arxiv.org/pdf/2208.11123), which record the estimates of Gallagher and Bombieri. In the following formulation $T$ bounds both the conductors and the heights of the zeros. All characters in the zero count are primitive, including the character of conductor one.

* There is at most one zero in $\Re s>1-c_1/\log T$, $|\Im s|\le T$. If present it is a simple real zero $\beta_*$ belonging to a real primitive character of conductor $d_*$. Write $\Delta=1-\beta_*$. Then $\Delta\gg d_*^{-1/2}(\log(2d_*))^{-2}$.
* Put $\eta=1$ in the absence of that zero and $\eta=\min(1,\Delta\log T)$ otherwise. For $1/2\le u\le1$ the number of zeros with $\Re s\ge u$, $|\Im s|\le T$, other than the possible exceptional zero, summed over these characters, is $\ll\eta T^{C(1-u)}$ for an absolute $C$.

Take $T=D^{10}$. By (13) and our choice of $\delta$, $\log T=o(\log X)$ and $\log T$ grows faster than $\log\log X$. We have $\eta\gg T^{-1}$ for large $T$.

Fix a nonnegative smooth function $w$ supported in $(1/2,1)$, with integral one. Its Mellin transform $W(s)=\int_0^\infty w(t)t^{s-1}dt$ decays faster than any power of $1+|\Im s|$ on a fixed vertical strip. For primitive $\chi$ of conductor $d\le D$ use the smoothed explicit formula

$$
 \sum_p(\log p)w(p/X)\chi(p)
 =\boldsymbol 1_{d=1}X-\sum_{\rho_\chi}X^{\rho_\chi}W(\rho_\chi)
 +O_w\big(\sqrt X(\log X)^2+\log(2d)\big).
 \tag{15}
$$

The zeros here are nontrivial zeros with multiplicity. For clarity, the formula follows by inserting the Dirichlet series of $-L'/L$ on $\Re s=2$ into Mellin inversion and moving to $\Re s=-1/2$. The pole at one gives the principal term, zeros give the displayed sum, and a possible trivial zero at zero gives $O_w(1)$. The functional equation and the convergent logarithmic derivative on $\Re s=3/2$ bound the remaining integral by $O_w(\log(2d))$. For the horizontal edges one can use heights tending to infinity spaced $\gg1/\log(d(|t|+2))$ from zero ordinates by the standard unit-interval zero count $O(\log(d(|t|+2)))$ and the local partial fraction expansion of $L'/L$. The resulting logarithmic factors are absorbed by the rapid decay of $W$. Removing prime powers of exponent at least two costs $O_w(\sqrt X(\log X)^2)$.

When $p$ contributes to the left side, $p>B$ and $p\nmid P$. Thus every character in $V(p)$ can be replaced by its inducing primitive character. Distinct characters modulo $P$ have distinct inducing characters, so at most $O(D^2)$ terms occur and we can use the zero count across all of them. The coefficient of each is at most $2a_0$ in absolute value.

We claim the sum of the nonexceptional errors after multiplying (15) by the coefficients is $o(a_0 X\eta)$. The zeros with real part below $1/2$ cost $O_w(a_0D^2\sqrt X\log(2D))$ by the unit-interval zero count. The zeros with $|\Im\rho|>T$ cost $O_w(a_0 X D^2 T^{-3})$ by rapid decay. These bounds and the explicit error in (15) are admissible. For the other zeros put $v=1-\Re\rho$. By the two zero estimates,

$$
 \begin{aligned}
 \sum_{\rho\ne\beta_*} X^{-v}
 &\ll \eta X^{-1/2}T^{C/2}
 +\eta\log X\int_{c_1/\log T}^{1/2}
      \exp\big(-v(\log X-C\log T)\big)\,dv\\
 &=o(\eta),
 \end{aligned}
$$

where the sum is restricted to the remaining rectangle. This proves the claim without a factor for the number of characters in that rectangle.

If the exceptional character occurs in the expansion, let $a_*$ be its coefficient. Otherwise take $a_*=0$. The smoothed count with weight $V$ therefore equals

$$
 a_0X-a_*X^{\beta_*}W(\beta_*)+o(a_0X\eta),
 \tag{16}
$$

omitting the middle term when no exceptional zero exists. In the exceptional case

$$
 X^{\beta_*-1}W(\beta_*)=\int w(t)(Xt)^{-\Delta}\,dt
 \le (X/2)^{-\Delta}\le1.
$$

If the exceptional character uses a free prime its coefficient is at most $a_0/3$ in absolute value, so (16) is $\gg a_0 X$. Otherwise the only case needing care is an exceptional character supported entirely on $M$. Its coefficient is at most $a_0$ in absolute value. Thus the main part of (16) is at least

$$
 a_0 X(1-(X/2)^{-\Delta})\gg a_0 X\min(1,\Delta\log X).
$$

This dominates the error since $\log X\ge\log T$. By (14) and the effective lower bound on $\Delta$, the latter minimum is at least $\exp(-O(y\log(2y)))$. In all cases we obtain

$$
 \sum_p(\log p)w(p/X)V(p)
 \ \gg_w\ X\exp(-O(H\log(2H))).
$$

The pointwise inequality for $V$ and nonnegativity of $w$ convert this into the same lower bound divided by $\|w\|_\infty\log X$ for the number of desired primes. As $H=L^{3+\delta}$ and $\delta<\varepsilon$, this proves the theorem.

## 6. Prescribing the first certificate and many decompositions

**Corollary.** Keep $X,B,L,\alpha,\varepsilon$ as in the theorem. Let $R_1<\cdots<R_j$ be any prescribed primes greater than $B$, all $3\bmod4$, with $j\ge1$ and

$$
 \sum_{i=1}^j \log R_i\le L^3.
$$

The same lower bound, with a possibly different constant, holds with the extra conditions $p\equiv-1\bmod R_i$ for every $i$. If $R_1\le2B$, we may also insist that the least certificate modulus in the seven rows is **exactly $R_1$**. In either case every counted prime has at least $2^{j-1}$ distinct decompositions, even up to permutation.

For a fixed prime $R\equiv3\bmod4$, the elementary version of prescribing the first modulus is immediate. Impose $p\equiv1$ modulo $\operatorname{lcm}(1,\ldots,R-1)$ and $p\equiv-1\bmod R$. The square obstruction excludes every smaller modulus and II.2 works at $R$. Dirichlet's theorem supplies infinitely many primes. For $R>7$ one can also impose $p\equiv1\bmod840$. For comparison, [Dahan, Theorem 9.7(a)](https://arxiv.org/pdf/2611.08717) uses a least prime in a progression fixed at $1$ to obtain a logarithmic lower bound for Type II witness sizes along an infinite sequence. Our quantitative corollary allows prescribed primes varying with $X$ and retains the lower bound in every sufficiently large dyadic interval.

**Proof.** In the case $R_1\le2B$ first replace the sieving cutoff by $R_1-1$. All estimates in the proof are uniform for cutoffs between $B$ and $2B$, since the logarithm changes by at most $\log 2$. Otherwise keep the cutoff $B$. In both cases $Q_*:=\prod_i R_i$ is coprime to the entire sieving modulus $P$. On the unit group modulo $PQ_*$ use

$$
 V_*(v)=V(v\bmod P)\,\boldsymbol 1_{v\equiv -1\bmod Q_*}.
$$

The constant Fourier coefficient is divided by $\varphi(Q_*)$, costing at most $\exp(L^3)$. Every other coefficient is multiplied by a number of absolute value $1/\varphi(Q_*)$ relative to its corresponding coefficient on the first factor. Thus all bounds on ratios to the constant coefficient persist. The conductor bound in (13) may be multiplied by $Q_*$, still giving $\log T=o(\log X)$ with $T$ adjusted accordingly. A real character without a nontrivial component on the old free primes has conductor at most (14) times $Q_*$. Its logarithm remains $O(H\log(2H))$. The argument of Section 5 now gives the claimed count, since $Q_*\le\exp(L^3)<X/2$ for large $X$.

For each product $S$ of an odd number of distinct prescribed primes we have $S\equiv3\bmod4$ and $S\mid p+1$. Put

$$
 d=\frac{S+1}{4},\qquad v=\frac{p+1}{S}.
$$

Then row II.2 works with $a=1$, $f=S$, and explicitly

$$
 \frac4p=\frac1{dv}+\frac1{pd}+\frac1{pdv},
$$

since $p+v+1=(S+1)v$. The first denominator $dv=(p+1)(1+1/S)/4$ is less than $p$ and strictly decreases with $S$. The other two denominators are at least $p$, proving distinctness. In particular $S=R_1$ gives the certificate needed for the exact minimum.

For example, take $j=\lfloor L^2/2\rfloor$ distinct primes $3\bmod4$ in $(B,2B]$, available for large $X$ by the prime number theorem in arithmetic progressions. They meet the product bound. We obtain primes with a prescribed first certificate in that interval and at least $\exp(c(\log X)^{2\alpha})$ distinct decompositions for an absolute $c>0$.

## What remains

The theorem forces a large modulus in every row of the table, and the corollary supplies decompositions at selected larger moduli. Neither statement gives pointwise coverage of all primes or produces a counterexample to the Erdős–Straus conjecture.
