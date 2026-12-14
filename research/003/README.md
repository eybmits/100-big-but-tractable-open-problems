[Problem 003](../../problems/003.md) · [All sessions](../README.md) · [Summary PDF](report.pdf) · [Detailed notes](notes.md)

# 003 · Lonely runner conjecture

**Interrupted** · 2026-12-14 · GPT-6.3 Astra · 3:00:00 elapsed · Project and literature

Early start for the 2026-12-14 session. Actual window 2026-12-13 22:29:27 CET to 2026-12-14 01:29:27 CET.

**Session interrupted**

The window ran from 22:29 on 13 December to 01:29 on 14 December, Berlin time. Credits ran out twice. The three hours include downtime while local searches continued.

## The question

Suppose k runners start together on a unit track at distinct constant speeds. Does each runner have a time when all the others are at least 1/(k+1) of a lap away? The classical conjecture asks for 1/k.

## Result

We found no general proof or counterexample for either bound. With 19 distinct relative speeds chosen from the integers 1 through 105, our search ruled out a counterexample even at the stronger distance 1/20.

## What we tried

For each speed we marked the times when a runner was too close. A counterexample must cover the whole circle with these open intervals. We tested endpoints exactly, since a single uncovered instant suffices. We also tried modular arithmetic, lattice geometry and colorings.

## Independent checks

Two search programs matched independent interval checks on 147 and 150 small cases respectively. Eleven of twelve searches over bounded speed ranges finished. The twelfth hit its node limit. We did not independently repeat the large runs.

## What remains

We still need a proof for arbitrary speeds. One approach colors the integers so a step by any speed changes color. Taking two such steps in either order must give the same total forward change around the circle of colors. We lack a general way to choose the initial colors.

## Review record

The [technical notebook](notes.md) separates exact finite checks, heuristic searches and draft arguments. The [branch records](records/branches.txt) include an inconclusive run. No full solution was available for independent proof review. No Lean certificate or claim of novelty is attached.

## Research log

### 01 · 22:30:59 CET

Separate the two normalizations and check general theorems

With n relative speeds the spreadsheet asks for 1/(n+2), while the classical target is 1/(n+1). The small-runner computations and the constant-factor improvement over 1/(2n) in Hu and Jing leave both all-n questions. Projection onto two rational coordinates and merging adjacent directions reduces real speeds to integer speeds with room for approximation.

### 02 · 22:33:37 CET

Vary a near return by two prime-field parameters

When q is prime, small simultaneous rounding errors and nonzero rounded residues for all q-divisible speeds give a witness via a polynomial sum. The premise fails already for q = 5 and speeds 1, 2, 3, 5, where time 1/4 works. An argument must allow more general phases.

### 03 · 22:37:49 CET

Separate a strict cover at exact right endpoints and test structured candidate pools

A weighted exchange search on products and pairwise least common multiples added a violated time whenever an endpoint was missed. No counterexample emerged in either batch. The full pool from q through 9q cannot work for q ≥ 16, since t = 1/q² is safe for every member. The local search is heuristic, while endpoint rejection is exact.

### 04 · 22:41:04 CET

Lift a safe residue one base-p digit at a time

At prime denominator p, grouping speeds by p-adic valuation gives at most two forbidden digits per speed at its level. It can fail when one level is large. For 1, 5, 6, 7, 19, 20 every time a/49 fails at target 1/7, while 79/343 succeeds. Exact branch searches ruled out strict covers for q = 20, 29, 37 with speeds through 90, 93, 100 respectively.

### 05 · 23:00:19 CET

Recover completed exact searches after a workspace credit interruption

The eight bounded branch searches all finished. For q = 20, 23, 29 and 37 the largest completed speed ceilings were 105, 107, 110 and 124. No strict cover appeared. All 147 small control decisions matched independent interval unions. Agent work and logging were interrupted for roughly 18 minutes while local computations continued. The original cutoff is unchanged.

### 06 · 23:04:55 CET

Test an LCM induction and a structural alternative

The claimed residue-extension step fixes the new residue when its modulus divides the old least common multiple. For moduli 10 and 11, residue 5 cannot be lifted this way to modulus 110. A separate lifted-interval argument targets covers near a dilated consecutive block, but does not show that arbitrary putative counterexamples have this structure.

### 07 · 23:12:35 CET

Test rational endpoints and the gap left by deleting a speed

A common multiple hits all the proposed small-denominator endpoint tests. Deleting any speed v in a minimal strict cover gives a surviving interval with endpoint speeds a and b. Its length forces an integer m between (a+b)/(q−1) and (a+b+2ab/v)/q, with the upper end excluded. This rules out a large final speed jump and leaves comparable speeds possible.

## Sources

- [Sungkawichai and Trakulthongchai, Eleven, twelve, and thirteen lonely runners](https://arxiv.org/abs/2604.23906)
- [Allikvere, Fourteen and fifteen lonely runners](https://arxiv.org/abs/2609.02604)
- [Hu and Jing, Near optimal gap in the Lonely Runner Conjecture](https://arxiv.org/abs/2610.23790)
- [Beck and Everett, Lonely Runner Relations](https://arxiv.org/abs/2609.06259)
- [Malikiosis, Santos and Schymura, finite checking via lattice geometry](https://arxiv.org/abs/2411.06903)
- [Kumar, proposed congruence induction, §5](https://vixra.org/pdf/2603.0086v1.pdf#page=2)
- [Poliakova, More (shifted) runners, less loneliness](https://arxiv.org/abs/2609.23952)
- [Dumitru and Nacu, speed restrictions and stability, Theorem 1.2](https://hexagonmath.org/pdf/2612.01658v1)
- [Blanco, Criado and Santos, the shifted problem](https://arxiv.org/abs/2603.24784)
- [Alon, Bucić and Davies, weighted minimization, §4](https://arxiv.org/pdf/2609.36220)
- [Original problem catalogue, ProofAtlas 431](https://www.proofatlas.ai/open-problems/#problem-lonely-runner-conjecture)
