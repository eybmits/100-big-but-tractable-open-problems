# An exact search among differences and sums of products of binomials

[Technical notebook](../notes.md)

For $3\le r\le 10$, $1\le b\le 6$, $1\le s\le4$, $1\le g\le2$, impose $\gcd(b,s,g)=1$ and $rg$ even. Choose any sign word $\epsilon=(\epsilon_0,\ldots,\epsilon_{r-1})\in\{-1,1\}^r$. Let $\epsilon'$ be either the same word or the reversed word. Test both signs of
$$
 P(X)=\prod_{i=0}^{r-1}(1+\epsilon_i X^{b+si+g})
       \ \pm\ X^{rg/2}\prod_{i=0}^{r-1}(1+\epsilon'_i X^{b+si}).
$$
The two products have the same center after the monomial shift and the same reciprocity sign. The number of terms is allowed to grow exponentially with $r$. Requiring primitive triples removes common substitutions $X\mapsto X^q$ in the displayed parameter box. Counts are of parameter choices. They include coincidences between choices, for instance when the word is palindromic.

| $r$ | $M=1$ | $1<M<6/5$ | $M>6/5$ |
|---:|---:|---:|---:|
| 3 | 122 | 0 | 454 |
| 4 | 301 | 2 | 2,385 |
| 5 | 184 | 0 | 2,120 |
| 6 | 466 | 0 | 10,286 |
| 7 | 330 | 0 | 8,886 |
| 8 | 852 | 0 | 42,156 |
| 9 | 618 | 0 | 36,246 |
| 10 | 1,622 | 0 | 170,410 |
| **Total** | **4,495** | **2** | **272,943** |

The two survivors among 277,440 choices are both Lehmer's example up to reflection and cyclotomic factors. With $\Phi_j$ the $j$th cyclotomic polynomial, write
$$
\begin{aligned}
 L(X)&=X^{10}+X^9-X^7-X^6-X^5-X^4-X^3+X+1,\\
 C(X)&=(1-X^2)^2\Phi_3(X)\Phi_5(X)\Phi_{34}(X),\\
 A(X)&=(1-X^6)(1+X^8)(1-X^{10})(1+X^{12}),\\
 B(X)&=(1-X^5)(1+X^7)(1-X^9)(1+X^{11}).
\end{aligned}
$$
Direct multiplication verifies
$$
 A(X)-X^2 B(X)=C(X)L(-X),\qquad
 A(X)-X^2 B(-X)=C(-X)L(X).
$$
The second identity follows from the first by reflection. These give $1.1762<M(P)<1.1763$.

## Certification method

The program first divides out the common factor of the products, which is cyclotomic since each binomial is. It also removes a common substitution $X\mapsto X^q$ if present, preserving $M$. For the polynomial $F=F_0(X^2)+X F_1(X^2)$, the next root-squaring iterate is $F_0(X)^2-X F_1(X)^2$, whose measure is $M(F)^2$. Thus an iterate $H$ of order $j$ has measure $M(F)^m$, $m=2^j$. If its degree is $d$, use the exact bounds
$$
  \max_i\frac{|H_i|}{\binom di}\ \le\ M(F)^m
       \ \le\ \sum_i |H_i|,
$$
by elementary symmetric functions and Jensen's formula. Comparisons against $(6/5)^m$ are integer comparisons after clearing denominators. A faster rejection first uses the bit length of the largest coefficient and $\binom di\le 2^d$. If needed, factor $F$ over the integers and discard all cyclotomic factors, testing the rest by the same comparisons. The search reports an unresolved case if these bounds do not decide. No case in the table was unresolved.

## Reproduction

From this directory, using Python and python-flint 0.9, run the following. The two logs are [balanced-signs.txt](balanced-signs.txt) and [balanced-signs2.txt](balanced-signs2.txt). The final command verifies the two factorizations and bounds $M(L)$ by 19 root-squaring steps. The first two commands use [balanced_signs.py](balanced_signs.py) and import the routines in [balanced.py](balanced.py).

```sh
python3 balanced_signs.py
python3 balanced_signs.py --lengths 9 10
python3 balanced-check.py
```

These checks exclude a finite box. The two signs of the original products can cause substantial cancellations. No estimate here controls them for unbounded $r,b,s,g$.
