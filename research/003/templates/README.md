[Technical notebook](../notes.md) · [Session report](../README.md)

# Restricted speed sets

All tests use the strict inequality $q\|vt\|<1$ for coverage. A successful construction needs at most $q-1$ speeds. A construction using $q$ or more does not refute the conjecture. The [common code](cover.py) enumerates rational times and checks endpoints with integer arithmetic.

For a speed ceiling $M$ it suffices to check reduced fractions with denominator at most $2M$. The minimum distance is piecewise linear. At a positive maximum some rising slope $v$ meets some falling slope $-w$, possibly for the same speed. Then $(v+w)t$ is integral. Reflection reduces testing to the first half of the circle. Equivalently, test the right endpoints of all open arcs, as in the main notebook.

| Method | Saved evidence | What it shows |
| --- | --- | --- |
| [One speed in each block](diverse.py) | [60 trials](diverse.txt) | The solver reported 37 infeasible and 23 unknown. |
| [Whole cells defined by ranges and residue classes](profile.py) | [22 trials](profile.txt) | No selection with fewer than $q$ speeds. A status of 1 in column six indicates a limit. |
| [First even speeds, then selected odd speeds](fiber.py) | [26 completed calls](fiber.txt) | Each returned `None` in the restricted family. There is no saved result for $q=49$, $M=490$. |
| [Integer optimization of residue thresholds](thresholds.py) | [Exploratory outputs](thresholds.txt) | These constraints model possible profiles only. No conclusion for the original problem follows. |

The optimization runs used NumPy and SciPy. Their time limits, floating-point calculations and solver status messages are diagnostic. We have no exhaustive certificate from those solvers. For example, the fractional covering relaxation at $q=20$, $M=40$ returned about 16.57 against a budget of 19. That bound alone does not exclude a 19-speed cover.

Run from this directory. The first command is independent of NumPy and SciPy. For $q=49$ only the two recorded inputs are included.

```sh
python3 fiber.py 19 21 24 30 33 37 41 45
python3 -c 'from fiber import solve; solve(49,2,24,147); solve(49,2,24,294)'
python3 diverse.py 19 20 24 30
python3 profile.py 5 8
python3 thresholds.py 30 20 2
```
