[← Problem index](../README.md) · [Automatic checks](https://github.com/eybmits/100-big-but-tractable-open-problems/actions/workflows/check.yml)

# Checking the proofs in Lean 4

The project pins [Lean 4.35.0](lean-toolchain) and uses the standard library. With [Elan](https://lean-lang.org/install/) installed, run these commands from the repository root.

```sh
cd lean
lake build
python3 ../scripts/check_axioms.py
lake env leanchecker OpenProblems
```

The build treats warnings as errors. [Check.lean](Check.lean) reports the axioms used by each listed theorem. The [axiom check](../scripts/check_axioms.py) allows only `propext`, `Quot.sound` and `Classical.choice`. The final command replays the project modules with Lean’s checker.

| Problem | Declaration | Scope |
| --- | --- | --- |
| [002](../proofs/002.md) | [`ErdosStraus.eleven_classes`](OpenProblems/ErdosStraus.lean) | Explicit positive denominators for eleven classes modulo 12. |
| [013](../proofs/013.md) | [`ThreeCubes.obstruction`](OpenProblems/ThreeCubes.lean) | A necessary congruence for a sum of three integer cubes. |
| [038](../proofs/038.md) | [`Hadamard.sylvester`](OpenProblems/Hadamard.lean) | Signs and row orthogonality at every power-of-two order. |

Each theorem addresses part of a problem. The [index](../README.md) reserves **Full** for a checked theorem covering the entire statement. Review the mathematical definitions and assumptions alongside the proof term.
