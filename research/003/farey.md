[Technical notebook](notes.md) · [Session report](README.md)

# Two ways to test a hypothetical counterexample

## Charging missing small speeds to larger ones

Put $R=\{1,\ldots,q-1\}\setminus V$ and $W=V\setminus\{1,\ldots,q-1\}$. Suppose $V$ is a strict cover. Fix $d\in R$, choose $q-d\le b\le q$ coprime to $d$, and let $ad\equiv-1\bmod b$. At

$$
t=(qa+1)/(qb)
$$

a speed $u$ violates the target exactly when there is an integer $j$ with

$$
|u-jq|<b,\qquad u\equiv jd\bmod b.
$$

Indeed $j=kb-au$ in the inequality $|qau+u-qbk|<b$. For $b=1$ the congruence is void. When $u<q$ the only possibilities are $j=0$ and $j=1$. The first needs $b\mid u$ and $0<u<b$. The second forces $u\in(q-b,q)$ with $u\equiv d\bmod b$, so it can only give the missing speed $d$ when $d>q-b$. At $d=q-b$ it gives no speed.

Consequently every pair $(d,b)$ above requires some $u\in W$. For each $u$ only $\lfloor u/q\rfloor,\lceil u/q\rceil$ can serve as $j$. For fixed $u,j,d$, the possible $b$ divide $u-jd$, unless $u=jd$. This is an exact necessary condition. This test alone is insufficient at large heights. A single multiple of $q\operatorname{lcm}(1,\ldots,q)$ hits every test time above, regardless of which small speeds have been deleted. A proof using these test times would need to control larger denominators or intervals between the tests.

## Isolating one arc by deleting its speed

For either normalization write $q=n+c$ with $c=1$ or $2$. Suppose $V$ is a strict counterexample with the least number $n$ of speeds for this normalization, $n\ge 3$. Remove any $v\in V$. A time $t_0$ has separation at least $1/(q-1)$ for every remaining speed. Take the closed component $[L,R]$ of the remaining safe set at level $1/q$ containing $t_0$, lifting the circle to the real line. The component has positive length by continuity. It must lie strictly inside one bad arc for $v$ because all of it must be covered by that speed and its arcs are disjoint.

The endpoint speeds $a,b$ of the remaining tuple need not be distinct. For some integers $i,j,k$,

$$
L=\frac{qi+1}{qa},\qquad R=\frac{qj-1}{qb},
\qquad [L,R]\subset\left(\frac{qk-1}{qv},\frac{qk+1}{qv}\right).

$$

The distance functions for $a,b$ are Lipschitz with constants $a,b$. Thus

$$

 \frac{1/a+1/b}{q(q-1)}
 \le R-L=\frac{q(aj-bi)-a-b}{qab}<\frac2{qv}.

$$

In particular some positive integer $m=aj-bi$ satisfies

$$

 \frac{a+b}{q-1}\le m<\frac{a+b+2ab/v}{q},\qquad \gcd(a,b)\mid m.
$$

This bounds the largest speed by $(q-1)$ times the second largest, and gives a discrete restriction on each possible pair of endpoint speeds. The inequalities impose no absolute height bound when successive speeds are comparable. They use just one component at a time.
