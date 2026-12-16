[Problem 005](../../problems/005.md) · [Proof](proof.md) · [Session](README.md) · [PDF](report.pdf)

# Why the number-field result settles the integer question

**16 December 2026 · Literature resolution.** Levent Alpöge and an anonymous collaborator, working with Claude, obtained the stronger theorem. Andrew Sutherland at MIT reports independent verification of the formal proof. We checked the match to the question on the list and the elementary deduction. This record makes no claim of journal acceptance, local proof replay or a new discovery.

## What the question asks

Write $M(A)=\max\{|A+A|,|A\cdot A|\}$ and $N=|A|$. The [project statement](../../problems/005.md) specifies that for each fixed $\varepsilon>0$ the lower bound $M(A)\ge N^{2-\varepsilon}$ must hold for **all sufficiently large** $N$, uniformly over the elements of $A$. The order of these quantifiers matters. For example $A=\{1,2\}$ gives $M=3<2^{7/4}$, so imposing the same constant one at every size would change the answer.

[Erdős and Szemerédi, p. 213](https://users.renyi.hu/~p_erdos/1983-18.pdf) count the union of sums and products for positive integers, allowing equal indices. Its size lies between $M$ and $2M$. For $N>1$, using our bound with loss $\varepsilon/2$ gives their strict inequality for the union. Our proof handles signed integers directly.

## Verifying the cited input

The [7 December statement archive](https://alpo.ge/statements_only.tar.gz) contains the specification. The [12 December source archives](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) contain the separate solutions. We compared the former's `ErdosSzemeredi.lean` with [the statement used for verification](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/ErdosSzemeredi.lean). They were identical. The file ends with a placeholder at line 63. It establishes the target only.

| Evidence | What it shows |
| --- | --- |
| [Project 03, Erdős–Szemerédi](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#ErdosSzemerediProved) | Sutherland identifies the solution module `Statements.ErdosSzemerediProved` and declaration `w574923.w765667` proving both clauses of `ErdosSzemeredi.Statement`. |
| [Statement comparison](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/ErdosSzemerediProved.con-ron-compare.log) | The comparison explicitly names the declaration justified by the solution. |
| [Axiom record](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/axioms.log) | The declaration depends on `propext`, `Classical.choice` and `Quot.sound`. |
| [Reduced comparator](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/ErdosSzemerediProved.judge2.log) | Lean's paranoid kernel, nanoda and the default kernel accepted the solution. |
| Newer [con-leche](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/ErdosSzemerediProved.con-leche-newer.log) and [con-ron](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/ErdosSzemerediProved.con-ron-master.log) | Both passed. The bundled versions had exhausted their step budgets, which also stopped the original comparator run. |

To reproduce the statement comparison in an empty working directory, use the commands below. These compare published files only. The repository's Lean column is reserved for proofs replayed as part of this project.

```sh
curl -fsSL https://alpo.ge/statements_only.tar.gz -o statements.tar.gz
curl -fsSL https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/ErdosSzemeredi.lean -o statement.txt
tar -xOzf statements.tar.gz statements_only/ErdosSzemeredi.lean | cmp - statement.txt
shasum -a 256 statements.tar.gz statement.txt
```

| File | SHA-256 on 16 December |
| --- | --- |
| Archive | `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796` |
| Statement | `2d5088decf56c641885be63a178bd882cf7690d654696a39921437ce50d12384` |

## Two ways to read the result

The [main argument](proof.md) uses `ManyTerms`. The finite sets in lines 17–21 are images of all functions from an $h$-element index set into the input. The [membership rule for the finite product](https://github.com/leanprover-community/mathlib4/blob/d13f23b7/Mathlib/Data/Fintype/Pi.lean#L28-L43) allows equal entries. The image counts distinct outputs once. The exponent in line 50 is a real number. The parameter called $n$ there is the freely chosen precision parameter $k$ in our proof, independent of the set size $N$. The constant in line 54 is independent of every element of the set.

The other clause, `ThreeSets` in lines 43–46 and 52, gives a cross-check. Pick $\delta=1/(k+1)<\varepsilon$, let $N\ge 2$ and use the same set $X=A\setminus\{0\}$ embedded in $\mathbb Q$ for all three inputs. They are nonempty, avoid zero, have sizes at most $N$ and satisfy $|X|\ge N/2$. For $N\ge T_9(10^9(k+1)^2+1)$ the conclusion in either branch implies

$$
M(A)\ge M(X)>|X|^2N^{-\delta}\ge N^{2-\delta}/4.
$$

Taking also $N\ge 4^{1/(\varepsilon-\delta)}$ gives the desired bound. This uses a second clause of the same external theorem.

## Other possible routes checked

- The squarefree construction on pp. 215–216 of the [1983 paper](https://users.renyi.hu/~p_erdos/1983-18.pdf) uses products of $r=O(\log N/\log\log N)$ distinct primes. For a fixed output with $\ell$ repeated prime factors, those factors must occur in both inputs. Splitting the remaining primes gives at most $\binom{2(r-\ell)}{r-\ell}\le 4^r$ ordered representations. Thus $|A\cdot A|\ge N^2/4^r=N^{2-o(1)}$. This family cannot yield a fixed exponent saving.
- [Bloom, Sawin, Schildkraut and Zhelezov](https://arxiv.org/abs/2605.28781) disprove the real analogue using algebraic integers in fields of growing degree. The rational embedding in the proof keeps the degree fixed at one.
- [Zhang, Zeng and Wang](https://arxiv.org/abs/2610.36930) withdrew their October manuscript. We did not use it.
- [Qiu’s conditional route](https://aixiv.online/abs/2612.04827) assumes truncated Vojta. The full text was inaccessible during this check. The argument here uses the unconditional sum–product theorem directly.

## Later formalization

Connect the two-entry tuple images over the rationals to the pointwise images of finite integer sets. Prove the cardinality identities and the real-power threshold inequality, then replay the external dependency before recording local Lean coverage.
