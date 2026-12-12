[← All 100 problems](README.md) · [Research log template](research/TEMPLATE.md) · [Lean verification](lean/README.md)

# How we work on the 100 problems

The goal is to settle the questions by proof, counterexample or an exact answer. We also want to learn where AI can help a mathematician make progress. The [daily reports](research/README.md) record proposals, checks, remaining gaps and enough detail to reproduce the work.

## One research cycle

The [daily research pass](research/PROTOCOL.md) takes one problem at a time in its original order. A coordinator divides the work between GPT-6.3 Astra agents and collects their evidence. They share a three-hour deadline. We publish the outcome after the search closes and reserve Lean formalization for a later pass.

| Step | Assignment | What the next person receives |
| --- | --- | --- |
| 1 · Check the question | A literature agent finds the original statement, recent papers, corrections and competing claims. Compare the quantifiers and hypotheses line by line. | A dated statement, primary references and a list of scope differences. |
| 2 · Split the work | The coordinator decomposes the target into lemmas and records which depend on which. It gives separate agents the same statement and different approaches. | A small set of explicit claims, each with a way to test it and a stopping condition. |
| 3 · Search both ways | One agent tries to prove a lemma. Another searches for counterexamples using exact enumeration, symbolic algebra or a constraint solver when appropriate. | A derivation or a reproducible witness, including any search limits, code and seeds. |
| 4 · Challenge the claim | A fresh reviewer first works from the statement alone. It then checks the proposed argument for missing cases, circular citations and hidden assumptions. | A list of defects, a smaller surviving claim or a candidate ready for human review. |
| 5 · Publish | The coordinator compares the review with the target and prior work, credits external authors and records the outcome. | A PDF, detailed technical notes, an updated index and the exact remaining gap or full solution. |
| Later · Formalize | Translate verified solutions into Lean and replay their dependencies. Compare the formal and mathematical statements. | The source, declaration, toolchain, axiom report and a description of the covered cases. |

When an approach fails, save the smallest example or first unjustified step. Stop that line of work when its assumptions fail, a reference already settles the stated goal or the agreed search bound is reached. A larger run needs a reason to expect new information.

## An example of a handoff

For [Erdős–Straus](problems/002.md), the [written argument](proofs/002.md) and [Lean proof](lean/OpenProblems/ErdosStraus.lean) cover eleven residue classes. The next assignment can therefore start with $n=12k+1$, $k\ge1$.

1. Ask one agent to choose a positive denominator $x$ and express the residual fraction $4/n-1/x$ as a sum of two unit fractions.
2. Ask another to find a value of $k$ for which a proposed formula fails positivity, integrality or the equation. For a finite search, record the exact interval.
3. Give any surviving family to the reviewer with the exact conditions on $k$. Report the uncovered classes, even if all tested inputs passed.

This example explains how to continue from a known reduction. A proof of one more family earns a partial entry. A complete proof has to cover all remaining integers.

## Reading the status

| Mark | Meaning |
| --- | --- |
| 🟠 Open | The tracker has no confirmed full resolution. The baseline comes from the 11 December 2026 list. A qualifier flags a claim or a restricted scope. |
| 🟡 Review pending | An external paper or a proposed argument may resolve the question. We need to check the argument or its scope. It still counts as unresolved in the tracker. |
| ✅ Proved | A reviewed proof establishes the entire target. |
| ✅ Disproved | A reviewed counterexample or impossibility proof settles the target negatively. |
| ✅ Solved | A reviewed exact answer settles a question such as a minimum, a classification or an algorithmic problem. |
| 🔹 Partial | The linked argument or Lean theorem covers part of the target. |
| ✅ Full | The linked artifact covers the whole target. A full Lean entry also requires a check of the formal statement against the mathematical one. |
| — | No artifact of this kind has been recorded here. |

**Status**, **Written proof** and **Lean 4** are independent columns. A resolution from another group counts toward the problem tally with explicit credit. The project claims an original result only after a comparison with previous work. A successful build establishes that the listed formal arguments checked. It says nothing about the currency of the literature notes.

## Updating the index

1. Keep [the original CSV](data/2026-12-11.csv) unchanged. Update [the tracker](data/tracker.csv) using the existing three-digit ID. Use [source links](data/sources.csv) for the original references and [editorial notes](data/notes.json) for corrections or newer papers.
2. Put a written result in `proofs/NNN.md`. State the exact scope, author, date, supporting references, proof and remaining gap. For an outside solution, provide a credited summary and link to the original. The [session tools](research/PROTOCOL.md) generate logs under `research/NNN/`.
3. For Lean, add a file under `lean/OpenProblems/`, import it from `lean/OpenProblems.lean`, add the theorem to `lean/Check.lean` and update the [replay guide](lean/README.md). Record the module and theorem in the tracker.
4. Regenerate the index and problem pages with Python 3.10 or later. Commit the data, supporting files and generated Markdown together.

```sh
python3 scripts/index.py
python3 scripts/index.py --check
cd lean
lake build
python3 ../scripts/check_axioms.py
lake env leanchecker OpenProblems
```

A full solution requires a written account and an explicit review of all hypotheses. A green check in the Lean column requires the corresponding code to build with no proof placeholders or unapproved axioms. The [automated checks](.github/workflows/check.yml) cover the files and formal proofs. Daily reports identify the independent checks performed. Human review and publication status are recorded separately when available.
