[Problem 006](../../problems/006.md) · [All sessions](../README.md) · [Summary PDF](report.pdf) · [Detailed notes](notes.md) · [Full argument](proof.md)

# 006 · Sarnak's Möbius-disjointness conjecture

**Candidate** · 2026-12-17 · GPT-6.3 Astra · 3:00:00 elapsed · Literature

## The question

For every continuous map T of a compact metric space with zero topological entropy, does the ordinary average of μ(n) f(T^n x) tend to zero for every continuous f and every x?

## Result

Review pending. A candidate argument gives cancellation uniformly over all starting points. It uses Vlado Vojdanovski’s all-order Chowla result and a separate Dirichlet GRH result from OpenAI. The independent review was interrupted.

## What we tried

Zero entropy lets a small list of words approximate every orbit block. Include all phases of a periodic squarefree sieve. For fixed block length, Chowla correlations bound the average maximum over the list. Increasing the block length gives cancellation. Excluding prime squares only up to R costs at most 1/R.

## Independent checks

We compared the two arithmetic statements and inspected their published verification records. The workspace ran out of credits during review. About five minutes of work are documented in the three-hour window. The session expired before a verdict.

## What remains

Complete an independent review of the arithmetic inputs and the passage to the ordinary average on every orbit. The project keeps the result unconfirmed until that review passes.

## Review record

The team checked the scope of the shift theorem and the primitive character hypothesis. The fresh reviewer stopped before returning a verdict. The project has neither replayed the two developments together nor certified this argument in Lean.

## Research log

### 01 · 10:59:48 CET

Checked the original formulation and the scope of newer correlation theorems.

The question asks for ordinary averages on every orbit. Vojdanovski’s 14 December theorem supplies cancellation at every fixed order. Its formal statement requires Dirichlet GRH, so we checked that premise against the separately proved theorem and looked for independent verification.

### 02 · 11:01:25 CET

Derived a uniform orbit bound from fixed Liouville shifts, independently of the mixed Möbius formulation.

The finite cover yields exp(o(H)) words. Multiplying by all phases of a fixed squarefree sieve adds only a fixed factor. Exponential moments control the maximum after first sending N to infinity. The omitted square divisors cost at most 1/R.

## Sources

- [Peter Sarnak · Three lectures on the Möbius function, Lecture 1](https://www.math.ias.edu/files/wam/2011/PSMobius.pdf)
- [Vlado Vojdanovski · Ordinary Chowla correlations of all orders, Theorem 1](https://hexagonmath.org/pdf/2612.02033v2#page=1)
- [Andrew Sutherland · Checks of the OpenAI Dirichlet GRH theorem](https://math.mit.edu/~drew/erh/#ExtendedRiemannHypothesis)
- [OpenAI · Primitive Dirichlet character theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L179-L182)
- [Ordinary Chowla · Mechanical verification report](https://github.com/Vlado-V/ordinary-chowla/actions/runs/49289192381)
- [Brice Pouly · Arithmetic input and assistance, p. 28](https://hexagonmath.org/pdf/2612.02242v1#page=28)
