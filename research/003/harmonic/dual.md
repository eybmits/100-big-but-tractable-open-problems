[Technical notebook](../notes.md) · [Session report](../README.md)

# A test of Fourier positivity

Let $U=(v_1 t,\ldots,v_n t)\pmod1$ for uniform $t$, and let $\mu$ be its distribution. Every coordinate and every pairwise sum or difference is uniform because the speeds are positive and distinct. All Fourier coefficients of $\mu$ are nonnegative, since $\widehat\mu(k)=1_{k\cdot v=0}$. These two properties leave room for distributions that fail the required bound. This limits one simple use of Fourier positivity, independently of any special shape of the test polynomial.

In fact there is an absolutely continuous law $\nu$ on the five-torus satisfying these two properties, with $\min_i\|X_i\|\le 2/13<1/6$ almost surely. Therefore a real trigonometric polynomial with strictly positive mean and nonnegative real parts of Fourier coefficients away from the axes $k e_i$ and diagonals $k(e_i\pm e_j)$ cannot be nonpositive on $\{\min_i\|X_i\|\le 2/13\}$. Integrating such a polynomial against $\nu$ would give a positive and a nonpositive expectation.

### Exact example

Choose a five-digit word from this list, with the displayed multiplicities. Read it as an ordered vector, randomly permute it and independently give each entry a fair random sign. Write $A$ for the resulting vector mod 13.

| Word | Multiplicity | Word | Multiplicity | Word | Multiplicity |
| --- | ---: | --- | ---: | --- | ---: |
| 00000 | 1 | 12224 | 1 | 13356 | 2 |
| 02235 | 1 | 12235 | 1 | 13445 | 2 |
| 02236 | 1 | 12256 | 1 | 13456 | 1 |
| 02334 | 1 | 12345 | 5 | 14456 | 2 |
| 02366 | 2 | 12356 | 1 | 14566 | 4 |

For the finite law, every $A_i$ and $A_i\pm A_j$ is uniform mod 13. Apart from the zero coefficient and these 12 symmetry classes, all 449 Fourier classes have coefficients greater than $69458671/52000000000-10^{-10}$. The check uses only integer histograms and rational lower bounds for cosine. For $k=(k',b)$ and word $a$, recursively form the counts

$$
H_{k,a}(r)=\sum_{j=1}^{|a|}\left(H_{k',a\setminus j}(r+b a_j)+H_{k',a\setminus j}(r-b a_j)\right),
$$

where $a\setminus j$ deletes the $j$-th position, residues are mod 13, and $H_{\emptyset,\emptyset}(r)=1_{r=0}$. Sum with the word multiplicities. The total is $26\cdot 5!\cdot 2^5$ for each $k$. It suffices to check $0\le k_1\le\cdots\le k_5\le6$. For axis and diagonal frequencies all 13 histogram entries coincide. For each of the 449 remaining nonconstant classes, multiply by rational lower bounds for $\cos(2\pi r/13)$ and divide the sum by the total. The code uses $x=2(3.141593)\min(r,13-r)/13<\pi$ and rounds the alternating Taylor sum through $-x^{22}/22!$ down to eight decimal places. Cosine is decreasing on $[0,\pi]$, and the alternating tail beginning at the next term is positive.

Take $X_i=A_i/13+D_i-E_i$ mod 1 with all $D_i,E_i$ independent uniform on $[0,1/13]$, independent of $A$. Convolution multiplies each Fourier coefficient by $\prod_i\operatorname{sinc}^2(\pi k_i/13)\ge0$. Coordinates and pairwise sums and differences are uniform, since every nonzero frequency vanishes either in the finite law or via a sinc factor. Every word has a digit at most 1, so $\min_i\|X_i\|\le 2/13$.

This example tests the relaxation only. Genuine trajectories have extra constraints such as $\widehat\mu(d k)=\widehat\mu(k)$ for each nonzero integer $d$, which fails for $\nu$. For comparison, [Beck and Everett](https://arxiv.org/pdf/2609.06259) use short relations in Fourier lower bounds.

### Reproduction

The standard-library verification is independent of the numerical optimizer. Run this from this directory.

```sh
python3 -B verify.py q13small.json
```
