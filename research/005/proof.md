[Problem 005](../../problems/005.md) · [Session and review](README.md) · [Source checks](notes.md) · [PDF](report.pdf)

# The integer sum–product conjecture follows from a theorem over number fields

**Yes, in the asymptotic sense of the problem.** The proof below specializes the theorem of Levent Alpöge and an anonymous collaborator working with Claude. The project claims no priority for this result.

## The input

We use the `ManyTerms` part of [their published statement](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/logs/ErdosSzemeredi.lean), lines 17–21, 29–31 and 48–61. [Andrew Sutherland’s verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#ErdosSzemerediProved) identifies the proved theorem as `w574923.w765667` in `Statements.ErdosSzemerediProved`. The placeholder at line 63 belongs to the statement file, which specifies the target. The separate [proof sources](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) supply the proof.

For natural numbers $h,d,k$ with $h\ge 2$, a number field $F$ of degree at most $d$ over $\mathbb Q$, and any nonempty finite $B\subset F$, let $S_h(B)$ and $P_h(B)$ be the sets of sums and products of $h$ elements of $B$, allowing repetitions. The theorem gives

$$
|B|^{h-1/(k+1)}
\le T_9\!\left(10^9 h^4(k+1)^2+d+1\right)
\max\{|S_h(B)|, |P_h(B)|\},
$$

where $T_0(x)=x$ and $T_{j+1}(x)=2^{T_j(x)}$. This part of the theorem permits zero and imposes no bound on the heights of the elements.

## The specialization

Fix $\varepsilon>0$. Choose an integer $k\ge 1$ with $\delta=1/(k+1)<\varepsilon$. Set

$$
C=T_9\!\left(16\cdot 10^9(k+1)^2+2\right),
\qquad N_0=\left\lceil C^{1/(\varepsilon-\delta)}\right\rceil .
$$

Let $A\subset\mathbb Z$ be finite with $N=|A|\ge N_0$. Map $A$ into $F=\mathbb Q$ by the usual inclusion and call its image $B$. The inclusion preserves addition and multiplication and is injective. Hence $|B|=N$, $|S_2(B)|=|A+A|$ and $|P_2(B)|=|A\cdot A|$.

As $[\mathbb Q:\mathbb Q]=1$, take $h=2$ and $d=1$ in the theorem. Since $N^{\varepsilon-\delta}\ge C$, we obtain

$$
\max\{|A+A|,|A\cdot A|\}
\ge \frac{N^{2-\delta}}{C}
= N^{2-\varepsilon}\frac{N^{\varepsilon-\delta}}{C}
\ge N^{2-\varepsilon}.
$$

The threshold depends only on $\varepsilon$. This proves the requested bound, including for sets containing negative integers or zero. The same argument before absorbing $C$ gives the version with the positive constant $c_{\varepsilon}=1/C$ for every nonempty finite set, since $N^{2-\delta}\ge N^{2-\varepsilon}$ for $N\ge 1$.
