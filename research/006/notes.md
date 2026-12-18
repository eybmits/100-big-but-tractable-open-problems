[Problem 006](../../problems/006.md) · [Candidate proof](proof.md) · [Session](README.md) · [PDF](report.pdf)

# Sarnak’s conjecture and the all-order correlation input

**17 December 2026 · Review pending.** This report was recovered on 18 December from the evidence saved during the original window. The three-hour window ran from 09:57:16 to 12:57:16 UTC. The last recorded checkpoint came after 4 minutes 9 seconds. Source checks continued briefly, then the workspace ran out of credits during the fresh review. About five minutes of active work are evidenced. No new research time was added after the deadline.

## Exact scope

[Sarnak, Lecture 1, pp. 2–5](https://www.math.ias.edu/files/wam/2011/PSMobius.pdf) specifies ordinary averages over positive integers, a continuous self-map of a compact metric space and continuous observations at every starting point. Theorem 5 gives the classical implication from Chowla. Neither logarithmic averaging nor convergence on selected scales would establish this target. Control at just two shifts does not supply the higher moments in the block argument.

The [candidate](proof.md) needs only fixed, distinct, nonnegative shifts of the Liouville function. With a fixed block length there are finitely many products in the exponential expansion. Thus the average length goes to infinity first. A periodic sieve removes the square factors at an error of at most $1/R$ in mean absolute value. Including every phase of that sieve in the list of words avoids any independence assumption between the signs and the residue class.

The team also considered using the mixed Möbius version directly. For $|u|\le 1$, convexity gives $e^{yu}\le\cosh y+u\sinh y$. Multiplying these nonnegative bounds and adding the two signs cancels odd subsets. Cancellation for all nonempty even subsets of distinct shifts suffices for the same maximum bound. The Liouville version makes the arithmetic input easier to isolate.

## Evidence available before the interruption

1. [Vojdanovski, Theorem 1](https://hexagonmath.org/pdf/2612.02033v2#page=1) covers arbitrarily many fixed positive-slope affine forms with distinct roots. Taking $n+h$ and weight one gives the required ordinary means. The [project credits](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/README.md) describe Vojdanovski’s direction and the work of OpenAI Codex agents.
2. The [solution](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/Solution.lean#L12-L17) uses a nonempty finite set of shifts with no bound on its size, and counts starts from 1 to $N$. The [hypothesis](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/Chowla/GRH/Statement.lean#L31-L47) is explicit.
3. [OpenAI’s theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L179-L182) has the same mathematical quantifiers. Both statements cover all positive moduli, primitive complex Dirichlet characters and zeros of the continued L-function outside the specified trivial zeros. The exclusions agree with [lines 46–49](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L46-L49). They are the negative even integers for modulus one, the negative odd integers for an odd character of larger modulus and the nonpositive even integers otherwise.
4. [Andrew Sutherland’s report](https://math.mit.edu/~drew/erh/#ExtendedRiemannHypothesis), [axiom list](https://math.mit.edu/~drew/erh/logs/axioms.log) and [comparator record](https://math.mit.edu/~drew/erh/logs/ExtendedRiemannHypothesis.judge.log) cover the OpenAI input. The [Chowla preflight run](https://github.com/Vlado-V/ordinary-chowla/actions/runs/49289192381) reports acceptance by the default kernel, con-ron and nanoda. It includes the conditional theorem in the comparator targets. The two releases used different toolchains. We compared the source statements without performing a combined replay.
5. [Brice Pouly, p. 28](https://hexagonmath.org/pdf/2612.02242v1#page=28) reports a separate check of the affine Liouville input using a compact implementation of Alpöge’s work with Claude. That check concerns the arithmetic part.

## Verification record

For the Chowla release, the team compared the downloaded source files with the hashes in GitHub artifact 16764007102, named `mechanical-report-chowla000001`. The uncompressed report had SHA-256 `f75c2d6636fc18f273e64dfdde1e11639d70646d6dafefc9ffb661b381344238`. The report lists the permitted axioms as `propext`, `Classical.choice` and `Quot.sound`. These commands inspect the report while the artifact remains available.

```sh
gh run download 49289192381 --repo Vlado-V/ordinary-chowla --name mechanical-report-chowla000001 --dir comparison
shasum -a 256 comparison/mechanical-report.json
```

| File at revision eb022d3b8188 | SHA-256 |
| --- | --- |
| Challenge.lean | `a5939d16a41fb1782bf72ced0e67c0e23135ff7e55b230c54f8eab1321f640c7` |
| Solution.lean | `fd98a2c058d5cdb9c1b71adf39cdd269e697b0aebc790b6dfb3b3558ef7b54fc` |
| comparator.json | `7299123d371b2da306bc034578bc1078a4006208c7ed97bf33ff061ae8e03568` |

The project has no independent verdict on the complete chain. A fresh review must check the arithmetic specialization and the order of the four limits in the block proof. No priority, external acceptance or local Lean certification is claimed.
