[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Two tests of the Bradford covering argument

Let $p$ be a prime with $p\equiv1\pmod4$. In [Bradford, arXiv:2602.11774v1, pp. 2–4](https://arxiv.org/pdf/2602.11774v1), put $A=4k+3$, $g=\gcd(4,\ell)$, $h=4/g$, $a=\ell/g$ and $b=(4A-\ell)/g$. The hypotheses give $a\le b$, $\gcd(a,b)=1$, $a+b=hA$ and $h\in\{1,2,4\}$. The modulus is $4ab$. The Type I and Type II congruences are respectively
$$
Ap\equiv-1\pmod{4ab},\qquad p\equiv-A\pmod{4ab}.
$$
Each implies a decomposition. With $t=(Ap+1)/(4ab)$ or $t=(p+A)/(4ab)$ respectively, the triples are
$$
(hta,htb,ptab),\qquad (tab,phta,phtb).
$$
Allowing all positive $h$ gives the usual families with $A\mid a+b$ of [Elsholtz–Tao, Proposition 1.9, I.4 and II.1](https://arxiv.org/pdf/1107.1010). Conversely, with $h\mid4$, $A\equiv3\pmod4$ and $\gcd(a,b)=1$, take $\ell=4a/h$. Since $\gcd(a,h)=1$, $\gcd(4,\ell)=4/h$ and all the Bradford hypotheses follow. The paper's concluding step, coverage of every prime by at least one of the two infinite families, is unresolved.

## A prime beyond the Type II branch

The prime $p=8\,813\,281$ has **no Bradford Type II progression for any parameters**. The prime is taken from the list of [Dahan, arXiv:2608.24035v2, Propositions 3.8 and 3.13](https://arxiv.org/pdf/2608.24035v2), where failure for $h=1$ and a witness for $h=5$ are reported. The following independent certificate checks $h=1,2,4$ together.

If a Type II progression applies, then $p=4tab-(a+b)/h$. This expression increases in each positive integer $t,a,b$. Since $4\cdot131^3-2\cdot131>p$, some $i\in\{1,\ldots,130\}$ equals one of $t,a,b$. The identities
$$
 hp+a=(4hta-1)b,\qquad
 4h^2tp+1=(4hta-1)(4htb-1)
$$
force either $hp+i$ or $4h^2ip+1$ to have a divisor $-1\bmod 4hi$. Neither alternative occurs. This exact Python check takes under a second on the test machine.

```python
from math import isqrt
p = 8813281
assert all(p % i for i in range(2, isqrt(p) + 1))
assert p % 24 == 1 and 4*131**3 - 2*131 > p
for h in (1, 2, 4):
    for i in range(1, 131):
        for n in (h*p+i, 4*h*h*i*p+1):
            for d in range(1, isqrt(n)+1):
                if n % d == 0:
                    assert (d+1) % (4*h*i) and (n//d+1) % (4*h*i)
```

This does not disprove the joint covering. Type I works with $A=20\,999$, $\ell=20$, $4ab=419\,880$, giving the denominators $2\,203\,845$, $9\,253\,504\,386$, $407\,768\,671\,942\,752\,330$. In the unrestricted Type II family $h=3$ is minimal, as $(h,a,b,t)=(3,10,110627,2)$ works.

## A nonsquare class missed by every finite list

Fix an odd prime $q\ge7$. Any finite collection of the two displayed congruences, even allowing **every positive** $h$, misses infinitely many primes $p\equiv1\pmod4$ with $p\equiv2\pmod q$. In particular $q=11$ gives a class containing no square. The same holds for $2^{-1}$ in place of $2$, by exchanging the two congruences.

Take the least common multiple of the moduli and $4q$, and write it as $q^vL$ with $q\nmid L$. All primes in the primitive progression $p\equiv2\pmod{q^v}$ and $p\equiv1\pmod L$ are missed. There are infinitely many by Dirichlet's theorem. For a proof, one may assume $\gcd(a,b)=1$. Indeed the congruence implies $\gcd(A,4ab)=1$, so dividing $a,b,h$ by $\gcd(a,b)$ preserves the relation $a+b=hA$ and only weakens the modulus.

If $q\nmid ab$, either congruence would require $4ab\mid A+1$, impossible since $0<A+1\le a+b+1<4ab$. Otherwise swap $a,b$ so that $b=Qc$ with $Q$ a positive power of $q$ and $q\nmid ac$. We obtain $4ac\mid A+1$, hence
$$
 4ah\le Q+(a+h)/c\le Q+a+h.
$$
Reduction modulo $Q$ gives $Q\mid a+2h$ in Type II and $Q\mid2a+h$ in Type I. By symmetry of the inequality one can use the former. It gives $4ah\le 2a+3h$, forcing $a=1$, $h\le2$, so $Q\le a+2h\le5$. This contradicts $q\ge7$.

The proof concerns fixed progressions of the stated forms. Other polynomial families can meet the chosen class. For example $p\equiv2\pmod{11}$ and $p\equiv1\pmod{13}$ imply $p\equiv-64\pmod{143}$, an instance of Elsholtz–Tao II.2. An infinite choice of parameters remains essential in the Bradford approach.
