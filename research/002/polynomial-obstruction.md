[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Finite lists of formulas on nonsquare progressions

**Partial result for the Erdős–Straus problem, 13 December 2026.** This note proves a limitation on polynomial constructions and gives a converse construction for certain congruence classes. It makes no claim that any integer fails to have a decomposition.

A formula is a triple of polynomials in the variable $p$. It works at $p$ when all three values are positive integers and their reciprocals sum to $4/p$. The argument also permits rational functions with rational coefficients. A finite list can use any rule to choose among its members.

## Theorem

For every prime $q\ge 5$ there is a subset $S_q$ of the units modulo $q$ such that, for every $\varepsilon>0$,

$$
 |S_q|\ll_\varepsilon q^{1/2+\varepsilon}.
$$

If $r\notin S_q$ is a unit, $m$ is any positive integer coprime to $q$, and a finite list of formulas is prescribed, then infinitely many primes

$$
 p\equiv r\pmod q,\qquad p\equiv1\pmod m
$$

are missed by the entire list. In fact they include all sufficiently large primes of some primitive arithmetic progression.

Thus even among the $(q-1)/2$ nonsquares modulo a large prime $q$, a proportion tending to one defeat every finite list. For $q>7$ we may choose $m$ divisible by $840$ or by every prime below $q$. The latter choice, with $8\mid m$, makes $q$ the least positive quadratic nonresidue modulo each missed prime when $r$ is a nonsquare, by quadratic reciprocity. The list may use arbitrary auxiliary moduli and may depend on $q,r,m$.

The familiar square obstruction rules out polynomial formulas on a progression containing a unit square. Here the progression can be disjoint from all squares. The theorem does not rule out choosing parameters by factorization, using an infinite family of identities, or proving existence by other methods.

## Input and notation

We use [Elsholtz and Tao, Proposition 1.9](https://arxiv.org/pdf/1107.1010), which classifies the congruence families needed to cover primes solved by polynomial identities. Their Proposition 1.7 and Section 3 provide the divisor-counting method used below. Their Proposition 1.6 explains the obstruction from odd squares. The additional step here is to impose the residue $1$ away from $q$ and count the resulting congruences by transferring them to representations of powers of $q$.

A polynomial with integral values at infinitely many integers has rational coefficients by interpolation. A rational function over $\mathbb Q$ with integral values at infinitely many positive integers must be a polynomial. Indeed, divide off its polynomial part. The proper fraction tends to zero, while its values at the specified integers lie in a fixed discrete subgroup of $\mathbb Q$ because the polynomial part has bounded denominators. It therefore vanishes identically.

Any triple working at infinitely many primes satisfies the rational-function identity identically, and all its polynomials are eventually positive. Their integrality is periodic modulo a common coefficient denominator. The residue classes contributing infinitely many primes are primitive. Hence Proposition 1.9 applies to each of them. Triples working at finitely many primes can be discarded. We need only the following seven families, in the notation of that proposition, with all parameters positive integers.

| Family | Congruences | Conditions |
|---|---|---|
| I.1 | $p\equiv-f\bmod 4ad$ | $f\mid 4a^2d+1$ |
| I.2 | $p\equiv-f\bmod 4ac$, $ap\equiv-c\bmod f$ | $(4ac,f)=1$ |
| I.3 | $p\equiv-f\bmod 4cd$, $p^2\equiv-4c^2d\bmod f$ | $(4cd,f)=1$ |
| I.4 | $ep\equiv-1\bmod 4ab$ | $e\mid a+b$, $(e,4ab)=1$ |
| II.1 | $p\equiv-e\bmod 4ab$ | $e\mid a+b$, $(e,4ab)=1$ |
| II.2 | $p\equiv-4a^2d\bmod f$ | $4ad\mid f+1$ |
| II.3 | $p\equiv-4a^2d-e\bmod 4ade$ | $(4ad,e)=1$ |

In the last row one may equivalently use $p\equiv-e\bmod 4ad$ and $p\equiv-4a^2d\bmod e$. The modulus of a row means the product of its coprime moduli. Write $(a,b)$ for the greatest common divisor of $a,b$ and use $\ll_\varepsilon$ for a bound with a constant depending at most on $\varepsilon$.

## Two counts

Let $B(N)$ count quadruples $(u,v,A,D)$ of positive integers satisfying

$$
 E=\frac{u+v}{A}\in\mathbb N,\qquad N=4Duv-E.
 \tag{1}
$$

Let $C(N)$ count quadruples $(c,h,d,t)$ of positive integers satisfying

$$
 Nt=4cdh-1,\qquad t\mid c+h.
 \tag{2}
$$

We do not impose coprimality here. We have

$$
 B(N)\ll_\delta N^{2/5+\delta},\qquad C(N)\ll_\delta N^{1/2+\delta}
 \tag{3}
$$

for every $\delta>0$. We include the details to cover the parameter counts, since they need not count distinct decompositions. We use the elementary divisor bound in the form that a positive integer of size $O(N^K)$ has $O_{\delta,K,j}(N^\delta)$ ordered factorizations into any fixed number $j$ of positive factors.

In (1) assume $u\le v$ by symmetry. Then $N\ge2Duv$ and $DuAE=Du(u+v)\le N$. Thus

$$
 E^2(uD)(uA)(DA)\le N^2.
$$

At least one of $E,uD,uA,DA$ is $\le N^{2/5}$. For fixed $E$ factor $N+E=4Duv$. For a fixed product split it into its two factors, then use the corresponding identity

$$
 \begin{aligned}
 N+4Du^2 &= E(4DuA-1),\\
 AN+u &= v(4DuA-1),\\
 4DA^2N+1 &= (4DAu-1)(4DAv-1).
 \end{aligned}
$$

Each factorization leaves at most one possible tuple. All quantities to be factored are polynomially bounded in $N$, proving the first estimate.

For a short proof of the second bound, put $b=(c+h)/t$ in (2). Direct addition gives
$$
 \frac4N=\frac1{Ncdh}+\frac1{bcd}+\frac1{bhd}.
$$
Each sorted triple gives at most three choices for $Ncdh$. Its size is polynomial in $N$ by the usual bounds on successive denominators. Each ordered factorization of $cdh$ fixes $t,b$ and thus the parameter tuple. The second estimate follows from the [square-root bound](pointwise.md).

Here is also a direct argument using the parameters, useful for the [local refinement](tangent-lines.md). In (2) assume $c\le h$ and put $b=(c+h)/t$. Then

$$
 R=4cdb-N=\frac{4c^2d+1}{t}
$$

is a positive integer, and $R\le N+2$ since $4c^2d\le Nt+1$. Thus $cdb\ll N$. For fixed $bd$ split the product, then use $R\mid N^2+4b^2d$ since $N\equiv4cdb\bmod R$ and $R\mid4c^2d+1$. For fixed $cb$ split the product and use $R\mid Nc+b$ by the same reasoning. In both cases $R$ determines the final missing factor of $4cdb=N+R$, then $t$ and $h$. This handles all tuples with $\min(bd,cb)\le\sqrt N$ within the claimed bound.

In the rest, $c,d\ll\sqrt N$. Here we adapt the [two-factor comparison](pointwise.md) directly, keeping the count of tuples with no coprimality restrictions. Subdivide $c,d,R,t$ into dyadic intervals with respective scales $U,H,F,G$. All variables are polynomial in $N$ since $Rt=4c^2d+1$ and $h=bt-c$, and $FG\ll U^2H$. Fix one reference tuple per represented $c$ within the box. Since $Nt\equiv-1\bmod4c$, the factor $N$ is invertible there. By $R\equiv-N\bmod4c$ we can write

$$
 R-R_0=4ci,\qquad t-t_0=4cj.
$$

Subtract the identities for $Rt$ and $R_0t_0$, divide by $4c$, multiply by $N$ and reduce modulo $c$. The result is $c\mid i+N^2j$. The signed pairs with $ij\ne0$ number $O(FG/U^2)=O(H)$ over the entire box. If $i+N^2j\ne0$, its divisors give $O_\delta(N^\delta)$ possibilities for $c$. Then $R,t$ are determined by the reference for that $c$, and hence so are $d,b,h$.

If $i=0$ or $j=0$, the product $bd$ or $dh$ is fixed for this $c$, with only a divisor number of possibilities. If $i+N^2 j=0$, then $R+N^2t+2N=4cd(b+Nh)$ is fixed and positive, so $d$ is restricted to divisors. The sum $R+N^2t$ and product $Rt$ now determine $R,t$ in at most two ways. These exceptional cases cost $O_\delta(UN^\delta)$ in total per box. Since $U,H\ll\sqrt N$, absorbing the dyadic losses by reducing $\delta$ proves (3).

We will also need a square exclusion in (1). If $N$ is an odd square, (1) has no tuple with $(N,uv)=1$. Indeed $E\equiv3\bmod4$, $(E,uv)=1$, and $uv\equiv-u^2\bmod E$, so the Jacobi symbol $(uv/E)$ equals $-1$. Write $uv=2^\ell w$ with $w$ odd. Then $E\equiv-N\bmod w$ gives $(E/w)=(-1/w)$, so quadratic reciprocity gives $(w/E)=1$. If $\ell>0$ then $E\equiv7\bmod8$ gives $(2/E)=1$. This contradicts $(uv/E)=-1$.

## Restriction to one varying prime

Fix $q$. For any row with modulus $q^kM$, $(M,q)=1$, substitute

$$
 p\equiv1\bmod M,\qquad p\equiv x\bmod q^k.
 \tag{4}
$$

Rows with $k=0$ cannot hold. For I.4 and II.1 this would require $4ab-1\le e\le a+b$, impossible. I.2 similarly requires $4ac-1\le f\le a+c$. For I.1, $f\equiv-1\bmod4ad$ implies the complementary factor of $4a^2d+1$ is also $-1\bmod4ad$, whereas $(4ad-1)^2>4a^2d+1$. The same contradiction applies to I.3, II.2 and II.3, with $c$ replacing $a$ or $e$ replacing $f$ where appropriate.

Let $\mathcal R_k$ consist of the units $x\bmod q^k$ with $x\not\equiv1\bmod q$ for which at least one row with this exact exponent $k\ge1$ holds under (4). All positive parameters in a row may vary. We claim

$$
 |\mathcal R_k|\ll C(q^k)+\sum_{j=0}^{2k-1}B(q^j).
 \tag{5}
$$

The following four reductions account for every case.

**A. The first row.** Write $a=q^i A$, $d=q^{k-i}D$, with $q\nmid AD$. Under (4) both $f$ and its complementary factor are $-1\bmod 4AD$. Write them as $4ADu-1$ and $4ADv-1$. Their product equals $4q^{k+i}A^2D+1$, giving

$$
 q^{k+i}=4Duv-\frac{u+v}{A}.
$$

In particular the quotient is integral. Because $f\equiv-x\bmod q$ and $x\not\equiv1\bmod q$, neither $u$ nor $v$ is divisible by $q$. The square exclusion rules out $i=k$. Each tuple determines $x\equiv1-4ADu\bmod q^k$. This counts I.1.

**B. The two rows with $e\mid a+b$.** By symmetry write $a=q^i A$ and $b=q^j B_0$ with $i\ge j$, $i+j=k$ and $q\nmid AB_0$. Under (4), $e=4AB_0D-1$ for some $D$. Since $q\nmid e$, the integer $v=(q^{i-j}A+B_0)/e$ is positive. Rearrangement gives

$$
 q^{i-j}=4D B_0v-\frac{B_0+v}{A}.
$$

This is (1) with $u=B_0$, and $e$ is recovered from the tuple. The two possible residues are $-e$ and $-e^{-1}\bmod q^k$. This counts I.4 and II.1.

**C. The row with $4ad\mid f+1$.** For II.2 put $c=a$ and $h=(f+1)/(4ad)$, so $f=4cdh-1$. The congruence is equivalent to $hp\equiv-c\bmod f$, because $h$ is invertible modulo $f$. Write $f=q^k t$. Now $t\mid c+h$, so this is precisely (2) with $N=q^k$. Each tuple determines one residue $x\equiv-c/h\bmod q^k$.

**D. The squared congruence.** For I.3, if $q\mid 4cd$ then $q\nmid f$ and (4) forces $f\mid 4c^2d+1$, so reduction A applies with $a=c$. Otherwise $q\mid f$ and (4) gives $f\equiv-1\bmod 4cd$. This case is impossible. Indeed $f\equiv3\bmod4$ and $(d/f)=1$ in Jacobi notation. For the odd part $d_0$ of $d$, reciprocity gives $(d_0/f)=(-1/d_0)(f/d_0)=1$. If $d$ is even then $f\equiv7\bmod8$, so $(2/f)=1$ as well. Hence $(-4c^2d/f)=-1$, contradicting the squared congruence for a unit.

It remains to place I.2 and II.3. In I.2, if $q\mid4ac$ then $f\mid a+c$ and reduction B applies with $e=f,b=c$. If $q\mid f$, the first congruence gives $f=4acd-1$ and the second gives $t\mid a+c$ for $t=f/q^k$, so reduction C applies with $h=a$. In II.3, if $q\mid4ad$ then $e\mid4a^2d+1$ and reduction A applies. If $q\mid e$ then $4ad\mid e+1$ and reduction C applies with $f=e$. This proves (5).

## From counts to missed progressions

For $r\ne 0,1\bmod q$ let

$$
 W(r)=\sum_{k\ge1}
 \frac{\#\{x\in\mathcal R_k:x\equiv r\bmod q\}}{q^{k-1}}.
$$

By (3) and (5), for $0<\delta<1/10$,

$$
 \begin{aligned}
 \sum_{r\ne0,1} W(r)
 &\ll_\delta
 \sum_{k\ge1} q^{1-k}
 \big(q^{k(1/2+\delta)}+q^{(2k-1)(2/5+\delta)}\big)\\
 &\ll_\delta q^{1/2+\delta}+q^{2/5+\delta}.
 \end{aligned}
$$

The second series has ratio $q^{-1/5+2\delta}<1$. Set $S_q=\{1\}\cup\{r:W(r)\ge1\}$, with the second set taken over the indicated units. This has the claimed size, using $\delta<\min(\varepsilon,1/10)$.

For $r\notin S_q$, consider the finitely many rows associated to a given finite list. Let $K$ be the maximum of $1$ and all the exponents $k$ of $q$ in their moduli. Impose $p\equiv1$ modulo the least common multiple of $m$ and the prime-to-$q$ parts of those moduli. Among the $q^{K-1}$ lifts of $r$ modulo $q^K$, the proportion excluded by all rows together is at most $W(r)<1$ by the union bound. Choosing a remaining lift gives a primitive progression by the Chinese remainder theorem. Dirichlet's theorem supplies infinitely many primes there, and all sufficiently large ones are missed. This proves the theorem.

## Which restrictions suffice at higher powers?

There is an exact simplification if restrictions are tested across levels. For each $k\ge1$ keep just the following residues modulo $q^k$, discarding $x\equiv1\bmod q$.

* Take $x\equiv-c/h$ from (2) at $N=q^k$ with $q\nmid t$.
* Take $x\equiv1-4ADu$ from (1) at $N=q^{2k-1}$ with $q\nmid ADuv$.

Every retained class occurs in a row under (4). In the first case use II.2 with $a=c$ and $f=q^kt$. In the second use I.1 with $a=q^{k-1}A$, $d=qD$, $f=4ADu-1$. Indeed the complementary factor $4ADv-1$ gives the required product $4q^{2k-1}A^2D+1$.

Conversely, any class from any $\mathcal R_k$ reduces to a retained class at some level $k'\le k$. This is immediate in reduction C. In A, the exponent $j=k+i$ is odd by the square exclusion, and $k'=(j+1)/2$ works. In B, put $j_0=i-j$ in the notation of that reduction. If $j_0=0$ the equation would require $B(1)>0$, impossible since $N\ge2Duv$. Otherwise $u=B_0$ is prime to $q$, and so are $A,D,v$, by $e=4ADu-1$, $x\not\equiv1\bmod q$, and $ev=q^{j_0}A+u$. The square exclusion makes $j_0$ odd. At level $k'=(j_0+1)/2$ the two possibilities $-e$ and $-e^{-1}$ are covered by the two orders of $u,v$, since $(4ADu-1)(4ADv-1)\equiv1\bmod q^{j_0}$. These cases also account for the remaining rows by the reductions above.

## Constructing identities from the auxiliary representations

Two of the transfers work in both directions. They also give concrete sufficient conditions for individual primes $p$, or more generally integers $p\ge2$.

* Suppose $(u,v,A,D)$ satisfies (1) with $N>1$, and put $f=4ADu-1$. Then
  $$
  (4ADu-1)(4ADv-1)=4A^2DN+1.
  $$
  Thus $p\equiv-f\bmod 4ADN$ is an instance of I.1 with $a=A,d=DN$. In particular, if $(4ADv,N)=1$, the two conditions $p\equiv1\bmod4AD$ and $p\equiv-u/v\bmod N$ suffice, since $fv=AN+u$.
* Suppose $(c,h,d,t)$ satisfies (2) with $N>1$. Put $f=Nt=4cdh-1$. Then $p\equiv-c/h\bmod Nt$ is an instance of II.2. If $(t,N)=1$ this condition is equivalent to $p\equiv1\bmod t$ and $p\equiv-c/h\bmod N$, since $t\mid c+h$.

For clarity, I.1 gives explicit denominators as follows. Given $p\equiv-f\bmod4ad$, $f\mid4a^2d+1$, set $e=(4a^2d+1)/f$, $c=(p+f)/(4ad)$ and $b=ce-a$. Then $bf=ap+c>0$ and $4abd=pe+1$. The denominators $abdp, acd,bcd$ work since $a+b=ce$. In II.2, with $f=4cdh-1$ and $f\mid hp+c$, put $v=(hp+c)/f$, $E=4cdv-p$. One has $hE=c+v$, so $E>0$. The denominators $cdv,cdhp,vdhp$ work because $4cdv=p+(c+v)/h$.

For example, (2) at $N=11$ has $(c,h,d,t)=(9,4,1,13)$. It gives the class $p\equiv1\bmod13$, $p\equiv6\bmod11$, which corresponds to $p\equiv-9/4\bmod143$. The original equation still requires a proof of coverage beyond such conditional constructions.
