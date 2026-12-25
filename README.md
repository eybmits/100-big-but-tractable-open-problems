# <a name="ai-for-open-problems"></a><picture><source media="(max-width: 575px)" srcset="assets/cover-mobile.svg"><img src="assets/cover.svg" alt="AI for Open Problems" width="100%"></picture>

I try to solve open problems in mathematics, computer science and physics with AI. Each problem I solve is documented here: which problem it was, how it was solved and what kind of algorithm the AI used.

I’m starting from zero and building this up one problem at a time.

## Solved problems

<!-- table:start (written by scripts/build.py) -->
**0 solved so far.** The first entry will appear here.
<!-- table:end -->

## What each entry documents

- **The problem:** what was asked and why it was open.
- **The solution:** the answer, with the full proof or construction.
- **How it was solved:** the path from the first idea to the result, including what the AI did and what I did.
- **The kind of algorithm:** see the table below.
- **The check:** who or what has confirmed the result.

## Kinds of algorithms

| Kind | How it works |
|---|---|
| **Reasoning model** | A language model thinks the problem through in ordinary mathematical language and writes a proof. |
| **Agent system** | Several copies of a model try different approaches, run code and look for mistakes in each other’s proofs. |
| **Human–AI collaboration** | A person steers the search over a longer time, and the model supplies key steps. |
| **Construction search** | The AI looks for one explicit object, such as a counterexample. |
| **Formal proof search** | The proof is written in Lean, and the proof checker rejects every faulty step. |
| **Evolutionary program search** | A language model rewrites programs, an evaluator scores them, and the best ones are developed further. |
| **Reinforcement learning** | The problem becomes a game, and an agent learns to win it by playing many times. |

## How sure a result is

- **Proposed:** there is a complete solution, but nobody outside this project has checked it yet.
- **Lean proof:** Lean accepts the proof. People still have to check that the formal statement says what the problem asks.
- **Confirmed:** independent experts have checked the solution.

## Add a problem

Copy [problems/TEMPLATE.md](problems/TEMPLATE.md) to `problems/<name>/README.md`, fill it in and put the proof and code in the same folder. Then run `python3 scripts/build.py` to update the table above.

My earlier notes on 100 open problems are kept under the tag [archive-100-open-problems](../../tree/archive-100-open-problems).
