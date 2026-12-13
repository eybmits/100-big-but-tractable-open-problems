[Technical notebook](notes.md) · [Short continued fractions](short.md) · [Two divisor tests](moments.md)

# A nonresidue in a linear form

Let $p\equiv1\bmod24$ be prime. A tempting strategy is to look for a prime $q$ which is a quadratic nonresidue modulo $p$ and divides a small linear form $ap+b$. The two divisor tests require more information about a divisor of this form. We quantify the difference.

Write $\ell(p)$ for the least positive quadratic nonresidue modulo $p$. Define
$$
 R(p)=\min\{ab:a,b\ge1,\ (a,b)=1,\ \exists\ q\text{ prime with }q\mid ap+b,\ (q/p)=-1\}.
$$
The minimum exists and $R(p)<\ell(p)$. In fact $\ell(p)$ is prime by minimality. Take $a=1$ and let $b$ be the least positive residue of $-p$ modulo $\ell(p)$.

## The limit of a short continued-fraction argument

If $t=R(p)\le4$, the prime $q$ witnessing the minimum always gives a solution by the [short continued-fraction test](short.md). Indeed the coprime pairs of product $t$ have at least one entry equal to one, so $q\mid p+t$ or $q\mid tp+1$. As $q\ge\ell(p)>t$, reciprocity gives
$$
 -1=(p/q)=(-t/q).
$$
Hence $q\equiv-1\bmod t$. For $t=1,2$ this is automatic, for $t=3$ it is the supplementary criterion for $-3$, and for $t=4$ it follows from $(-1/q)=-1$.

If $q\mid p+t$, then $q<p$ since $t<\ell(p)$ rules out $p+t=q$. The remainder $-p\bmod q$ is $t$, which divides $q+1$ as required. Otherwise put $q'=(tp+1)/q$. Then $(q'/p)=-1$, so $q'>t$ and $q<p$. Now $q'\equiv-1\bmod t$ as well. Since $t\ge2$ in this case, $r=(q+1)/t<q$ and
$$
 p=q(q'+1)/t-r.
$$
Again the remainder divides $q+1$.

The inference breaks at **five**. For $p=908\,041$, all prime divisors of $p+t$ and $tp+1$ for $1\le t\le4$ are quadratic residues modulo $p$. The same holds for $p+5$. But
$$
 5p+1=2\cdot3\cdot11\cdot68\,791
$$
has two nonresidue primes, $11$ and $68\,791$. Every divisor reduces to $1,2$ or $3$ modulo $5$. In particular no nonresidue divisor of $5p+1$ is $-1\bmod5$. For each of the two witnessing primes $q$, the least positive remainder $-p\bmod q$ is $(4q+1)/5$. The values $9$ and $55\,033$ do not divide $q+1$ in the respective cases, so neither $q$ is short. Neither of the two divisor tests $f\equiv-1,-p\bmod4ab$ with $f\mid ap+b$ works for any coprime pair $ab\le5$. Yet $c=76$ gives a short nonresidue, with remainder seven, so the example has a solution. The [finite check](nonresidue.py) verifies the claims by trial division and includes the three denominators.

## How rare is the absence of all these nonresidues?

For $K\ge1$ integral put $M=\#\{(a,b):a,b\ge1,\ (a,b)=1,\ ab\le K\}$. Thus $M\asymp K\log(2K)$, for example by summing $\lfloor K/a\rfloor$ and using Möbius inversion to remove the gcd. There are absolute constants $C,c>0$ such that when $M\log(2K)\le c\log X$ the number of primes $p\le X$, $p\equiv1\bmod24$ with $R(p)>K$ is at most
$$
 O\left(X^{1/2}+\frac{XM}{\log X}
           \left(\frac{C M\log(2K)}{\log X}\right)^{M/2}\right).
 \tag{1}
$$
In particular for $K$ a sufficiently small constant times $\log X/(\log\log X)^2$, this bound is $O(X\exp(-c'\log X/\log\log X))$ for some $c'>0$.

For fixed $K$ the logarithmic exponent in the denominator is $1+M/2$. For $K=1$ the order $X/(\log X)^{3/2}$ is sharp. Indeed [Fuchs, Hsu, Rickards, Schindler and Stange, Theorem 1.1(2)](https://arxiv.org/pdf/2504.20289#page=1) supplies $\gg X/(\log X)^{3/2}$ primes $p\equiv1\bmod105$ of the form $u^2+v^2-1$, $(u,v)=1$. Use $D=-4$, $A=-1$, $B=1$, $m=105$ and residue one. The leading coefficient is one, $D\not\equiv5\bmod8$, and the modulus is coprime to both $2DB$ and $1-A$. As $p$ is odd, $u,v$ must both be odd by primitivity. Thus $p\equiv1\bmod8$, and so $p\equiv1\bmod840$. Every odd prime divisor of $p+1$ is $1\bmod4$, and therefore a quadratic residue modulo $p$ by reciprocity. The prime two is also a residue. Hence $R(p)>1$.

### Proof of (1)

Let $w=100(2K)^4$, $z=X^{1/(100(M+1))}$ and $Y=X^{1/10}$. By taking $c$ small we have $z>w$. For primes $q\le z$ exclude the residue zero, thereby sieving all primes above $z$. At each $q>w$ up to $z$ also exclude all classes
$$
 p\equiv -b/a\bmod q,\qquad
 (a,b)=1,\quad ab\le K,\qquad (-ab/q)=-1.
$$
This is necessary for a prime with $R(p)>K$ by quadratic reciprocity. These classes are nonzero and distinct for different pairs, since $q>K^2$. If $\nu_q$ counts all exclusions, then $\nu_q=1$ for $q\le w$ and otherwise
$$
 \nu_q=1+\tfrac12 M-\tfrac12 S(q),\qquad S(q)=\sum_{(a,b)=1,\ ab\le K}(-ab/q).
$$

We claim $\sum_{w<q\le z} S(q)/q=O(M)$, uniformly. Use the same definition of $S(n)$ on odd integers, with Jacobi symbols. On $U<n\le2U$, $U\ge w$, expansion of the second moment gives
$$
 \sum_{n\ {\rm odd}}|S(n)|^2\ll_\eta U K^{1+\eta}+K^2 M^2 .
$$
Here the sum is restricted to that interval. Group $j=ab$ with weight $2^{\omega(j)}$, the number of ordered coprime factorizations. A product $jj'$ that is not a square gives a nonprincipal character on odd integers of period dividing $4jj'$, hence an error $O(K^2)$ per pair of factorizations. The pairs with $jj'$ a square have the same squarefree part $d$. Their total weight is $\ll_\eta K^\eta\sum_{d\le K}K/d\ll_{2\eta} K^{1+2\eta}$ by the divisor bound. Rescale $\eta$ to get the display.

By Cauchy–Schwarz each dyadic interval of primes above $w$ therefore contributes $O(K^{5/8})$ to the sum of $|S(q)|/q$, taking $\eta=1/4$. Sum this up to $\exp(K^{1/4})$, costing $O(K^{7/8})$. Above both cutoffs use [Siegel–Walfisz, Theorem 5.4](https://arxiv.org/pdf/1403.4085#page=12) on each nonprincipal character $(-ab/\cdot)$, of modulus at most $4K\le4(\log U)^4$ at the lower end $U$ of any remaining interval. Use exponent five for the logarithmic modulus bound and absorb bounded $U$ into the constant. The constants here need not be effective. Partial summation gives a bounded total per character, since any fixed negative power of $\log U$ is available for the relative error. This proves the claim.

Mertens' estimate now gives
$$
 \prod_{q\le z}(1-\nu_q/q)
 \ll \frac1{\log z}
      \left(\frac{C_0\log(2K)}{\log z}\right)^{M/2}.
$$
To apply the [Selberg upper-bound sieve, Lemma 29 and Theorem 30 in Tao's notes](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/), take squarefree weights supported up to $Y$. The sieve denominator is the sum, over squarefree $d\le Y$ supported on primes at most $z$, of $\prod_{q\mid d}\nu_q/(q-\nu_q)$. It is at least half the unrestricted product sum. Indeed normalize the unrestricted sum to a probability distribution. The expected $\log d$ is
$$
 \sum_{q\le z}\nu_q\frac{\log q}{q}\le (M+1)(\log z+O(1))<\tfrac12\log Y.
$$
The inequality holds for all large $X$ by the choice of constants. The absolute-value-one bound on the weights gives total error $O(Y^4)$ since each lcm of two supported indices contributes at most that lcm in counting errors. The resulting bound is at most twice $X$ times the product above, plus $O(Y^4+z)$ including the discarded small primes. Substituting $z$ proves (1).

The small exceptional set in (1) is for an auxiliary test. Even complete success at finding a nonresidue would still require an additional argument to turn it into a divisor with the prescribed residue. The example at height five rules out relying on the minimizing pair alone.
