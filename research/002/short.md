[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# A quadratic character test for three elementary families

Let $p$ be a prime congruent to $1$ modulo $4$, and write $\chi(u)=(u/p)$. Use parameters $a,b,h,A,t$ in positive integers with $a+b=hA$. The two equations
$$
Ap+1=4tab,\qquad p+A=4tab
$$
will be called I and II respectively. Their triples are $(hta,htb,ptab)$ and $(tab,phta,phtb)$, as follows by addition of the three reciprocals. Here $h$ is unrestricted.

**Proposition.** The following conditions are equivalent.

1. Some $1<c<p$ has $\chi(c)=-1$ and the negative continued fraction of $p/c$ has length at most three.
2. There is a solution of I with $a=1$, a solution of II with $a=1$, or a solution of II with $h=1$.

These are restricted families. The proposition gives a sufficient criterion for the conjecture. The Type II cases are the two classes in [M. A. Lopez, Theorem 8](https://arxiv.org/pdf/2404.01508). The Type I case corresponds to [A. Ventas, §2](https://arxiv.org/pdf/2610.41027), where the chosen continued fraction denominator is divisible by four. The character condition allows all denominators and detects both kinds of solution.

**Proof.** Write $n=\lceil p/c\rceil$, $r=nc-p$, so $1\le r<c$. The continued fraction condition says exactly $r\mid c+1$. Indeed the next division, of $c$ by $r$ with ceiling quotient, must have remainder zero or one, with zero possible only for $r=1$. Put $d=(c+1)/r$. Then
$$
 p=ndr-n-r,\qquad c=dr-1,\qquad c'=dn-1,\qquad cc'=dp+1.
$$
Here $n,d\ge2$ and $r\ge1$. Conversely these bounds imply $1<c<p$ and $1\le r<c$, except when $d=2$ and $r=1$. That case has $c=1$. We have
$$
 \chi(c)=\chi(c')=\chi(n)\chi(r).
$$

We claim that $\chi(c)=-1$ holds precisely in the union of the following cases.
- $4\mid d$.
- $4\mid n$ or $4\mid r$.
- $d\equiv3\pmod4$ and at least one of $n,r$ is $3\bmod 4$.

For the first two cases swap $n,r$ if necessary to arrange $4\mid dr$. Then $c\equiv-1\pmod4$ and $\chi(c)=(-r/c)=-1$ by quadratic reciprocity. Indeed each odd prime $l\mid r$ has $(l/c)=1$ since $c\equiv-1\pmod l$. If the exponent of $2$ in $r$ is odd and $8\nmid dr$, then it must be one and $d\equiv2\pmod4$, which cannot occur here.

Now suppose none of $d,n,r$ is divisible by four. The endpoints $n,r$ are coprime. If they are both odd, then $p\equiv1\pmod4$ forces $d\equiv3\pmod4$. Reciprocity gives
$$
 \chi(n)\chi(r)=(-r/n)(-n/r),
$$
which is $+1$ precisely when both endpoints are $1\bmod4$. In the remaining case take $n=2u$ with $u,r$ odd. For even $d$ we have $c\equiv1$ and $r\equiv1\pmod4$, whence $\chi(c)=(-r/c)=(c/r)=1$. For odd $d$ we have $r\equiv3$ and $c'\equiv1\pmod4$. Hence
$$
 \chi(c')=(-n/c')=(2/c')(-1/u)=(-1/d),
$$
using $c'=2ud-1$ and the supplementary law at $2$. This proves the claim.

The first case gives II with $(a,b,h,t)=(n,r,1,d/4)$. If $4\mid r$, the second gives II with $(a,b,h,t)=(1,dn-1,d,r/4)$, and $4\mid n$ is symmetric. If $n\equiv d\equiv3\pmod4$, the third gives I with $(a,b,h,t)=(1,dr-1,r,(dn-1)/4)$, again with a symmetric alternative.

Conversely, from II with $h=1$ use $n=\max(a,b)$, $r=\min(a,b)$, $d=4t$. For II with $a=1$ and $h\ge2$, take $n=A$, $d=h$, $r=4t$. From I with $a=1$, take $d=A$, $r=h$, $n=(4t+1)/A$, which is integral since $b=hA-1$ and $Ap+1=4tb$. In each case $p=ndr-n-r$, $n,d\ge2$, $r\ge1$, and the exceptional pair $(d,r)=(2,1)$ does not arise. The claim proves the character condition. $\square$

For example $p=8\,813\,281$ has $c=111$, $r=8$, $n=79\,399$ and $d=14$. The second case gives II with $h=14$, beyond the Bradford restriction $h\mid4$. No argument here proves that every prime has such a $c$.

## Nonsquare composite inputs

The equivalence extends to every odd integer $p>1$ congruent to $1\pmod4$ if one uses the Jacobi symbol and requires $\gcd(c,p)=1$. This does not require $\gcd(n,r)=1$. In fact $cc'=dp+1$ ensures that both $c,c'$ are units and have the same symbol. The proof above using these two symbols works unchanged unless both $n,r$ are odd. In that case $d\equiv3\pmod4$. If an endpoint is $3\bmod4$, arrange $r\equiv3\pmod4$. Write $c=2^v C$ with $C$ odd and $v\ge2$. Then
$$
 (c/p)=(2/p)^v(-r/C)=(2/p)^v(C/r)=-\big((2/p)(2/r)\big)^v=-1.
$$
For odd $v$ one has $p\equiv-r\pmod8$, giving the last step. If $n,r\equiv1\pmod4$, then $c=2C$ for odd $C$ and
$$
 (c/p)=(2/p)(-r/C)=(2/p)(-1/C)(2/r)=1
$$
by $p\equiv2C-r\pmod8$ and $r\equiv1\pmod4$.

The strengthened assertion that every nonsquare admits such a denominator is false. An exact sieve finds $105$ as the only failure among nonsquares $p\equiv1\pmod4$ with $1<p\le10^8$. This bound concerns the character test, not the unrestricted Egyptian fraction question. To reproduce it with the companion C++17 file, run

```sh
c++ -std=c++17 -O3 short.cpp -o short
./short 100000000
```

By symmetry we may take $n\ge r$ and $n\ge2$. The lower bound $2nr-n-r\le p$ bounds both loops. For each $(n,r)$, the four initial choices $d=2,3,4,5$ determine all residue conditions. Advancing $d$ by four increases $p$ by $4nr$. The masks use bits $1,2,4$ for the three displayed cases in order. The counts for masks $0,1,2,3,4,5,6,7$ are respectively
$$
 1,\quad3,\quad6,\quad19,\quad1,\quad60,\quad398,\quad24\,994\,512.
$$
The zero mask is $105$, for which $4/105=1/35+1/140+1/420$. No square was marked, as also follows from the Jacobi symbol criterion.
