# A test of the relaxed arithmetic-subsequence inequalities

[Technical notebook](../notes.md)

This note asks how much the [decimated energies](../decimation.md) and [boundary moment estimates](../bounds/truncated.md) alone force. The examples below are trigonometric polynomials, with **no assertion** that they arise as logarithms of integer polynomials. They show that these inequalities, even together, allow total variance of order $1/h$ at arbitrarily small $h$.

Let $h\to0^+$, $K=\lceil1/h\rceil$, $M=K^8$, $\lambda=\sqrt2$, $e(t)=\exp(2\pi i t)$, and put
$$
  G_n=\sqrt{\frac{2}{hM}}\cos(2\pi\lambda n^2)
      \quad(1\le n\le M),\qquad G_n=0\quad(n>M),
 \qquad
 g(t)=\Re\sum_{n=1}^M G_n e(nt).
$$
Thus $G_n=2\widehat g(n)$ for $n>0$. Uniformly for **all** complex weights $w_1,\ldots,w_K$,
$$
 \sum_{n\ge1}\left|\sum_{a=1}^K w_a G_{an}\right|^2
  = \frac{1+o(1)}{h}\sum_{a=1}^K\frac{|w_a|^2}{a}.
 \tag{1}
$$
In particular $\|g\|_2^2\sim1/(2h)$, whereas simultaneously for $1\le k\le K$,
$$
 \sum_{n\ge1}\left|\sum_{d\mid k}\frac{\mu(d)}d G_{kn/d}\right|^2
 = \frac{1+o(1)}{kh}\prod_{p\mid k}(1+1/p).
$$
This matches or exceeds the required lower bound up to absolute constants. Moreover $\|g\|_1\gg h^{-1/2}$ and $\int |g|\min(1,h|g|)\gg1$. These estimates also hold for the real part after multiplying the analytic series by any unit complex scalar.

## 1. Orthogonality on the arithmetic subsequences

Write $\|x\|_{\mathbb R/\mathbb Z}$ for distance to the nearest integer. For each integer $m\ne0$,
$\|2\lambda m\|_{\mathbb R/\mathbb Z}\gg 1/|m|$, by comparing $8m^2$ with the square of the nearest integer to $2\lambda m$. Thus for an integer $c\ne0$, the points $2\lambda c j\bmod1$, $0\le j\le N$, have mutual separation $\gg 1/(|c|N)$. Sorting the distances to zero of the nonzero points gives an $l$-th distance $\gg l/(|c|N)$. By squaring the sum, grouping pairs by their difference and summing the resulting geometric series, we get
$$
 \left|\sum_{n=1}^N e(c\lambda n^2)\right|^2
 \le N+C\sum_{j=1}^{N-1}\|2\lambda c j\|_{\mathbb R/\mathbb Z}^{-1}
 \ll |c|N\log(2N).
$$
Expand $2\cos u\cos v=\cos(u-v)+\cos(u+v)$ in $h\sum_n G_{an}G_{bn}$. The constant contribution is $\mathbf 1_{a=b}/a+O(1/M)$. The others have $0<|c|\le2K^2$, so every entry differs from $\mathbf 1_{a=b}/a$ by $O(K\sqrt{\log(2M)/M})$. Since
$$
 (\sum_a |w_a|)^2\le K^2\sum_a |w_a|^2/a ,
$$
the relative error of the quadratic form is $O(K^3\sqrt{\log(2M)/M})=o(1)$. This proves (1).

## 2. First and truncated moments

For either $\sigma=\pm1$, put $F_\sigma(t)=\sum_{n=1}^M e(\sigma\lambda n^2+nt)$. Parseval applied to $|F_\sigma|^2$ gives
$$
 \|F_\sigma\|_4^4
 \le M^2+C\sum_{j=1}^{M-1}\|2\lambda j\|_{\mathbb R/\mathbb Z}^{-2}
 \ll M^2
$$
by the same geometric sums and the sorted-distance bound. Consequently $\|g\|_4\ll h^{-1/2}$. Hölder gives $\|g\|_1\ge\|g\|_2^3/\|g\|_4^2\gg h^{-1/2}$. The contribution of $|g|>1/h$ to $\int g^2$ is at most $h^2\|g\|_4^4=O(1)$, so the remaining range gives a positive absolute lower bound for $\int |g|\min(1,h|g|)$. The same proof works after a constant phase rotation, as both the second-norm identity and the fourth-norm estimate are unchanged. The polynomial and Euler integrality hypotheses remain essential additional information.
