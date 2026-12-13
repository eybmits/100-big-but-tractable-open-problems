[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# Seven choices at each prime divisor

Write $f(n)$ for the number of unordered triples of positive unit fractions summing to $4/n$, and $\omega(n)$ for the number of distinct prime factors. The construction below gives

$$
\limsup_{n\to\infty}\frac{\log f(n)\log\log n}{\log n}\ \ge\ \log 7
$$

along soluble $n$. In addition, for each fixed $\lambda\ge1$ and $\epsilon>0$ there is $c_{\lambda,\epsilon}>0$ such that for large $X$,

$$
f(n)\ \ge\ c_{\lambda,\epsilon}\,7^{\omega(n)}(\log X)^3
\qquad (n\le X)
$$

outside a set of $\lambda^{\omega(n)}$-weight at most $\epsilon$ times the total weight. Consequently, for every fixed real $s>0$,

$$
\sum_{n\le X}f(n)^s\ \gg_s\ X(\log X)^{3s+7^s-1}.
$$

In particular the first moment is $\gg X(\log X)^9$, and for each fixed $\delta>0$ almost every integer satisfies $f(n)\ge(\log n)^{3+\log7-\delta}$. The latter follows from the case $\lambda=1$, the normal order of $\omega$, and the arbitrariness of $\epsilon$.

For comparison, [Elsholtz–Planitzer, Theorem 3](https://arxiv.org/pdf/1805.02945#page=3) has $\log6$ for both the extremal and density-one exponents. [Elsholtz–Tao, Remark 1.3](https://arxiv.org/pdf/1107.1010#page=5) records Heath-Brown's first-moment lower bound $X(\log X)^6$. These comparisons do not establish priority. This concerns composite-inclusive counts and does not settle the pointwise conjecture.

## 1. The coding identity

Let $n=2^j R m$, where $R$ is odd and squarefree, $m$ is odd, and $(R,m)=1$. Independently assign each prime $r\mid R$ to a proper subset of the positions $\{1,2,3\}$. The empty subset is allowed. Form $\alpha,\beta,\gamma\mid R$ as the products of primes assigned to positions $1,2,3$, respectively. Then $G=(\beta,\gamma)$ is coprime to $\alpha$, and $b=\beta/G$, $e=\gamma/G$ are coprime.

For positive integers $a,c,h$ with $(ach,R)=1$, suppose that

$$
d=\frac{\alpha m+Gh}{4ac},\qquad v=\frac{bma+ec}{h}
$$

are positive integers with $(v,R)=1$. Then $4acdv=\alpha mv+\beta ma+\gamma c$ gives the ordered denominators

$$
x=\frac{2^jR}{\alpha}acd,\qquad
y=\frac{2^jR}{\beta}cdv,\qquad
z=\frac{2^jRm}{\gamma}adv.
$$

At every $r\mid R$ their three valuations equal $\operatorname{ord}_r d$ plus the three indicators of **nonassignment**. At least one indicator is one. The positions of valuation strictly below the maximum therefore recover exactly the assigned subset. No restriction on $(d,R)$ is needed. Given $n,j,R,m$ and the pattern, $x$ determines $h$ via $4\alpha x/(2^jR)=\alpha m+Gh$. Passing from ordered to unordered triples costs at most six.

## 2. Extremal lower bound

Let $R$ be the product of primes in $(Y,2Y]$ and set $j=0$, $a=c=h=1$. For any assignment take $1\le m\le Y^2$ in the odd class $\alpha m\equiv-G\bmod4$, and require $(m(bm+e),R)=1$. At each $r\mid R$ at most two classes are excluded, since $b$ and $e$ are coprime. Their total loss is $O(Y^2\sum_{r\mid R}1/r+\omega(R))=o(Y^2)$ by the prime number theorem. Thus each assignment works for $\gg Y^2$ choices of $m$. Some one $m$ works for $\gg7^{\omega(R)}$ assignments. Since $\log(Rm)\sim Y$ and $\omega(R)\sim Y/\log Y$, the extremal claim follows. One may require $m$ to be squarefree as well by excluding odd prime squares. Their loss within the chosen class is at most $(Y^2/4)\sum_{j\ge3} j^{-2}+O(Y)$.

## 3. Uniform statement for a fixed pattern

Fix $B>0$, $0<\kappa<1$, and an integer $k$ with $3k>B+8$. Use the scales of moments.md with $t=\log Z=(\log X)/(8k)$, $U=Z^{1/20}$, $V=Z^{1/16}$ and $Q=Z^{1/100}$. Fix any odd squarefree $R\le Q$ and assignment. As $m$ varies use $U<a,c\le V$, $(a,c)=1$, $L=4ac$, $1\le q\le Q$, $(q,L)=1$, $(Lq,R)=1$, and $h=\ell q$ for a prime $Z^{9/10}<\ell\le Z$. Discard the same bad $L$ as in §2 of moments.md. In place of the old small-residue indicator take

$$
B_{\ell,a,c,q}(m)=
{\bf1}_{q\mid bma+ec}\,
{\bf1}_{L\mid\alpha m+G\ell q}\,
{\bf1}_{(bma+ec,R)=1}.
$$

Use the weight $\varphi(L)/L$. The success sum $S$ also requires $\ell\mid bma+ec$, while the conditional mean $M$ replaces this last indicator by $1/\ell$.

Conditioning modulo all $LqR$ leaves independent uniform $\ell$-coordinates. Each test has probability $1/\ell$ since $\ell\nmid ba$. Two hits at the same $\ell$ force $ac'=a'c$ by cross-multiplication, since $\ell\nmid be$ and $V^2<\ell$. The reduced pairs agree, then $(G\ell,L)=1$ and $Q<L$ force the same $q$. Thus each $\ell$ contributes at most one, and §1 gives distinct ordered solutions from different hit primes, as $q<\ell$. Each small indicator is a union of at most $R$ classes modulo $LqR$, since $\alpha$ is a unit modulo $L$ and $ba$ a unit modulo $q$. The coefficient norm in the expansion of $S-M$ is at most $2R Z V^2Q\le Z^2$.

Uniformly in all $m$, $M(m)\ll t^3$ since $e$ is a unit modulo $q$, so the single-progression upper bound from §3 of moments.md applies. We claim

$$
M(m)\gg_\kappa t^3\quad
(1\le m\le X,\ m\text{ odd},\ (m,R)=1,\ \varphi(mR)/(mR)\ge\kappa).
$$

For the lower bound use only $q$ coprime to $2mR$ with $\varphi(q)/q\ge1/4$. The reciprocal sum of the $q$ coprime to $2mR$ is at least $\varphi(2mR)/(2mR)$ times the full harmonic sum, since each prime removal costs at most its reciprocal times the remaining mass before removal. The same deficit argument as in moments.md, restricted to this coprime set, retains at least a third of its mass after totient trimming. Thus the retained reciprocal sum is $\gg\kappa t$.

For each such $q$, count pairs in complete boxes $(A,2A]\times(C,2C]$ with $(ac,mRq)=1$, $(a,c)=1$, $q\mid bma+ec$ and $(bma+ec,R)=1$. The congruence modulo $L$ then gives a reduced class for $\ell$. Put $T=mRq$. After Möbius inversion on $s\mid(a,c)$ with $s\le2\min(A,C)$ and $(s,T)=1$, the number of choices of $a/s$ coprime to $T$ is

$$
\frac A s\frac{\varphi(T)}T+O(\tau(T)).
$$

For each choice, $c/s$ occupies one reduced class modulo $q$. At primes dividing $m$ exclude the zero class and at $r\mid R$ exclude the zero class and possibly one additional class to keep $v$ a unit. The additional class is needed exactly if $r\nmid be$. Hence by inclusion-exclusion and CRT the number of choices of $c/s$ is

$$
\frac C{sq}\,W + O(3^{\omega(mR)}),
\quad W=\frac{\varphi(m)}m
\prod_{r\mid R}\left(1-\frac{1+{\bf1}_{r\nmid be}}r\right)\ge\kappa^3,
$$

since $1-2/r\ge(1-1/r)^3$ for odd primes. The count of pairs equals

$$
\frac{AC}{q}\frac{\varphi(T)}T W
\prod_{p\nmid T}(1-p^{-2})
+O\big((A+C)X^{o(1)}\big).
$$

Indeed $T\le XQ^2$, so both divisor errors and $\log(2V)$ are $X^{o(1)}$, and the series tail costs $O(A+C)$. The error is uniformly $o(AC/q)$ since $Q/U$ is a fixed negative power of $X$. The main term is $\gg\kappa^4 AC/q$. Each bad $L$ condition costs $o(AC/q)$ as in moments.md, since $c$ still lies in one progression modulo $q$ and $(L,q)=1$. Summing with weights $1/(ac)$ over boxes and $q$, then using the reciprocal-prime estimate (4) in moments.md, gives $M(m)\gg\kappa^5 t^3$.

The conditional moment and integer transfer in moments.md now give, for every $1\le H\le X$, at most

$$
O_{\kappa,k}\big(H(\log X)^{-3k}+X^{1/2}\big)
$$

failures of $S(m)\gg_{\kappa,k}(\log X)^3$ among the eligible $m\le H$. The bound is uniform in $R$ and the assignment. No prime condition on $m$ is used.

Sum this over $H=X/(2^jR)$, all $2^j\le X$, all $R\le Q$ and all $7^{\omega(R)}$ patterns. The first term contributes $O_{\kappa,k}(X(\log X)^{7-3k})$ by $\sum_{R\le Q}\mu^2(R)7^{\omega(R)}/R\le\prod_{p\le Q}(1+7/p)\ll(\log Q)^7$. The second contributes $O(X^{1/2}Q^{1+o(1)}\log X)$. Thus outside a set $E$ of $O_{\kappa,k}(X(\log X)^{-B})$ integers, every eligible factorization with $R\le Q$ gives

$$
f(n)\gg_{\kappa,k} 7^{\omega(R)}(\log X)^3.
$$

Here we use one factorization at a time, so no injectivity across different $R$ is required.

## 4. Weighted typical integers

For fixed $\lambda\ge1$ write $W_\lambda(X)=\sum_{n\le X}\lambda^{\omega(n)}$. Then $W_\lambda(X)\asymp_\lambda X(\log X)^{\lambda-1}$. Indeed expand over squarefree divisors with coefficient $(\lambda-1)^{\omega(d)}$ and use $X/(2d)\le\lfloor X/d\rfloor\le X/d$. The upper bound follows from the Euler product and Mertens' estimate. For the lower bound restrict to products of primes $\le X^\rho$ weighted by $\prod_{p\mid d}(\lambda-1)/p$. In the normalized product measure the expectation of $\log d$ is at most $(\lambda-1)\sum_{p\le X^\rho}\log p/p=O_\lambda(\rho\log X)$. For sufficiently small fixed $\rho$ at least half the mass has $d\le X$. The case $\lambda=1$ is immediate.

Under the weights $\lambda^{\omega(n)}/W_\lambda(X)$ we have $\Pr(p^a\mid n)\ll_\lambda p^{-a}$ for $a\ge1$ by summing over multiples. Choose $B>(\lambda-1)^2+1$ before $k$ in §3. Cauchy–Schwarz bounds the probability of $E$ by $\sqrt{|E|W_{\lambda^2}(X)}/W_\lambda(X)=o(1)$.

Take $R$ to be the product of odd primes $p\le X^\eta$ dividing $n$ exactly once, and $2^j$ the exact power of two dividing $n$. Write $m=n/(2^jR)$. The expectations of $\sum_{p\mid n}1/p$ and $\sum_{p^2\mid n}1$ are $O_\lambda(1)$. The expectation of $\log R$ is $O_\lambda(\eta\log X)$. By Markov's inequality, choosing $\eta>0$ sufficiently small depending on $\lambda,\epsilon,k$, except on a set of weighted probability below $\epsilon/2$ we have

$$
R\le Q,\qquad
\omega(n)-\omega(R)=O_{\lambda,\epsilon,k}(1),\qquad
\frac{\varphi(mR)}{mR}\ge\kappa
$$

for some fixed $\kappa>0$. Indeed the number of prime factors above $X^\eta$ is at most $1/\eta$, and $-\log(1-1/p)\le2/p$. The conclusion of §3 proves the weighted claim. Taking $\lambda=7^s$ and $\epsilon=1/2$ proves the moment bound.

## 5. Variants

For any fixed numerator $K\ge1$ the same argument works by replacing $4$ with $K$ and $2^j$ with the part of $n$ supported on primes dividing $2K$. Require $R,m,q$ coprime to $2K$, using the removal factor $\varphi(2K)/(2K)$ in the harmonic bound. The sum of reciprocals of all discarded smooth parts is bounded in terms of $K$, and their count up to $X$ is $O_K((1+\log X)^{\omega(2K)})$. In the extremal construction choose $m$ in the appropriate unit class modulo $K$, also odd, if $K$ is odd using CRT. The proofs and exponents are unchanged.
