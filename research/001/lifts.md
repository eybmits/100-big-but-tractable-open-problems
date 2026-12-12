# Cyclotomic multipliers for two lists of small measures

[Technical notebook](notes.md) · [Five terms](five.md) · [Signed Boyd family](boyd.md)

A polynomial with hundreds of nonzero terms can sometimes be treated by the five- or seven-term results. The [witness table](multipliers.tsv) and [verifier](sparse.py) give explicit identities for 11,232 input rows. The lists overlap and are finite. The checks use each polynomial's integer coefficients, with no reliance on a published numerical value of its Mahler measure.

## Findings

For each input $P$, the table supplies a finite list of orders $S$, possibly empty, such that
$$
V=P\prod_{q\in S}\Phi_q
$$
has every coefficient in $\{-1,0,1\}$. Here $\Phi_q$ denotes the $q$th cyclotomic polynomial. The measure is unchanged. For example, the degree-1,846 entry in the second list gives
$$
P\Phi_{30}=1+X^{31}-X^{896}-X^{927}-X^{958}+X^{1823}+X^{1854}.
$$

| Terms of $V$ | Mossinghoff, degrees through 200 | Chervonyi, Gukov and Luong, degrees 10 through 2,000 |
| ---: | ---: | ---: |
| 5 | 6,110 | 4 |
| 6 | 1,854 | 251 |
| 7 | 2,035 | 741 |
| 8 | 77 | 0 |
| 9 | 35 | 0 |
| 10 | 95 | 0 |
| 11 | 6 | 0 |
| 12 | 19 | 0 |
| 13 | 1 | 0 |
| 14 | 1 | 0 |
| 16 | 2 | 0 |
| 17 | 1 | 0 |
| **Total** | **10,236** | **996** |

These are sizes achieved, with no minimality assertion. A row can have multiple useful representations. The second sample comes from [Chervonyi, Gukov and Luong](https://arxiv.org/pdf/2610.30277), who already use cyclotomic simplification and signed specializations of Boyd's polynomial in Section 4. We checked their final polynomial column independently, and used their observation about the possible cyclotomic orders to search for seven-term representations.

The [second verifier](atlas.py) tries squarefree products of factors from $\{\Phi_7,\Phi_{12},\Phi_{14},\Phi_{15},\Phi_{30}\}$ of total degree at most 14. For each match it reconstructs the coprime exponents and signs and checks equality coefficient by coefficient against the [signed Boyd family](boyd.md). Since these are explicit identities we do not need an assumption that this list of divisors is exhaustive.

* In the first list, 3,095 rows match, six of which already have five-term lifts. Thus the two infinite-family arguments together apply to at least 9,199 rows. An additional direct integer test on all 10,236 polynomials proves $M>119/100$ for 10,234 of them. The other two give $M(L)$ and $M(H)$ on lines 154 and 195.
* In the second list, 993 rows match. Of these, 940 have normalized $a+b\ge64$ and are covered directly by the analytic estimate. Of the 53 smaller cases, 51 exceed $119/100$ and the other two are $L,H$. For the three unmatched degrees 12, 16 and 32 the integer test gives $M>119/100$.

The six-term lifts in the second list illustrate why using two searches helps. For example, the elementary factorizations of $\cos(3u)$ by $\cos u$ and of $\sin(3u)$ by $\sin u$ turn expressions such as
$$
\cos((n+2k)t)-\cos((n-2k)t)+\cos(3kt)
$$
into $\cos(kt)$ times
$$
-1+2\cos(2kt)-2\cos((n-k)t)+2\cos((n+k)t).
$$
The second factor, after a global sign, has the three signed pairs of an additive triple. On normalizing the original expression with a factor of two, the discarded factor $2\cos(kt)$ is a cyclotomic product up to a monomial for positive integer $k$.

## How the witnesses were found

The search used a mix of direct multiplication, short vectors for the integer lattice of coefficient pairs $(U,PU)$ and refinement of the best few candidates. The squared length in that lattice is $\|U\|_2^2+\|PU\|_2^2$. We tried lattice reduction on windows of 32 and 64 coefficients, kept cyclotomic factors of short candidates and tested the resulting products. We also tried pairs and triples of small orders, then single-factor additions and removals. For difficult rows we kept up to 72 candidates per round for ten rounds with orders up to 100 and multiplier degree up to 200. This search is heuristic. The explicit witness table replaces the need to repeat it to verify the result.

The first column of the table lists the orders. The next two columns contain one-based original file line numbers or inclusive ranges for the corresponding lists. A dash in the first column means the empty product, and a dash in either other column means no rows. The verifier constructs $\Phi_q$ from $X^q-1$ by exact division by all $\Phi_e$ for proper divisors $e$ of $q$. It checks the input hashes, coverage and absence of duplicate rows, then each product and the coefficient bound. For height one the squared coefficient norm counts the terms exactly.

## Reproduction

Use the two [pinned downloads](notes.md#reproducing-the-scans). Run from this directory. The first two commands use the Python standard library. The last also rechecks the first list using `python-flint==0.9.0`.

```sh
python3 sparse.py /tmp/measures-200.txt /tmp/measures-2000.csv
python3 atlas.py /tmp/measures-2000.csv
python3 atlas.py /tmp/measures-2000.csv /tmp/measures-200.txt
```

An unrestricted proof would require a structural argument for every prospective counterexample. None of these searches shows that such a polynomial has a sparse representative.
