[Problem 005](../../problems/005.md) · [All sessions](../README.md) · [Summary PDF](report.pdf) · [Detailed notes](notes.md) · [Full argument](proof.md)

# 005 · Erdős–Szemerédi sum–product conjecture

**Proved** · 2026-12-16 · GPT-6.3 Astra · 0:04:46 elapsed · Literature

This is a research assessment. See the review and attribution below for its scope.

## The question

For each ε > 0, must every sufficiently large set A of N integers produce at least N^(2 − ε) distinct sums or at least that many distinct products of two elements, allowing repeats?

## Resolution

Yes, for all sufficiently large N. Levent Alpöge and an anonymous collaborator, working with Claude, proved a stronger theorem over number fields. It allows zero, negative integers and arbitrarily large entries.

## Proof outline

Choose k with δ = 1/(k + 1) below ε. Embedding the integers in the rationals preserves all distinct sums and products. For two terms and field degree one, the theorem gives at least N^(2−δ)/C outputs of one kind. The constant C depends only on k. Once N^(ε−δ) reaches C, we get the required bound.

## Independent checks

Andrew Sutherland reports independent verification of the external proof. We matched the original statement to the checked copy byte for byte. A fresh reviewer checked the hypotheses, tuple definitions, constants and threshold. A second derivation removes zero and uses the three-set bound.

## Lean handoff

In the later Lean pass, connect the integer pair sets to the rational tuple images and verify the threshold argument. The external proof has not been replayed in this repository.

## Review record

Passed for the full asymptotic question. A separate GPT-6.3 Astra reviewer retrieved the original statement and verification records independently and checked the deduction line by line. The proof declaration matches the target and uses only the three standard axioms listed in the notes. Two older checkers reached step limits. Newer builds and the reduced comparator passed. This is a literature resolution with a project review of the specialization. We make no claim of peer review or priority.

## Research log

### 01 · 10:58:52 CET

Checked the integer quantifiers against Erdős and Szemerédi and screened apparent solutions.

The real counterexamples use growing number fields. The October fixed-field manuscript was withdrawn. A stronger, separate number-field theorem is listed in Andrew Sutherland’s December verification report and covers degree one.

### 02 · 10:59:29 CET

Specialized the ManyTerms inequality to two terms in the rational field of degree one.

The integer embedding preserves both pair images. Choose a reciprocal loss δ smaller than ε and absorb the fixed factor C once the cardinality raised to ε − δ reaches C. No height or sign hypothesis remains.

### 03 · 11:00:46 CET

Checked the independent verification against the original statement archive and tested the other theorem clause.

The two copies of the statement match byte for byte. The comparison log identifies the proved declaration, and the axiom and kernel reports pass. ThreeSets gives a second derivation after removing zero and absorbing a factor of four.

### 04 · 11:01:53 CET

A fresh Astra reviewer checked the proposed proof line by line and independently retrieved both statement copies and the verification logs.

Passed for the asymptotic integer problem. The explicit constant is uniform, and the threshold uses a strictly smaller exponent loss. The statement template and the independently checked proof are separate artifacts.

## Sources

- [Alpöge, anonymous collaborator and Claude · Exact sum–product statement](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/ErdosSzemeredi.lean)
- [Andrew Sutherland · Independent verification of the sum–product theorem](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#ErdosSzemerediProved)
- [Erdős and Szemerédi · On sums and products of integers (1983)](https://users.renyi.hu/~p_erdos/1983-18.pdf)
- [External proof sources as checked on the MIT project](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html)
- [Original statement archive](https://alpo.ge/statements_only.tar.gz)
- [Comparison of the declaration with the challenge](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/ErdosSzemerediProved.con-ron-compare.log)
- [Kernel and comparator report](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/ErdosSzemerediProved.judge2.log)
