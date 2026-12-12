[Problem 001](../../problems/001.md) · [Proof overview](../../proofs/001.md) · [Five-term argument](five.md) · [Technical notebook](notes.md)

# What appears new about the five-term result?

**Literature review · 12 December 2026**

Follow-up to [session 001 at its original commit](https://github.com/eybmits/100-big-but-tractable-open-problems/tree/759c3208aae332aea928f67dcb6b97b785ce6f4a/research/001). This review is separate from the timed search.

**Assessment.** We found no earlier proof of the full statement below. The best-supported claim of novelty is that among integer polynomials with at most five nonzero terms, the only Mahler measure in $(1,1.19]$ is Lehmer’s number. Earlier work already established a positive gap, identified the examples attaining Lehmer’s number and settled the length-five Salem case. The proposed extension has had internal checks only. Priority and correctness remain open to outside review.

## The statement to compare

For $P\in\mathbb Z[X]\setminus\{0\}$, write $s(P)$ for the number of nonzero coefficients, $\ell(P)$ for the sum of their absolute values and $M(P)$ for the multiplicative Mahler measure. Write $\lambda=1.1762808182599\ldots$ for Lehmer’s number. The [project argument](five.md) gives

$$
\{M(P):s(P)\le5\}\cap(1,1.19]=\{\lambda\}.
$$

In fact it identifies the inputs in this interval. Define the two known polynomials

$$
S_{12}(X)=X^{12}-X^7-X^6-X^5+1,\qquad
S_{14}(X)=X^{14}-X^{11}-X^7-X^3+1.
$$

They are Lehmer’s polynomial $L$ times $\Phi_6$ and $\Phi_{10}$ respectively. The four surviving normalized tuples in [Section 4 of the argument](five.md) give precisely $S_{12}(\pm X)$ and $S_{14}(\pm X)$. Undoing the normalization gives

$$
P(X)=\pm X^r S_j(\epsilon X^k),
\qquad r\ge0,\quad k\ge1,\quad \epsilon\in\{-1,1\},\quad j\in\{12,14\}.
$$

Here $r,k$ are integers. The surviving inputs have a central term, so their unshifted degree is even and the normalization only divides out a common power. Conversely these transformations preserve the measure. The issue is exhaustiveness of this list with no restriction on the size of the coefficients or on how many roots are outside the unit circle.

## Closest results

| Source | What it establishes | What the comparison leaves to prove |
| --- | --- | --- |
| [Mossinghoff (1998), Section 3.3, pp. 1702–1703](https://doi.org/10.1090/S0025-5718-98-01006-0) | A search over reciprocal and antireciprocal polynomials with nonzero coefficients equal to $1$ or $-1$. The degree cap was 181 for five, six and seven terms. | The height-one part of our finite five-term check lies inside that historical degree range. The analytic exclusion of higher degrees and the other coefficient choices need arguments. |
| [Dobrowolski (2006), Theorem 1 and Proposition 2](https://doi.org/10.4064/aa123-3-1) | An explicit gap depending on term count, improving earlier work with Lawton and Schinzel. The paper also gives the stronger plastic-number lower bound for monic noncyclotomic quadrinomials with nonzero constant coefficient. | This settles the needed four-term lower bound. The general estimate at five terms falls far short of $\lambda$. |
| [Dobrowolski and Smyth, Theorem 2](https://arxiv.org/pdf/1606.04376#page=2) | With a bounded number of monomials, the set of logarithmic measures is closed and zero is isolated, even in several variables. | Existence of a gap does not identify its endpoint. |
| [El-Serafy and McKee (2025), Theorem 2.2, Section 3 and Table 1](https://doi.org/10.4153/S0008439524000900) | They give the four primitive monic reciprocal length-five examples at $\lambda$, counting sign changes. They report the complete list in $(1,1.25]$ for shortness five with house at least $1.01$. | The house is the largest root modulus. A polynomial can have small house and many exterior roots. Also $s(P)=5$ permits $\ell(P)>5$. |
| [McKee and Smyth (18 May 2026), Theorem 1 and Table 1](https://arxiv.org/pdf/2605.19013#page=2) | Their preprint classifies all 17 length-five Salem polynomials, giving 13 Salem numbers. The list starts at $\lambda$, followed by $1.200026524\ldots$. There is no house cutoff here. | A Salem polynomial in their sense is a Salem minimal polynomial times a cyclotomic product. It has exactly one exterior root. The result already implies our interval claim on this subclass. |
| [Tyler B. Hughes, *Lehmer Mahler Measure and Salem Polynomials*](https://mathdiscoveries.org/results/lehmer-mahler-measure) | This unrefereed project also gives four examples at $\lambda$ and reports searches for primitive height-one reciprocal pentanomials through degree 80 and Newman pentanomials through degree 45. | The reported searches have degree and coefficient restrictions. |

## Which step adds the extra scope?

For a putative input with $1<M\le1.19$, the reciprocal reduction pairs the exponents around a center. With five terms the normalized polynomial has the form

$$
X^{2m}+A(X^{m+a}+X^{m-a})+BX^m+1,\qquad 0<a<m,\quad \gcd(m,a)=1.
$$

[Akhtari and Vaaler, Theorem 1.1](https://arxiv.org/pdf/1810.12413#page=2) gives $1\le\lvert A\rvert\le4$ and $1\le\lvert B\rvert\le7$. The main technical step is to bound the exponents **without a lower bound on the house**.

- When $\lvert A\rvert\ge2$, a grid average and [Dobrowolski’s sublevel estimate, Theorem 1.1](https://doi.org/10.4153/CMB-2016-066-x) give $\log M>0.18$ for $m\ge150$.
- When $\lvert A\rvert=1$, the case $\lvert B\rvert\ge4$ is elementary. For $1\le\lvert B\rvert\le3$, conditioning on the sum of two angles and bounding the resulting oscillatory integrals gives $\log M>0.2$ for $m+a\ge64$. Thus the remaining height-one inputs have degree at most $124$.

Both bounds exceed $\log(1.19)$. The proof uses established methods. For comparison, [Brunault, Guilloux, Mehrabdollahei and Pengo, Theorem 4.1](https://doi.org/10.5802/aif.3611) give a general quantitative estimate for convergence under monomial substitutions. The contribution under assessment is the explicit reduction and resulting classification.

### What the 661,788 finite cases count

These are parameter tuples, including both signs before symmetry reduction. Many have the same measure. Their number is a check on the proof, and says little by itself about novelty.

| Cases in the [integer certificate](five.py) | Tuples | Comparison |
| --- | ---: | --- |
| Four terms, $B=0$ | 81,804 | Already covered by Dobrowolski’s quadrinomial result. |
| Five terms with every coefficient of magnitude one | 2,452 | All lie within Mossinghoff’s search range. |
| Five terms with a larger coefficient | 577,532 | Length exceeds five. This part is outside the two shortness-five results on the input polynomials. |
| **Total** | **661,788** | **344,544 sign orbits** |

To reproduce the partition, there are 6,817 coprime pairs $0<a<m<150$. Each gives 12 four-term tuples and 84 five-term tuples for the six signed values of $A$ of magnitude at least two. There are also 613 coprime pairs $0<a<m$ with $m+a<64$. With $A=\pm1$, each gives four height-one tuples and eight with $B=\pm2,\pm3$. This partitions the finite check without asserting that any particular individual case was previously unknown.

## Why the differences in hypotheses matter

Consider the following primitive family for even $m\ge142$.

$$
P_m(X)=X^{2m}+X^{m+1}+X^m+X^{m-1}+1.
$$

It has length five, and the consecutive exponents rule out any common power substitution. For any exterior root of modulus $r$, the triangle inequality gives $r^{2m}\le4r^{m+1}$. Thus $r\le4^{1/(m-1)}<1.01$, since $101^{141}>4\cdot100^{141}$. The degree exceeds 181.

There are no positive real zeros. For $x>0$ the expression $P_m(-x)/x^m=x^m+x^{-m}-(x+x^{-1})+1$ is at least one, so there are no negative real zeros either. This rules out a Salem polynomial even after changing the sign of the variable.

To see directly that some roots lie outside the unit circle, suppose all lie on it. Write each root as $e^{i\theta}$ and put $u=\cos\theta$. Dividing by $e^{im\theta}$ gives $2\cos(m\theta)+2u+1=0$, so $-1\le u\le1/2$. The first two coefficients after the leading one vanish. Newton’s identities imply that the means of $u$ and $u^2$ over the roots are $0$ and $1/2$ respectively. Thus the nonnegative expression $(u+1)(1/2-u)$ has mean zero. Every $u$ would equal $-1$ or $1/2$, and the zero mean would require $-1$ to occur. But $P_m(-1)=1$. This contradiction and the unit constant term give an exterior root, hence a nonreal conjugate pair outside.

The estimate in [the five-term argument](five.md) applies with $a=A=B=1$ and gives $\log M(P_m)>0.2$ for the entire family. This family illustrates the extra scope of the statement. It does not by itself establish priority.

## A consequence for sparse multiples

[Dobrowolski (2006), Question 2](https://www.impan.pl/shop/publication/transaction/download/product/83526) asks how few nonzero terms a polynomial vanishing at a given algebraic integer can have while preserving its Mahler measure. For an algebraic integer $\alpha$, let $M(\alpha)$ be the measure of its minimal polynomial. In the range $1<M(\alpha)\le1.19$, the proposed classification yields the following test.

- The minimum is **five** precisely when $M(\alpha)=\lambda$ and $L(\epsilon\alpha^k)=0$ for some sign $\epsilon$ and integer $k\ge1$.
- Otherwise the minimum is **at least six**.

Indeed, the only possible five-term inputs in the interval are the examples above and their transformations. A root with positive logarithmic measure cannot come from the monomial or the cyclotomic factor. Conversely, if $L(\epsilon\alpha^k)=0$ and $M(\alpha)=\lambda$, then $S_{12}(\epsilon X^k)$ supplies a five-term witness. The four-term exclusion prevents a shorter one. The test only distinguishes the threshold at five. We have not determined the exact minimum in the second case.

## Search record and limitations

We searched on **12 December 2026** using zbMATH Open, OpenAlex, Semantic Scholar, arXiv, alphaXiv, web and GitHub searches. Search terms included *Mahler measure*, *Lehmer element*, *shortness five*, *length-5*, *pentanomials*, *five nonzero coefficients*, *sparse* and *lacunary polynomials*, *cyclotomic multiples*, *Salem polynomials* and *Boyd–Lawton*. We compared theorem statements, hypotheses and tables in the closest sources. Some search hits were screened only by title or abstract.

The [OpenAlex record list](literature-index.tsv) stores the identifiers and search groups. The eight citation queries returned 75 distinct work IDs in total. The recent-title query returned 86, of which eight were also in the citation results. The combined set has **153 distinct OpenAlex IDs**. Several records concern other definitions of measure or unrelated questions. An ID is a bibliographic record, and separate versions of a paper can have different IDs.

| Search group | OpenAlex filter or work cited | Records returned |
| --- | --- | ---: |
| M98 | Mossinghoff, `W2083687258` | 59 |
| D06 | Dobrowolski, `W2032591612` | 11 |
| DS17 | Dobrowolski and Smyth, `W2425961652` | 5 |
| AV19 | Akhtari and Vaaler, `W2899062435` | 2 |
| BGMP | Brunault, Guilloux, Mehrabdollahei and Pengo, `W4226140317` | 6 |
| EM25 | El-Serafy and McKee, `W4406624659` | 2 |
| MSmulti | [McKee and Smyth on multivariable multiples](https://doi.org/10.1090/mcom/4161), `W4417201992` | 0 |
| MS26 | McKee and Smyth on Salem polynomials, `W7161842567` | 0 |
| recent | Titles containing “Mahler measure”, “Lehmer’s problem”, “Salem numbers” or “Salem polynomials” from 1 January 2025 onward | 86 |

Use `filter=cites:WORK_ID` on the OpenAlex works endpoint to revisit a citation query. The two indexed papers citing El-Serafy and McKee were [*Short Salem polynomials*](https://arxiv.org/abs/2605.19013) and [a study of Borwein multiples with repeated roots](https://arxiv.org/abs/2611.18323). Semantic Scholar returned the same pair. A further [2026 preprint on Lehmer’s problem](https://arxiv.org/pdf/2610.33631) imposes congruence conditions on coefficients. These conditions do not cover the full five-term class.

Indexing lags, differently phrased theorems, inaccessible sources and unpublished work can conceal precedents. We did not search MathSciNet directly or cover all dissertations. A claim of sole or first discovery would go beyond the evidence. The [original Git commit](https://github.com/eybmits/100-big-but-tractable-open-problems/commit/759c3208aae332aea928f67dcb6b97b785ce6f4a) records what this project published. It does not rule out earlier work elsewhere.
