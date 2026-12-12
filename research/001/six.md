# Six terms, isolated frequencies and exact searches

[Technical notebook](notes.md)

Consider the height-one symmetric or antisymmetric six-term case after centering as in [the five-term argument](five.md). We study
$$
p(\theta)=2f(m\theta)+2A f(b\theta)+2B f(a\theta)
$$
where $m>b>a\ge1$, $\gcd(a,b,m)=1$, $A,B\in\{-1,1\}$, and $f$ is either cosine throughout or sine throughout. Multiplication by a monomial and a scalar of modulus one converts this into an integer polynomial of degree $2m$ without changing the boundary modulus. Write $h$ for its logarithmic Mahler measure. These hypotheses allow $m,b,a$ all odd, as happens after doubling the exponents of an odd-degree reciprocal polynomial.

**Claim.** We have $M>119/100$ in either of the following situations.

* $m\ge 10000 b$.
* Any pair among $a,b,m$ has gcd at least $10000$.

This estimate does not cover all triples. We supply [a finite scan](six.py) separately.

## 1. The independent-angle average

For any two distinct positive integers $u,v$ and either sign $\epsilon$, put $X(\theta)=f(u\theta)+\epsilon f(v\theta)$. For independent uniform angles $x,\theta$, Jensen's formula for the quadratic in $e^{ix}$ gives
$$
\int\log|2f(x)+2X(\theta)|\,dx
=\operatorname{arcosh}(\max(1,|X(\theta)|)).
$$
All circle integrals use probability measure. The formula for sine follows by translation in $x$. We claim that averaging also in $\theta$ gives a value at least $19/100$. Global signs can be absorbed into the first variable.

Here is an exact auxiliary polynomial for this estimate. It was found by a numerical linear program, then verified with rational arithmetic. Put
$$
p_0(z)=\frac{-6200+99835z-681795z^2+839352z^3-283231z^4+29901z^5}{10^6}.
$$
[The certificate](moment_check.py) checks that $p_0(z)\le\operatorname{arcosh}(\max(1,\sqrt z))$ for $0\le z\le4$. On $[0,1]$ it proves $-p_0\ge0$. For $1\le z\le4$, use $w=\sqrt{1-1/z}\le\sqrt3/2<0.866026$. Then $\operatorname{arcosh}(\sqrt z)=\operatorname{arctanh}(w)$. The certificate proves the nonnegativity on $[0,0.866026]$ of
$$
10^6(1-w^2)^5\left(\sum_{j=0}^{24}\frac{w^{2j+1}}{2j+1}-p_0(1/(1-w^2))\right).
$$
All omitted series terms are nonnegative. It uses Bernstein coefficients on the two intervals and their repeated bisections. A nonnegative coefficient vector certifies the sign since the basis functions are nonnegative. For a degree-$d$ polynomial $\sum_i c_i x^i$ on $[0,R]$ the coefficient at index $j$ is $\sum_{i\le j} c_i R^i\binom ji/\binom di$. Taking successive averages of adjacent coefficients gives the two half-interval vectors by the binomial theorem.

Finally reduce $u<v$ by their gcd and let $\delta=1$ for cosine or $-1$ for sine. Using the cosine sum formula after incorporating phase shifts for the sign and sine, the constant term gives
$$
\int X^{2j}=4^{-j}\!\!\sum_{\substack{-j\le r,s\le j\\r(u+v)+s(u-v)=0}}
\binom{2j}{j+r}\binom{2j}{j+s}\epsilon^{r-s}\delta^r.
$$
For $j\le5$, a nonzero pair in this sum forces $v\mid r+s$, so $v\le10$ since $r+s=0$ would force $r=s=0$. Thus $v=11$ already represents every larger coprime case. The script enumerates $1\le u<v\le11$ and all signs and finds
$$
\int p_0(X^2)\ge9865141/51200000>19/100.
$$

## 2. Transfer to the one-variable polynomial

As in [the five-term argument](five.md), clip each logarithm below at $-60$. The actual six-term polynomial has height one, so [Dobrowolski's sublevel estimate](https://doi.org/10.4153/CMB-2016-066-x) bounds the loss of removing this clipping by $150e^{-12}<0.001$. The clipped logarithm takes values in $[-60,\log 6]$ of width less than 62.

If $m\ge10000b$, condition on $m\theta$. The other two terms then run on an $m$-point grid in $\theta$. The derivative of the real two-frequency sum has at most $2b$ zeros, and the sum after adding the fixed term has at most $2b$ zeros. Each is a nonconstant trigonometric polynomial of order at most $b$. There are at most $4b$ monotone pieces of the clipped logarithm, so the centered-arc quadrature error from [Section 2](five.md) is at most $124b/m$.

For a pair of frequencies with gcd $g\ge10000$, condition instead on $g\theta$. The remaining frequency is coprime to $g$, hence samples a $g$-point grid. There are at most four monotone pieces in that variable. The error is at most $124/g$. The conditioned pair has distinct reduced frequencies, as required in Section 1.

In both cases the independent mean of the clipped logarithm is at least the unclipped one, so
$$
h\ge 0.19-0.0124-0.001>0.175>\log(119/100).
$$
The certificate command is `python3 moment_check.py`. It uses only Python's standard library.

## 3. Exact enumeration through outer frequency 200

Use the polynomial
$$
X^{2m}+\sigma+A(X^{m+b}+\sigma X^{m-b})+
 B(X^{m+a}+\sigma X^{m-a}),\qquad \sigma,A,B\in\{-1,1\}.
$$
[The scan](six.py) covers all $1\le a<b<m\le200$ with $\gcd(a,b,m)=1$. This covers the normalized signed cases of even degree through 400 and odd degree through 200, as well as their power substitutions. It identifies $(A,B)$ with $((-1)^{m+b}A,(-1)^{m+a}B)$ by $X\mapsto-X$ and restores the multiplicity in the counts.

| Classification | Signed tuples |
| --- | ---: |
| Measure one | 73,382 |
| Measure of $L$ | 30 |
| Measure of $H$ | 8 |
| Strictly above 1.19 | 8,715,388 |
| **Total** | **8,788,808** |

The 5,012,848 sign orbits were tested using the [integer bound from the five-term proof](five.md). For an inconclusive case factor over the integers, remove cyclotomic factors and deflate a common power in the remaining exponents. These operations preserve the measure. Check for the constant one or the two [named polynomials](boyd.md) at either sign. Otherwise test the remaining polynomial again, with up to 15 squarings. Failure to classify raises an error. For $161\le m\le200$ all 4,303,944 tuples in 2,456,608 orbits give either measure one (26,556) or a measure above 1.19 (4,277,388).

The first pass with a 12-step cutoff left [329 orbits](deep.tsv) undecided, all with $m\ge166$. Besides repeating the range above 160 with the deeper test, we checked those cases on the original polynomials by [cubing all roots](deep.py). For $P(X)=U(X^3)+XV(X^3)+X^2W(X^3)$ the cubic transform is
$$
U^3+X(V^3-3UVW)+X^2W^3
$$
by multiplication over the three cube roots of unity. This transform cubes the measure. At power $n=3^8=6561$, each transformed polynomial has a coefficient whose modulus exceeds $2^{2m}(119/100)^n$ by integer comparison. Thus all 658 represented tuples are in the last class.

Run `python3 six.py` and `python3 deep.py` in this directory with `python-flint==0.9.0`. The first command is the long computation. It may be divided into disjoint inclusive ranges using `--lo` and `--hi`. The [accumulation-point argument](limits.md) leaves a much larger finite range than the computation here and also admits coefficients outside this signed family. This table establishes neither an all-degree minimum for six terms nor the general Lehmer gap.

## 4. A separate check by pairing remainders

Run `python3 meet.py`. [This check](meet.py) uses standard-library integer arithmetic. For $f=L,H$ it looks for divisibility by $f(\pm X^k)$, $k=1,2$. It computes each power of $X$ modulo that monic polynomial by shifting the coefficient vector and eliminating the top term. At fixed $m,\sigma$, store the possible inner signed pair remainders in a dictionary. For each new pair at $b$, look up the remainder that cancels both that pair and the outer pair. This independently finds **41** signed inputs divisible by one of the tested versions of $L$, and **eight** for $H$.

Each division is checked directly. To test its monic cofactor, the program squares all roots repeatedly. Repetition of the coefficient vector implies that every nonzero root is a root of unity, since its iterated squares then lie in a finite set. A coefficient larger than $2^{\deg Q}$ in a squared cofactor certifies measure above one. The script halts with an error on an undecided test. It finds **30** and **eight** inputs respectively with cofactor of measure one, with largest $m$ equal to 35 and 33. The eleven other divisibilities for $L$ illustrate why finding a small factor alone is insufficient.

For completeness, a divisor $f(\pm X^k)$ with $k>2$ cannot occur in this primitive signed family. Group exponents by residue modulo $k$. Each nonempty group, after removing its common monomial and dividing the exponent differences by $k$, must be divisible by $f(\pm X)$. A group with at most three terms is impossible. A signed monomial or binomial cannot have a nonzero root off the unit circle. For a signed trinomial $X^d+aX^u+b$ with $0<u<d$ and $a,b=\pm1$, a common root with its reversal satisfies $X^u=bX^{d-u}$ by subtraction after normalizing the leading terms. This gives a root of unity unless $2u=d,b=1$, in which case $Y^2+aY+1$ at $Y=X^u$ is cyclotomic. Both target divisors are reciprocal with a root off the circle. Hence there is only one nonempty group, which must be the zero residue. The common divisor of the six exponents divides $2\gcd(m,b,a)=2$, proving the restriction on $k$.

## 5. All remaining coefficient choices through outer frequency 92

Suppose a six-term integer polynomial satisfies $1<M\le1.19$. The [symmetry argument](five.md) gives the form in Section 3, now with arbitrary nonzero integer $A,B$. The outer coefficients still have modulus one. In increasing order of exponents the coefficients of $X^{m-b}$ and $X^{m-a}$ have indices 1 and 2, counting from zero. By [Akhtari and Vaaler, Theorem 1.1](https://arxiv.org/pdf/1810.12413),
$$
|A|\le\lfloor5\cdot1.19\rfloor=5,\qquad
|B|\le\lfloor10\cdot1.19\rfloor=11.
$$
This leaves 54 magnitude pairs after excluding $(1,1)$, which Section 3 covers. [The second scan](mixed.py) uses the same sign symmetry, integer coefficient test and factor checks.

| Inclusive range of $m$ | Tuples | Sign orbits | Measure one | Above 1.19 |
| --- | ---: | ---: | ---: | ---: |
| 3–64 | 15,207,696 | 8,632,872 | 5,058 | 15,202,638 |
| 65–92 | 30,461,184 | 17,354,736 | 5,344 | 30,455,840 |
| **Total** | **45,668,880** | **25,987,608** | **10,402** | **45,658,478** |

No tuple in this second scan has measure in $(1,1.19]$. Together the scans classify **54,457,688** six-term tuples, with different upper limits on $m$. The three-hour deadline fell during the next block of the second scan. We count only the completed blocks through 92. To reproduce these totals, use `python-flint==0.9.0` and run the following in this directory.

```sh
python3 mixed.py --lo 3 --hi 64
python3 mixed.py --lo 65 --hi 92
```

The [upper bound on frequency](limits.md) leaves many triples untested. The search therefore cannot exclude a smaller isolated value in the full six-term class.
