[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# A uniform lift to five or more unit fractions

Write $f_k(m,n)$ for the number of ordered-by-size decompositions $m/n=\sum_{i=1}^k 1/x_i$ with $1\le x_1\le\cdots\le x_k$. Put $N=n/m$, $T=\max(1,nN)$. We use the [five-term estimate](two-relations.md), which builds on the companion pointwise bound and [abc1203, §§2–3](https://github.com/abc1203/lean-math-results/blob/main/erdos-148/below-3-16/WRITEUP.md).

**Corollary.** For each fixed $k\ge5$,
$$
 f_k(m,n)\ll_{k,\varepsilon}
 n^\varepsilon(n^2/m)^{(31/24)2^{k-5}}.
$$
Moreover, there is a constant $C_\varepsilon$ independent of $k,m,n$ such that simultaneously for every $k\ge5$,
$$
 f_k(m,n)\le
 \left(C_\varepsilon\max(1,n^2/m)\right)^{(31/24+\varepsilon)2^{k-5}}.
 \tag{1}
$$
Compare [Elsholtz and Planitzer, Theorem 2](https://arxiv.org/abs/2012.05984), which gives an exponent $(8/5)2^{k-5}$ and a power of $k$ inside the base. A five-term bound with exponent $4/3$ and the exponent doubling are already in [abc1203, §§3–4](https://github.com/abc1203/lean-math-results/blob/main/erdos-148/below-3-16/WRITEUP.md). For $m=n=1$, the doubly exponential order of growth is already known, including for distinct denominators as discussed in [Bloom and van Doorn](https://arxiv.org/abs/2611.33241). The point of (1) is the uniform dependence on a general target fraction.

**Proof.** For $k=5$ use the five-term estimate. For fixed $k\ge6$ the first term satisfies $N<x=x_1\le kN$. The remaining target is $j/(nx)$ for $j=mx-n\ge1$. As $x$ varies the values of $j$ are distinct, and
$$
 \sum_x j^{-a}\le\zeta(31/24)\quad(a\ge31/24).
$$
This gives the claim inductively since $(nx)^2/j\le k^2(nN)^2/j$. In each step take $\varepsilon/2$ in the input estimate because $nx\ll_k n^2$.

For the uniform estimate set $a_k=(31/24+\varepsilon)2^{k-5}$ and use induction from $k=5$. The base case follows from $n\le5T$ whenever a five-term solution exists. Write $C=C_\varepsilon\ge1$, to be chosen large enough. Suppose $k\ge6$.

For each solution choose the first index $i$ with $x_i\le8i^2N$. This index exists because otherwise the full sum would be at most $\zeta(2)/(8N)<1/N$. When $i=1$, the remaining target has parameter
$$
 T'\le\max(1,64T^2/(mx_1-n)).
$$
With $a=a_{k-1}$ the number of such solutions is at most
$$
 C^a(8T+64^a\zeta(31/24)T^{2a})\le \tfrac12(CT)^{2a}
$$
for $C$ sufficiently large.

Now let $i\ge2$. The terms before $i$ sum to less than $1/(4N)$, and $x_i\ge x_{i-1}>8(i-1)^2 N$. Consequently the first $i$ terms together sum to less than $1/(2N)$. Also $k-i+1>6(i-1)^2$ since the terms from $i$ onward must supply more than $3/(4N)$. In particular $k-i\ge6$.

All first $i$ denominators are at most $8i^2N$. With $D_i=(8i^2)^i$ there are at most $D_i T^i$ choices for this initial block. The remaining target can be written with denominator $n'=n x_1\cdots x_i$ and its reciprocal is less than $2N$, so
$$
 T'\le2 D_i T^{i+1}.
$$
For $a=a_{k-i}\ge2$ the total count in this case is bounded by
$$
 D_i T^i(2C D_i T^{i+1})^a
 \le 2^{-i}(CT)^{2^i a}.
$$
Indeed $i+(i+1)a\le2^i a$ and we may choose $C$ satisfying $C^{2^i-1}\ge2^{i+1}D_i^2$ for all $i\ge2$, since $i\log(2i)/2^i$ is bounded. Summing over $i$ proves (1). $\square$

## Large numbers of terms

The prefix argument of [abc1203, §4](https://github.com/abc1203/lean-math-results/blob/main/erdos-148/below-3-16/WRITEUP.md) also works uniformly for general targets. Define positive real numbers
$$
 a_1=\frac{n+1}{m},\quad u_1=na_1,\qquad
 a_{i+1}=u_i+1,\quad u_{i+1}=u_i(u_i+1)\quad(i\ge1),
 \qquad c(m,n)=\lim_{i\to\infty}u_i^{1/2^{i+1}}.
$$
The logarithms divided by $2^{i+1}$ increase, with successive increments bounded by $2^{-i-2}\log(1+1/u_1)$. Also $u_i$ tends to infinity, so $1<c(m,n)<\infty$.

**Corollary.** Uniformly for positive integers $m,n$,
$$
 2^{-k}\log(1+f_k(m,n))
 \le (31/192+o(1))\log c(m,n)+o(1)
 \qquad (k\to\infty).
 \tag{2}
$$
For $m=n=1$ the constant $c(1,1)$ is Vardi's constant, about $1.26408$, and (2) gives $31/192$ in place of $1/6$ in the asymptotic bound of the cited write-up. This also applies to the distinct-denominator count in [Erdős Problem 148](https://www.erdosproblems.com/148).

**Proof.** We first adapt [Soundararajan's proof of the Curtiss inequality](https://arxiv.org/abs/math/0502247) to the above real sequence. Directly
$$
 m/n-\sum_{i=1}^s1/a_i=1/u_s,\qquad u_s=n\prod_{i=1}^s a_i.
$$
For any $1\le x_1\le\cdots\le x_s$ integral with reciprocal sum below $m/n$, the deficit is at least $1/u_s$. To see this inductively, the deficit is first at least $1/(n\prod x_i)$ by integrality. Thus take $\prod x_i\ge\prod a_i$ and choose the largest $\ell$ for which $\prod_{i=\ell}^s x_i\ge\prod_{i=\ell}^s a_i$. Every partial sum of $\log(x_i/a_i)$ starting at $\ell$ is nonnegative. By summation by parts with the nonincreasing weights $1/x_i$,
$$
 \sum_{i=\ell}^s(1/a_i-1/x_i)
 \ge\sum_{i=\ell}^s\frac{\log(x_i/a_i)}{x_i}\ge0 .
$$
The preceding terms have reciprocal sum at most $\sum_{i<\ell}1/a_i$ by induction, including the empty prefix. This proves the deficit bound.

Now fix $r\ge5$ and put $s=k-r\ge1$. In a $k$-term solution, $x_1\le k n/m\le k a_1$, and $x_{i+1}\le k u_i\le k a_{i+1}$ by the deficit estimate. Thus there are at most $W=k^s u_s$ possible initial blocks of length $s$, and each leaves a positive rational target with denominator at most $W$. Apply the fixed-$r$ estimate with $\varepsilon=1$ to the remaining terms, giving
$$
 1+f_k(m,n)\ll_r W^{2+(31/12)2^{r-5}}
$$
whenever a solution exists. Use $\log W\le k\log k+2^{s+1}\log c(m,n)$ and divide the logarithmic inequality by $2^k$. For every fixed $r$ the coefficient of $\log c(m,n)$ is $31/192+2^{2-r}$ with an additive $o_r(1)$ uniform in $m,n$. Letting $r$ tend to infinity proves (2). $\square$
