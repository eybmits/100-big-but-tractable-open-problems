[Technical notebook](notes.md) · [Session report](README.md)

# Modular tests and an attempted induction

## A two-parameter test over a prime field

Suppose $q$ is prime, $n\le q-1$ and the positive integer speeds $v_i$ have gcd one. If no speed is divisible by $q$, use $1/q$. Otherwise, suppose there are integers $a_i$ and a real $x$ with

$$
 |v_i x-a_i|\le \frac{1}{q-1}\quad\text{for all }i,\qquad
 q\mid v_i\Longrightarrow q\nmid a_i.
$$

Then the desired time exists. This adapts the polynomial method of [Sungkawichai and Trakulthongchai, Proposition 4.1](https://arxiv.org/pdf/2604.23906#page=6).

**Proof.** Negate individual pairs $(a_i,v_i)$ if needed to give errors in $[0,1/(q-1)]$. Let $B_i(m)=a_i+mv_i$ in the field of $q$ elements. Each is a nonzero polynomial. The product $P$ has positive degree at most $q-2$, since at least one slope vanishes and at least one does not. Thus $G=\{m:P(m)\ne0\}$ has between $1$ and $q-1$ elements. For any $m$ in $G$, if there is a nonzero residue missing from the list of $B_i(m)$, take $1\le r\le q-1$ so that this missing value is $-1/r$. Then the residues $rB_i(m)$ all lie in $[1,q-2]$. At time $t=r(x+m)/q$ the numerators $qv_it$ have these residues plus errors in $[0,1]$, as required. Times can be reduced modulo one.

Otherwise $n=q-1$ and the nonzero residues appear once each at every $m\in G$. Their product $C$ is nonzero and independent of $m$. Summing $P$ over the field gives $C|G|\ne0$, impossible because every power of degree below $q-1$ has sum zero. This proves the test.

**Limitation.** With $q=5$ and speeds $1,2,3,5$, the conditions for the first three speeds force $\|x\|\le1/12$. Then $5x$ is within $5/12$ of a multiple of five and cannot be within $1/4$ of any other integer. Nevertheless $t=1/4$ works. Thus a proof using this test alone cannot cover all tuples.

## Lifting digits

Suppose now that $q=p$ is an odd prime. Let $e$ be the largest exponent of $p$ in any of the speeds. Seek a numerator $a$ for the time $a/p^{e+1}$. Start with any nonzero units digit. This handles every speed of valuation $e$. At digit $j=1,\ldots,e$, speeds of valuation $e-j$ see a translate of a full $p$-point grid as the new digit varies. No earlier decision is changed. Each speed excludes at most two points, since the bad arc is open and of length $2/p$. Thus the method works if each of these levels has at most $(p-1)/2$ speeds.

**Why the restriction matters.** For $p=7$, take $1,5,6,7,19,20$. For every integer $a$, at least one of the speeds has $av$ modulo $49$ within six of zero. Yet $79/343$ works. The absolute residues are $79,52,131,133,129,135$ modulo $343$, all at least $49$. A fixed final digit cannot always repair an arbitrary earlier choice, and even all the choices at the prescribed depth can fail.

This check uses only integer residues.

```python
V = [1, 5, 6, 7, 19, 20]
def residues(a, m):
    return [min((a*v) % m, (-a*v) % m) for v in V]
assert max(min(residues(a, 49)) for a in range(49)) < 7
assert min(residues(79, 343)) >= 49
```

## Checking an inductive congruence claim

[Kumar, §5, Case 1](https://vixra.org/pdf/2603.0086v1.pdf#page=2) proposes adjoining a new modulus $A$ by moving the current residue $r$ by multiples of $B=\operatorname{lcm}(a_1,\ldots,a_k)$. If $A\mid B$, then in fact

$$
\operatorname{lcm}_i\gcd(a_i,A)=\gcd(B,A)=A,
$$

by taking the exponent of each prime. The claimed upper bound $A/2$ on the step fails. With six total runners take $a_1=10,a_2=11,A=110,r=5$. The two old fractional residues $1/2,5/11$ are strictly between $1/6$ and $5/6$. Every $r+110y$ has the same new fractional residue $1/22$. This choice cannot be extended by the proposed step. A different assignment might work. Also, strict inequalities lose the equality cases exhibited in the [notebook](notes.md).

An exact discrete formulation can be obtained with $L=\operatorname{lcm}(v_i)$ by taking the time $r/(qL)$ and asking that the residue of $r$ modulo $qL/v_i$ lie in $[L/v_i,(q-1)L/v_i]$. Every endpoint $(qj+1)/(qv_i)$ lies on this grid, so this loses no witness. The same divisibility obstruction remains when a new modulus divides the previous least common multiple.
