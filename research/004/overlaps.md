[Main notebook](notes.md) · [Session report](README.md) · [PDF](report.pdf)

# A triangular weight calculation and its obstruction

*Working argument for #004. No independent proof review or claim of priority.*

Assume a positive gap $c$, with dual gap $d$ as in [the sparsity argument](sparsity.md). Put $T(x)=(1-|x|)_+$, $A,B_1\ge2$, $B_j=R^{j-1}B_1$, $R\ge2$, $0<8\rho R<c$, $L_j=\rho A B_j$, and use periodic bumps in the final two factors

$$
F_j(x)=\sum_{n\in\mathbb Z} T(n/L_j) T(A\|x-n\alpha\|)T(B_j\|n\beta\|).
$$

Each $F_j(0)=1$, and its Fourier coefficients are nonnegative by the squared-sinc formula and Poisson summation. They give a probability law on integers. For $k$ consecutive independent draws, starting at index 1 after relabeling, write $S$ for their sum, $L=L_1,\ B=B_k$. Neighboring bumps that overlap must use the same $n$, since otherwise their difference gives product at most $8\rho R<c$. Thus the product of the $F_j$ is the same sum with weights $\phi(n/L),\psi(A\|x-n\alpha\|),\phi(B\|n\beta\|)$, where $\phi(t)=\prod_{r=0}^{k-1} T(t/R^r)$, $\psi=T^k$.

The entropy satisfies

$$
H(S)=\log\!\left(k A\min(1,B/L)\right)+O_c(1).
$$

Indeed the law is the projection onto $a$ of the nonnegative weights

$$
\frac{L}{AB}\widehat\psi(a/A)\widehat\phi(b/B)\widehat\phi\big(L(p-a\alpha-b\beta)\big),\qquad a,b,p\in\mathbb Z .
$$

Here $\widehat\phi(t)\ll(1+t^2)^{-1}$, $\widehat\psi(t)\ll k^{-1}(1+t^2/k^2)^{-1}$, by integrals and total variation of the derivatives. On $[0,1]$ each function is decreasing convex, with initial absolute slope at most 2 and $k$ respectively. For $|a|\le U, |b|\le V$, $U,V\ge1$, the real errors $p-a\alpha-b\beta$ are separated by $\gg_c 1/(UV)$, or by $\gg_c 1/V$ for fixed $a$. Hence each mass at $a$ is

$$
\ll_c \frac{1+L/B}{kA}\left(1+\frac{a^2}{(kA)^2}\right)^{-1}.
$$

This proves the lower entropy bound and, by dyadic summation in $a$, the upper bound when $B\ge L$. When $B<L$, put $M=kAB/L\ge1$. Dyadic shells of the three scaled absolute coordinates $(|a|/(kA),|b|/B,L|p-a\alpha-b\beta|)$, indexed by nonnegative $(r,s,t)$ with shell 0 up to 1, contain $O_c(M2^{r+s+t})$ points and mass $O_c(2^{-r-s-t})$. The entropy of the shell indices is bounded and the entropy within them averages at most $\log M+O_c(1)$. Projection cannot increase entropy.

Leading dimensions alone permit a characteristic-zero model. Assign $(i,j)$ the rational function $X^{-i}(1-X)^{-j}$ over $\mathbb Q$. On an edge-connected finite subset of nonnegative indices these span dimension $1+\max i+\max j-\min(i+j)$. Clear the common denominator and add vertices in connected order. Each step that raises the degree bound by one adds a new leading degree or a polynomial not divisible by the newly introduced factor. Taking principal parts through degree zero at $X=0$ cuts this dimension down to its minimum with $1+\max i$. Thus the linear growth and saturation in leading order do not themselves contradict the Pascal relation. A genuine Pascal recurrence among simultaneous lattice choices across all squares would require a compatibility argument absent from the independent-sum calculation.
