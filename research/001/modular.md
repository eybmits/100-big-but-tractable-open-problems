# Large modular common factors with a sparse polynomial

[Technical notebook](notes.md) · [Short modular multiples](salem/congruence.md) · [Characteristic-zero factor estimate](bounds/factor.md)

Let $P$ be a noncyclotomic irreducible monic integer polynomial of degree $d$ with $P(0)\ne0$, and $h=\log M(P)$. Fix any prime $p$. Let $\bar U\in\mathbb F_p[X]$ be nonzero of degree $N\ge1$ with $k$ terms. Suppose
$$
g=\deg\gcd(P\bmod p,\bar U)\ \ge\ \eta d,\qquad 0<\eta\le1 .
$$
Common factors are counted with their multiplicities in the gcd. We obtain the degree-free estimate
$$
h\ \gg\ \frac{d}{N}\exp\left(-C k\log(2k/\eta)\right)
\tag{1}
$$
for an absolute $C$. Thus **even one** prime with a bounded-term relation of degree $O(d)$ holding on a fixed positive fraction of the reduction suffices for a gap. The constant is independent of the prime, residues and exponents. The relation may already hold in characteristic zero. The [short-multiple argument](salem/congruence.md) gives much better numerical constants when applicable.

For related results on congruences, see [Silverman](https://arxiv.org/abs/1008.3649), [Samuels](https://arxiv.org/abs/1408.5045) and [Jha and Thangadurai](https://arxiv.org/abs/2610.33631). This argument concerns a partial common divisor of an arbitrary sparse polynomial. No priority claim is intended.

## 1. Find a set of exponents with small relative boundary

Let $U$ lift $\bar U$ with exactly the same exponents. For each integer $m\ge0$, let $S_m$ consist of all sums of at most $m$ exponents of $U$, allowing repetitions and the empty sum. Then
$$
|S_m|\le (m+1)^k,\qquad |S_{2m}|\le 2^k |S_m|.
$$
For the second bound write each multiplicity as twice an integer plus zero or one, then collect the even parts.

Put $x=k/\eta\ge1$, $j=\lceil 200 x\log_2(2x)\rceil$ and $l=\lceil4x\rceil$. For some $D$ a multiple of $j$ in $(lj,2lj]$,
$$
s'=|S_{D-j}|\ \ge\ (1-\eta/4)s,\qquad s=|S_D|.
$$
Otherwise the growth factor across $l$ steps would exceed $(1-\eta/4)^{-l}\ge e^k>2^k$. Our choices ensure
$$
\log_2 s\le k\log_2(D+1)\le j\eta/4,\qquad
\log(D+1)\ll\log(2x).
\tag{2}
$$
Indeed $D+1\le 2011 x^2\log_2(2x)$ and $\log_2(D+1)\le 15\log_2(2x)$.

## 2. A nonzero integer auxiliary polynomial

In the free module over $\mathbb Z/p^j\mathbb Z$ indexed by $S_D$, take the subgroup of coefficient vectors of $U^j W$ with $W$ supported on $S_{D-j}$. Multiplication by $U^j$ is injective on that domain since its leading coefficient is a unit modulo $p^j$. The subgroup has order $p^{js'}$.

Among the integer vectors on $S_D$ with entries between zero and $\lfloor p^{j\eta/2}\rfloor$, two lie in the same coset after reduction. Indeed their count exceeds $p^{js\eta/2}$ and there are only $p^{j(s-s')}$ cosets. Subtraction gives a nonzero integer polynomial $V$ of degree at most $DN$, satisfying
$$
V=U^j W+p^j Z,\qquad
\sum_i |V_i|\le s p^{j\eta/2}\le p^{3j\eta/4}.
\tag{3}
$$
Here $W,Z$ are integer polynomials and the last bound uses (2).

## 3. Multiplicity without a squarefreeness assumption

Consider multiplication on the free module $\mathbb Z[X]/(P)$ in the power basis. Write $T$ for the matrix of multiplication by $U$. Its rank modulo $p$ is $d-g$, since over the field the kernel consists exactly of the multiples of $(P\bmod p)/\gcd(P\bmod p,\bar U)$ in the quotient. Each minor of size $r$ is divisible by $p^{(r-d+g)_+}$. This follows by row reduction modulo $p$ on the submatrix, lifting the elementary operations with determinants prime to $p$. Cauchy–Binet then gives divisibility by $p^{j(r-d+g)_+}$ for each such minor of $T^j$ times any integral matrix, meaning the product $T^j W(T_X)$ in (3) with $T_X$ multiplication by $X$.

Expand the determinant for multiplication by $V$ using (3). Group the terms according to the $r$ columns taken from multiplication by $U^j W$. Expanding in minors along those columns gives valuation at least
$$
j(r-d+g)_+ + j(d-r)\ge jg .
$$
Thus the determinant, which equals the resultant $\operatorname{Res}(P,V)$, is divisible by $p^{jg}$. This works at ramified primes too.

## 4. Two outcomes

If the resultant is nonzero, its modulus is at least $p^{j\eta d}$. Bounding $V$ at every conjugate by its coefficient length times $\max(1,|\alpha|)^{DN}$ gives
$$
p^{j\eta d}\le p^{3j\eta d/4}\exp(DNh),\qquad
h\ge\frac{d}{N}\frac{j\eta\log p}{4D}.
$$
If the resultant is zero, $P$ divides $V$ by irreducibility. The [dominant-coefficient factor estimate](bounds/factor.md) in characteristic zero gives
$$
h\gg \frac d{DNs^2}
$$
since a nonzero polynomial with at most $s$ terms has at least one coefficient of modulus at least $1/s$ times its coefficient length. Both outcomes imply (1) by (2).

For example, (1) applies if the coefficients of $P$ modulo some prime are periodic with a bounded period on each of a bounded number of consecutive intervals. Multiply the reduction by the product of $1-X^a$ over the periods. For each interval, its own factor leaves only boundedly many terms at the two ends. Multiplication by the other factors still leaves a bounded number of terms overall, and the degree is $d+O(1)$. This example permits the prime and the residue words to vary. We have no proof that an arbitrary hypothetical sequence of very small positive measures admits any such sparse modular relations.

## 5. Two extensions

If $P$ is instead a primitive irreducible nonmonic polynomial of leading coefficient of modulus at least two, the estimate (1) is immediate. Indeed $N\ge\eta d$ and $h\ge\log 2$, so an adjustment of the absolute constant suffices. For small additive growth of the exponent set there is a stronger [rank refinement](salem/additive.md) of the monic case.

The second case in Section 4 can also be improved to $h\gg d/(DNs)$ without any assumption on additive growth. In Section 2 take a largest coset in the box. It contains at least $(1+\lfloor p^{j\eta/2}\rfloor)^{s/2}$ points by the same count. If all differences are multiples of $P$, they span a real subspace of dimension at least $s/2$, since projection of an affine space of dimension $b$ onto some $b$ of its coordinates is injective. The projection argument in [the additive estimate](salem/additive.md) then gives the stated improvement. Equivalently, the integer differences are rational relations and the [Gram matrix rank bound](relative.md) applies with $K=\mathbb Q$.
