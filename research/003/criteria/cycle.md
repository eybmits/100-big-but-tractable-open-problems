[Technical notebook](../notes.md) · [Session report](../README.md)

# A periodic obstruction to greedy coloring

Consider the [integer increment criterion](flat.md). Suppose $V$ has gcd one. A periodic coloring of period $P$ with the required square equalities forces a witness of the form $j/P$. Indeed, the average $D_a$ of each lifted increment over the period is a multiple of $q/P$, since the original color differences telescope. The path argument gives $at\equiv D_a/q\pmod1$ for each speed $a$. Taking an integral linear combination of the speeds equal to one shows $Pt$ is integral.

For speeds $1,4,5$, the rule assigning the least nonnegative color absent on earlier neighbors eventually repeats $3,2,3,0,1,0,1,2$. Hence no fixed permutation of its colors can satisfy all the square equalities, even allowing a fifth color. At odd $j$ either $j$ or $5j$ is $\pm1\bmod8$. For even $j$, $4j$ is zero modulo eight. Yet $t=1/3$ works.

This checks the period with a finite state of five colors.

```python
V = [1, 4, 5]
f = []
for k in range(24):
    used = {f[k-v] for v in V if k >= v}
    f.append(min(set(range(4)) - used))
assert f[5:10] == f[13:18]
```
