[Technical notebook](notes.md) · [Session report](README.md)

# From real to integer speeds

Suppose the integer statement with denominator $m+c$ holds for every $m\le n$, with either $c=1$ or $c=2$. Translate speeds by the speed of the runner of interest, take absolute values and discard repetitions. This leaves $s\le n$ distinct positive real numbers. Write them $u_i=b_i\cdot\alpha$ with $b_i\in\mathbb Z^d$ and the entries of $\alpha$ rationally independent, clearing denominators in a rational basis of the speeds. The rows span $\mathbb R^d$. For $d=1$, rescale time and use the integer assertion directly.

For $d\ge 2$, choose a linear functional $h$ such that the numbers $r_i=h(b_i)/u_i$ are not all equal. Choose $i,j$ with the least and greatest ratios. No $b_k$ is parallel to $b_i-b_j$. Indeed, the ratio $(r_i u_i-r_j u_j)/(u_i-u_j)$ lies strictly outside $[r_i,r_j]$, since both $u_i,u_j>0$. Consequently the rational hyperplane $(b_i-b_j)^\perp$ contains an integer point $w$ with every $b_k\cdot w$ nonzero. A finite union of proper linear subspaces cannot exhaust the rational points of the hyperplane, and we may clear denominators.

The integers $|b_k\cdot w|$ take at most $s-1$ distinct values. By the integer hypothesis, some $x=\tau w$ modulo $\mathbb Z^d$ has $\|b_k\cdot x\|\ge 1/(s-1+c)>1/(n+c)$ simultaneously. The strict inequality gives a nonempty open set of such points at threshold $1/(n+c)$. Kronecker's theorem for the flow $t\alpha$ with $t>0$ supplies the required time. Density alone would not have sufficed at an isolated equality.

This is a form of the standard inductive reduction. Compare [Giri and Kravitz](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/structure-of-lonely-runner-spectra/6C8CF8635B7AD8470B1A0104914BA041) and [Malikiosis, Santos and Schymura](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/linearly-exponential-checking-is-enough-for-the-lonely-runner-conjecture-and-some-of-its-variants/A51A991DE89B8C9C2E2FF13FBD4501DA).
