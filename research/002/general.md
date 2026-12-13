[Technical notebook](notes.md) · [Exact verifier](general.py) · [Separate filtered question](filtered.md)

# Reversal of the full Type I and Type II counts at numerator 66

[Xinyang Jiang, arXiv:2609.09204v1, Conjecture 8.11 on p. 21](https://arxiv.org/pdf/2609.09204v1#page=21) asked whether $p\equiv-1\bmod m$ forces the strict inequality $f_{\rm I}^{(m)}(p)>f_{\rm II}^{(m)}(p)$ for $m\ge3$ and prime $p\nmid m$. We use exactly the two ordered-pair counts of that version for $m/p=1/x+1/y+1/z$. The author [withdrew the paper](https://arxiv.org/abs/2609.09204) citing errors. We treat its explicitly numbered questions as mathematical statements in their own right. We have no information on whether these particular failures were known to the author.

**The answer to 8.11 is no.** Here are two exact counts, with $p=mM-1$.

| $m$ | $M$ | $p$ | Type I | Type II |
| ---: | ---: | ---: | ---: | ---: |
| 66 | 787 | 51,941 | 9 | 9 |
| 66 | 11,887 | 784,541 | 11 | 13 |

In Type I just one denominator is a multiple of $p$ and we order the remaining two. In Type II just one denominator is coprime to $p$ and we order the two multiples. In each type the distinguished denominator has a fixed position, so we count each sorted triple twice unless two entries agree. The second row also reverses the inequality with **unordered** counts, six against seven. Neither example concerns the unfiltered inequality for numerator four.

## 1. Complete enumeration

For $m\ge4$ and $p>m$ prime, put the smallest denominator first. Then $p/m<x\le3p/m<p$. For $e=mx-p$ and $t=px$ the remaining equation is
$$
 (ey-t)(ez-t)=t^2.
$$
Both factors are positive. Take the smaller factor $D\le t$. It has the form $p^i d$ with $0\le i\le2$ and $d\mid x^2$, since $x<p$. The test $e\mid D+t$ suffices for both divisions by $(e,t)=1$. Set
$$
 y=(t+D)/e,\qquad z=(t+t^2/D)/e
$$
and keep $x\le y$. This lists every sorted triple exactly once. The [standard-library verifier](general.py) checks primality by trial division, prints every triple, checks the cleared identity and counts the pairs. Run `python3 general.py` with assertions enabled.

For $p=784\,541$ the following table gives all smallest denominators and their multiplicities. Repeated values in an entry refer to different sorted triples.

| Type | Weight two | Weight one |
| --- | --- | --- |
| I | 11,887 (three times), 11,888, 22,656 | 23,774 |
| II | 11,887, 11,889, 11,890, 11,892, 11,896, 11,897 | 11,887 |

## 2. A family with a small exceptional set

The example $11\,887=180\cdot66+7$ suggests the following more precise result.

**Theorem.** Set $Q=180$, $B=7$. For $m$ a positive multiple of $2\cdot11\cdot17\cdot43$ let
$$
 M=Qm+B,\qquad p=mM-1.
$$
For each $\varepsilon>0$, outside at most $O_\varepsilon(X^{2/3+\varepsilon})$ integers $m\le X$, whenever $M$ and $p$ are both prime the counts are **exactly 9 and 13**. The exceptional-set estimate is unconditional. The [Bateman–Horn conjecture for two polynomials](https://arxiv.org/abs/1807.08899) would imply infinitely many such reversals.

Indeed after the substitution $m=(2\cdot11\cdot17\cdot43)s$, the two polynomials in $s$ have positive leading coefficients, are primitive and irreducible, and are not proportional. For the quadratic use the nonsquare discriminant $769$ before substitution. At primes dividing the step the two values are $7,-1$ modulo that prime. At $3$ the linear polynomial is a nonzero constant and the other has one root. At larger primes outside the step at most three classes are forbidden. Thus the product has no fixed prime divisor. Bateman–Horn would give $\gg X/(\log X)^2$ admissible $m$ with both values prime, exceeding the exception bound.

### Exact parameter counts for prime inputs

Throughout the proof assume $M,p$ prime. For Type II the single denominator not divisible by $p$ is $x=M+r$, $r\ge0$. Since $1/Y+1/Z=e/x$ for the other denominators $pY,pZ$, we have $e=mr+1\le2x$ and hence $x\le p/(m-2)<p$. The ordered count at this $x$ is
$$
 \#\{d\mid x^2:d\equiv-x\bmod e\}.
 \tag{1}
$$
This follows by factoring $(eY-x)(eZ-x)=x^2$. The layer $r=0$ gives three. For positive $r$ the pairing $d\leftrightarrow x^2/d$ has no fixed point, since $e>2$ and $(x,e)=1$.

For Type I let $x=M+r$ be the smaller denominator coprime to $p$ and $z$ the other. We have $r\ge0$ and $x\le 2p/(m-1)<p$ because the multiple of $p$ contributes at most $1/p$. In the factorization of §1 assign $y$ to the multiple of $p$. Then $ez-px$ is coprime to $p$, so
$$
 ey-px=p^2d,\qquad ez-px=x^2/d,\qquad d\mid x^2.
$$
Integrality is equivalent to $d\equiv r\bmod e$ since $p\equiv mx$ and $mr\equiv-1\bmod e$. The ordering condition $z\ge x$ becomes $d(e-p)\le x$. For $r<M$ it is automatic and strict. For $r\ge M$, $d\ge r$ and $e-p\ge2$ force $r=M$, $d=M$, a tie. Hence
$$
 f_{\rm I}^{(m)}(p)=
 1+2\sum_{0\le r<M}\#\{d\mid (M+r)^2:d\equiv r\bmod mr+1\}.
 \tag{2}
$$
In (2) the term $r=0$ gives six after weighting. At $r\ge1$ the choice $d=r$ requires $r\mid M^2$, leaving only $r=1$ below $M$. This gives two more. All other contributions are positive integers $r,t,v$ with $r<M$ satisfying
$$
 (Qm+B+r)^2=v\big(r+t+mrt\big).
 \tag{3}
$$

### Type II is eventually constant

At $r\ge1$ restrict to $d<x$ in (1). We have $x+d=k(mr+1)$ for some $k\ge1$. Both $r$ and $k$ are bounded independently of $m$ since $mr+1\le2x=2(Qm+B+r)$. Thus
$$
 d=(kr-Q)m+k-B-r.
$$
If the slope is negative this is eventually impossible. If positive, $d\mid x^2$ implies
$$
 d\mid ((kr-Q)x-Qd)^2=k^2(r(B+r)-Q)^2,
$$
a nonzero constant since $r^2+7r-180$ has nonsquare discriminant. This is also eventually impossible. The constant case has $kr=Q$ and $d=Q/r-B-r>0$. The entire list is

| $r$ | 1 | 2 | 3 | 4 | 5 | 6 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $d$ | 172 | 81 | 50 | 34 | 24 | 17 | 4 | 1 |
| $d\mid x^2$ | No | Yes | Yes | No | Yes | No | Yes | Yes |

For the exclusions reduce $x$ modulo $43,17,17$, respectively. For the inclusions use $x=180m+7+r$. This proves $3+2\cdot5=13$ for all sufficiently large $m$ under the theorem's assumptions.


### Counting the extra Type I solutions

For (3) and $m\le X$ we have $rtv\ll m\le X$ since $r<M$. At least one of $rt,rv,tv$ is $O(X^{2/3})$. Each kind of pair admits $O(X^{2/3}\log(2X))$ choices. We show that these pairs yield in total only $O_\varepsilon(X^{2/3+\varepsilon})$ exceptional $m$. In what follows the divisor bound on a nonzero integer polynomially bounded in $2X$ is $O_\eta(X^\eta)$ for any $\eta>0$. Write $A_r=r(B+r)-Q$.

* **Fix $r,t$.** Then $d=r+t+mrt$ divides $(rtx-Qd)^2=(tA_r-Qr)^2$, so the divisor bound works unless $tA_r=Qr$. This requires $A_r>0$ and $A_r\le Qr$, hence $r\le 2Q+B$. The possible pairs $(r,t)$ are $(11,110),(12,45),(15,18),(18,12),(20,10)$. In each case $v=Qx/(rt)$ would be integral. In lowest terms the coefficients $Q/(rt)$ are $18/121,1/3,2/3,5/6,9/10$. For $r=11$ use $11\mid m$ and $x\equiv18\bmod11$. The other cases are impossible modulo $3,3,2,10$ respectively.
* **Fix $r,v$.** Reducing (3) modulo $mr+1$ after multiplication by $r^2$ gives $mr+1\mid A_r^2-r^3v$. The zero case requires $r\mid Q^2$. Among divisors of $Q^2$ the only possibilities for $(r,v)$ are $(1,29584)$ and $(4,289)$. The necessary condition $v\mid x^2$ fails modulo $43$ and $17$, respectively.
* **Fix $t,v$.** View (3) as a quadratic in $r$. Its discriminant must be an integer square. As a polynomial in $m$ it is
  $$
  D(m)=v\big((v-4Q/t)(mt+1)^2+4(Q/t-B)(mt+1)+4t\big).
  $$
  If $vt=4Q$ there are only finitely many pairs, and the linear coefficient is nonzero because $B\nmid Q$. Each gives $O(\sqrt X)$ possible squares. Otherwise the discriminant of this quadratic in $m$ vanishes only if $vt=(Q/t-B)^2+4Q$. In particular $Q/t$ is integral since a rational number with integral square is integral. Testing $t\mid Q$ gives only $(t,v)=(1,30649),(4,541)$. Their leading coefficients $vt(vt-4Q)$ are nonsquares, since $vt$ is respectively $30649$ and $2164$, both nonsquares, and $vt-4Q$ is a nonzero square. Thus even a repeated-root polynomial can take square values only at its root in these two cases. All remaining pairs are covered by the lemma below.

All finite lists in this argument follow by the indicated bounded substitutions. They can also be reproduced by the [parameter check](parameters.py). This completes the count of extra solutions of (3) and proves the theorem.

**Lemma.** Let $a,b,c$ be integers of size at most $O(X^K)$ with $a(b^2-4ac)\ne0$. At most $O_{K,\eta}(X^\eta)$ integers $1\le m\le X$ have $am^2+bm+c=y^2$.

**Proof.** Write $a=Dw^2$ with $D$ squarefree and signed. Then
$$
 u^2-Dz^2=b^2-4ac,\qquad u=2am+b,\quad z=2wy.
$$
All variables are polynomially bounded. If $D=1$ the result follows by factoring $(u-z)(u+z)$. Otherwise divide by the gcd of $u,z$, whose square divides the nonzero right side. Write $h$ for the resulting nonzero right side and reuse $u,z$ for the primitive pair. Then $(z,h)=1$, so $u\equiv\lambda z\bmod |h|$ where $\lambda^2\equiv D\bmod |h|$. There are at most $4\cdot2^{\omega(|h|)}$ such classes, where $\omega$ counts distinct prime factors. Indeed at odd primes away from $D$ each of at most two roots lifts uniquely, at $2$ an odd unit has at most four roots, and at primes dividing $D$ squarefreeness permits only exponent one in $h$.

Within a class the quotient of $u_1+z_1\sqrt D$ by $u_2+z_2\sqrt D$ has norm one and is in $\mathbb Z[\sqrt D]$, since both $u_1u_2-Dz_1z_2$ and $z_1u_2-u_1z_2$ are multiples of $h$. For $D<0$ there are at most four such units. For $D>1$ any such unit of absolute value greater than one has absolute value at least $2+\sqrt3$, because the half sum of its absolute value and the reciprocal is a positive integer greater than one. The absolute values of the original elements lie between reciprocal polynomial bounds by their nonzero norm. Thus each class has $O_K(\log(2X))$ possibilities, allowing both signs. The divisor bound absorbs the choices of gcd and class and the logarithmic factor. $\square$
