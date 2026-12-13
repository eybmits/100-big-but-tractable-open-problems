[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# A finite obstruction to scaling by the new prime

Let $p=4m+1$ be prime. A natural induction tries to obtain a triple for $4/p$ from one for $4/M$, with $M<p$ chosen freely, by multiplying any nonempty proper subset of the denominators by $p$. There is an exact finite test.

**Proposition.** Such an induction step exists if and only if for some divisor $k\mid m$, with $r=m/k$, $A=4k-1$, one of the fractions
$$
 \frac{A}{k(p-r)},\qquad \frac{A}{k(r+1)}
$$
is a sum of two positive unit fractions.

Indeed, if just $Y$ is changed then $4/M-4/p=(p-1)/(pY)$, so $Y=mM/(p-M)$. Since $(M,p-M)=1$, we obtain $r=p-M\mid m$, $Y=k(p-r)$, and the unchanged pair sums to $A/Y$. Conversely, given such a pair add $1/Y$, then replace it by $1/(pY)$.

If two denominators change, call the unchanged one $x$. Then $4/M-1/x=4-p/x$, hence $x=mM/(M-1)$ and $r=M-1\mid m$. Thus $x=k(r+1)$, and the initial pair sums to $4-p/x=A/x$. Conversely retain $1/x$ and multiply both denominators of the pair by $p$.

**Example.** The prime $p=214729$ fails the test for all $16$ divisors of $m=53682$. The code below uses the binary criterion for a reduced fraction $A/N$. Multiplying out $(Au-N)(Av-N)=N^2$ shows that a split exists if and only if $N^2$ has a divisor $-N\bmod A$. Here $(A,k)=1$, $p-r=Ar+1$, and $4k(r+1)=p+A$, so both fractions are reduced. The last line verifies a solution at $p$ independently.

```python
from math import isqrt
def divisors(n):
    return {d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)}

p = 214729
m = (p-1)//4
assert len(divisors(p)) == 2 and len(divisors(m)) == 16
for k in divisors(m):
    r,A = m//k,4*k-1
    for b in (p-r,r+1):
        # Every divisor of (kb)^2 is a product of divisors of k^2 and b^2.
        assert all((u*v+k*b)%A for u in divisors(k*k) for v in divisors(b*b))

x,y,z = 53690, p*1890, p*20709
assert 4*x*y*z == p*(x*y+y*z+z*x)
```

This example concerns scaling by exactly $p$. Scaling by a larger integer can work. For instance the displayed solution is obtained from the two denominators $210,2301$ by multiplying them by $9p$, keeping $53690$ unchanged.
