[Technical notebook](../notes.md) · [Session report](../README.md)

# Integer dilations and an exact finite certificate

Write $\mathbb T=\mathbb R/\mathbb Z$ and $B_D=\{x\in\mathbb T^n:\min_i\|x_i\|\le D\}$. A runner trajectory with distinct positive integer speeds $v_i$ is contained in $B_D$ if and only if $B_D$ supports a probability $\mu$ invariant under $x\mapsto d x$ for every positive integer $d$, for which all $x_i$ and $x_i\pm x_j$ ($i\ne j$) are uniform.

For the forward direction, take the law of $t v$ with $t$ uniform. For the reverse direction, write $L_x=\{k\in\mathbb Z^n:k\cdot x=0\pmod 1\}$. For any $k$, the pushforward of $\mu$ under $k$ has a common Fourier coefficient $c_k$ at every nonzero frequency by dilation invariance and reality. This pushforward is $c_k\delta_0+(1-c_k)\,dt$ by uniqueness of Fourier coefficients, so $c_k\in[0,1]$. Thus $k\cdot x$ is almost surely either irrational or zero. Intersecting countably many full-measure events, take $x$ with this property simultaneously for all $k$, all $d x\in B_D$, and no $e_i$ or $e_i\pm e_j$ in $L_x$. The subgroup $L_x$ is saturated, meaning $d k\in L_x$ implies $k\in L_x$ for every positive integer $d$.

The closed subgroup $H_x=\overline{\{d x:d=1,2,\ldots\}}$ is the annihilator of $L_x$. Indeed the uniform empirical measures on the first $N$ positive multiples converge on each character to $1_{k\in L_x}$ by a geometric sum, hence converge weakly to the uniform probability on that annihilator by trigonometric approximation. The annihilator is a connected torus by saturation, as seen by extending a basis of $L_x$ to a unimodular basis using Smith normal form. It lies in $B_D$ by closedness. The integer vectors orthogonal to $L_x$ span its real orthogonal complement. Avoiding the finitely many proper hyperplanes $v_i=0$ and $v_i=\pm v_j$, one gets an integer vector $v$ with $tv\in H_x$ for all $t$. Individual sign changes preserve $B_D$, so one can take positive speeds.

In particular the law $\mu$ itself is a mixture of uniform probabilities on connected tori. For every $k$, the mixture obtained by sampling $x\sim\mu$ and taking the uniform law on $H_x$ has coefficient $\mathbb P(k\in L_x)=c_k$.

## Dual

Let $q=n+1$ or $q=n+2$. The assertion for these $n,q$ is equivalent to the following requirement for every $0<D<1/q$. There is an even real trigonometric polynomial

$$
 F(x)=1+\sum_{k} a_k\cos(2\pi k\cdot x)

$$

using one choice of sign per pair $\pm k\ne0$, strictly negative everywhere on $B_D$, with

$$

 \sum_{d\ge1}a_{d k}=0
$$

for every primitive $k$ except $e_i$ and $e_i\pm e_j$ up to sign. It also suffices to allow the displayed sums to be nonnegative.

Indeed, every allowed trajectory has integral of $F$ at least one, since a whole ray contributes its ray sum or zero. Conversely, if no trajectory is contained in $B_D$, no probability on it satisfies all the dilation and marginal constraints. It suffices to test the cosine constraints since symmetrizing $x\mapsto -x$ preserves $B_D$ and annihilates all sines. These are integrals equal to zero of the functions $\cos(2\pi d k\cdot x)-\cos(2\pi k\cdot x)$ together with all positive multiples of the exceptional cosine directions. By compactness of the probabilities on $B_D$ a finite subfamily is already infeasible. The vectors of integrals of this subfamily form a compact convex set missing zero. Strict separation and rescaling give a linear combination of those functions less than $-1$ throughout $B_D$. Add one to get $F$. Compactness of each trajectory converts absence of a cover for every $D<1/q$ to the weak inequality at $1/q$.

This criterion eliminates the spurious finite-group laws in the positivity-only approach. Finding these polynomials uniformly in $n,D$ remains equivalent to the runner problem.
