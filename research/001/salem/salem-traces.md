# An obstruction from bounded weighted traces

[Technical notebook](../notes.md)

Here is an elementary qualitative gap for Salem polynomials with an auxiliary integrality condition. No priority claim is made. It does not need a quantitative idempotent theorem.

## Proposition

Fix $K>0$. There is $c_K>1$ with the following property. Suppose $\lambda>1$, $a\ne0,b\in\mathbb R$, and $\nu$ is a complex measure on the unit circle satisfying
$$
 |a|+|b|+\|\nu\|_{\rm TV}\le K,\qquad
 u(n)=a\lambda^n+b\lambda^{-n}+\int z^n\,d\nu(z)\in\mathbb Z\quad(n=0,1,\ldots).
$$
Then $\lambda\ge c_K$.

The number and locations of the frequencies in $\nu$ are unrestricted. One may also allow a component of the form $\int_{|z|\le1} z^n\,d\nu(z)$ in place of the circle integral, by replacing an interior point with its Poisson probability measure on the circle. Equivalently, absorb $b\lambda^{-n}$ into $\nu$ since all the exponents considered are nonnegative.

## Elementary fact about integer Fourier coefficients

Suppose a finite complex measure $\rho$ on the circle has $\widehat\rho(j)=\int z^j\,d\rho(z)\in\mathbb Z$ for each $j\in\mathbb Z$. Then $\rho(\{1\})$ is rational.

Write $v_j$ for the Fourier coefficients of the atomic part, and $w_j$ for those of the remaining atomless part $\sigma$. The sequence $v$ is a uniformly convergent sum of exponentials because the atomic masses are absolutely summable. We have
$$
 \frac1N\sum_{j=0}^{N-1}|w_j|^2
 =\iint \frac1N\sum_{j=0}^{N-1}(z\bar t)^j\,d\sigma(z)\,d\bar\sigma(t)\longrightarrow0
$$
by dominated convergence since $|\sigma|\times|\sigma|$ gives the diagonal mass zero.

For every $\varepsilon>0$, the translates of $v$ admit a finite $\varepsilon$-net in sup norm consisting of translates. Indeed one can first approximate $v$ uniformly by a finite sum of exponentials, whose translates have compact closure by compactness of the torus of phases. If the shifts of the net are $r_1,\ldots,r_\ell$, then for every integer $n$, at least one of the integers $n-r_i$ is an $\varepsilon$-almost period of $v$. In particular such almost periods have bounded gaps. If some $v_j$ has positive distance from $\mathbb Z$, translating $j$ by sufficiently accurate almost periods yields a set of bounded gaps on which $|w|$ is bounded away from zero, a contradiction. Thus all $v_j$ are integers. An almost period of accuracy $1/2$ is then an actual period, and there is a positive one. The mean of $v$ is rational as the average of one period. The geometric-sum formula or dominated convergence identifies that mean with the atomic mass at 1.

## Proof of the proposition

Assume a sequence $\lambda_i\to1^+$ violated the assertion. Change signs to give $a_i>0$, and absorb $b_i\lambda_i^{-n}$ into $\nu_i$ as above. Pass to a subsequence so that $|\nu_i|$ converges weakly to a positive measure $\eta$ of mass at most $K$. Choose shrinking closed arcs $E_i$ about 1 with $|\nu_i|(E_i)\to\eta(\{1\})$. For example take a nested sequence of arcs with boundaries of zero $\eta$-mass and pass through it sufficiently slowly. The restricted measures $|\nu_i|\mathbf1_{E_i}$ then converge to $\eta(\{1\})\delta_1$. Consequently $|\nu_i|\mathbf1_{E_i^c}$ tend weakly to $\eta-\eta(\{1\})\delta_1$, which has no atom at 1.

Set
$$
 L_i(n)=\int_{E_i}z^n\,d\nu_i(z),\qquad S_i(n)=a_i\lambda_i^n+\Re L_i(n).
$$
The bound $|L_i(n+1)-L_i(n)|\le K\sup_{E_i}|z-1|=o(1)$ holds uniformly in $n$. Fix any irrational $c>3K+1$ and take $n_i$ to be the first $n\ge0$ with $S_i(n)\ge c$. This exists since $a_i>0$, and $n_i\to\infty$ because $a_i\le K$, $\lambda_i\to1$, and $|L_i|\le K$. We have $a_i\lambda_i^{n_i-1}\le c+K$ by minimality, so the crossing step is at most $(\lambda_i-1)(c+K)+o(1)=o(1)$. Therefore $S_i(n_i+j)\to c$ for each fixed $j\in\mathbb Z$.

By taking a subsequence the modulated measures $z^{n_i}\mathbf1_{E_i^c}\nu_i$ converge weakly to $\mu$. Their variation measures are the restricted measures above, so $\mu$ has no atom at 1. For each fixed $j$, eventually $n_i+j\ge0$, and the integers $u_i(n_i+j)$ tend to $c+\Re\int z^j\,d\mu(z)$. This limit is an integer. Replacing $\mu$ by the average of $\mu$ and the pushforward of $\bar\mu$ under $z\mapsto\bar z$ keeps the mass at 1 zero and replaces its Fourier coefficients by their real parts. Adding $c\delta_1$ now gives a measure with integer Fourier coefficients and irrational mass at 1. This contradicts the preceding fact.
