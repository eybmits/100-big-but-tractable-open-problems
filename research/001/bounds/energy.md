# A discriminant argument for small cyclotomic norms

[Technical notebook](../notes.md)

This is a candidate proof for independent checking. It makes no claim to priority.

Let $\alpha$ be a nonzero algebraic integer of degree $d\ge2$ that is not a root of unity. Write $P$ for its monic minimal polynomial, $h=\log M(\alpha)>0$ for the logarithmic Mahler measure, $u$ for the number of conjugates on the unit circle, and $K=\mathbf Q(\alpha)$. For $0<\varepsilon<1$ put
$$
\mathcal E=\{n\ge1:\ \log|N_{K/\mathbf Q}\Phi_n(\alpha)|<(1-\varepsilon)\varphi(n)h\}.
$$
Here $\Phi_n$ is the $n$th cyclotomic polynomial, $\varphi$ is Euler's totient and logarithms are natural.

**Claim.** For any integer $B\ge d$ one can remove at most $u/2$ orders from $\mathcal E\cap[1,B]$ so that the remaining set $E$ satisfies
$$
\sum_{n\in E}\varphi(n)\ll \varepsilon^{-2}d\left(1+\frac{\log B}{h}\right)^2.
\tag{1}
$$
In particular, uniformly in $\alpha$ as $d\to\infty$ for fixed $\varepsilon$,
$$
|\mathcal E|\le\frac u2+O_\varepsilon\left(\sqrt d\left(1+\frac{\log d}{h}\right)\right)
\le\frac u2+O_\varepsilon\left(\sqrt d\frac{(\log d)^4}{(\log\log d)^3}\right).
\tag{2}
$$

## 1. An energy inequality

For a squarefree integer polynomial $F$ of degree $D\ge1$ with $H=\log M(F)$, write its roots as $\gamma_j$, put $b_j=\max(1,|\gamma_j|)$ and $w_j=\gamma_j/b_j^2$. The discriminant is a nonzero integer, so with $\delta_{jk}=|\gamma_j-\gamma_k|/(b_j b_k)$ we have
$$
\sum_{j\ne k}-\log\delta_{jk}\le 2(D-1)H.
\tag{3}
$$
The leading coefficient enters through the discriminant and is included in $H$. For $0<t<1$,
$$
|1-tw_j\overline w_k|\ge\sqrt t|1-w_j\overline w_k|\ge\sqrt t\,\delta_{jk}.
\tag{4}
$$
The first inequality follows by squaring. For the second, mixed inside and outside moduli give equality before multiplication by $\sqrt t$. If both are inside or both are outside then $\delta_{jk}=|w_j-w_k|$, and $|1-v\overline w|^2-|v-w|^2=(1-|v|^2)(1-|w|^2)\ge0$ on the disk. Expanding the logarithm and using (3) and (4) gives
$$
\begin{aligned}
\mathcal D_t(F)&=\sum_{m\ge1}\frac{t^m}m\left|\sum_j w_j^m\right|^2
=\sum_{j,k}-\log|1-tw_j\overline w_k|\\
&\le D\log\frac1{1-t}+2(D-1)H+\frac{D(D-1)}2\log\frac1t.
\end{aligned}
\tag{5}
$$
All series here converge absolutely. Cauchy–Schwarz bounds the absolute value of the mixed sum between two such root lists by the geometric mean of their two energies.

## 2. Nearly unimodular conjugates off the circle

Write the folded conjugates of $\alpha$ as $z_i=\alpha_i/\max(1,|\alpha_i|)^2$. We first bound the cost of off-circle conjugates with $1-|z_i|<B^{-12}$,
$$
\sum_{i:\ 0<1-|z_i|<B^{-12}}-\log(1-|z_i|)\ll d(h+\log B).
\tag{6}
$$
Let $P^*(X)=X^d P(X^{-1})$. Take $F=P$ if $P,P^*$ are associates and $F=PP^*$ otherwise. This $F$ is squarefree by irreducibility, $D\le2d$, $H\le2h$, and for each off-circle conjugate $\alpha_i$ it contains the distinct partner $1/\overline{\alpha_i}$. Use the notation in (3) and $t=1-B^{-2}$. Put
$$
J_{jk}=\log|1-t w_j\overline w_k|-\log\delta_{jk}\qquad(j\ne k).
$$
By (4), $J_{jk}\ge\frac12\log t\ge-B^{-2}$. Also $\sum_{j\ne k}J_{jk}\le 2(D-1)H+2D\log B$ by (3), since the sum of the first logarithm over all pairs including the diagonal is $-\mathcal D_t(F)\le0$ and each diagonal logarithm is at least $-2\log B$.

For each $i$ in (6) take the ordered pair $\gamma_j=\alpha_i$, $\gamma_k=1/\overline{\alpha_i}$. Then $\delta_{jk}=1-|z_i|^2\le2(1-|z_i|)$, so
$$
J_{jk}\ge-\log(1-|z_i|)-\log(2B^2)\ge\tfrac34(-\log(1-|z_i|)).
$$
The selected ordered pairs are distinct. All omitted pairs contribute at least $-D^2/B^2\ge-4$ in total, proving (6).

## 3. Comparing with a product of cyclotomic polynomials

Two distinct roots of unity of order at most $B$ have distance at least $4/B^2$, by writing the angular difference as a nonzero fraction modulo one and using the chord inequality. Thus each $z_i$ has at most one such root of unity within distance $B^{-12}$. Remove from $\mathcal E\cap[1,B]$ every order having a primitive root within this distance of an exactly unimodular conjugate. These conjugates occur in nonreal pairs, and conjugation preserves the order of the nearby root of unity. This removes at most $u/2$ orders. Write $E$ for what remains.

Suppose $E$ is nonempty and put $Q=\prod_{n\in E}\Phi_n$, $W=\deg Q=\sum_{n\in E}\varphi(n)\le B^2$. This $Q$ is squarefree with $M(Q)=1$. Denote its roots by $\zeta$. By the definition of $\mathcal E$ and the equality $|\alpha_i-\zeta|=\max(1,|\alpha_i|)\,|1-z_i\overline\zeta|$,
$$
\varepsilon h W <\sum_{i,\zeta}-\log|1-z_i\overline\zeta|.
\tag{7}
$$
Replace $z_i$ by $r z_i$ on the right, with $r=1-B^{-20}$. For a pair of distance at least $B^{-12}$ the original summand exceeds the new one by at most $\log(1+B^{-8})\le B^{-8}$. There are at most $dW\le B^3$ pairs. A closer pair must be off the circle and satisfies $0<1-|z_i|<B^{-12}$. Its contribution to this excess is at most $\log2-\log(1-|z_i|)$. There is at most one such pair per $i$, so (6) bounds the total excess by $O(d(h+\log B))$.

The mixed form of (5), used at $r$ with $P$ and $Q$, therefore gives
$$
\varepsilon h W\ll \sqrt{d(h+\log B)W\log B}+d(h+\log B).
$$
Here $\mathcal D_r(P)\ll d(h+\log B)$ and $\mathcal D_r(Q)\ll W\log B$ by $d\le B$ and $W\le B^2$. Either summand on the right can be the larger. Solving in each case gives (1).

## 4. Counting the orders and comparing with prior estimates

For every finite set of positive integers $E$,
$$
\sum_{n\in E}\varphi(n)\gg |E|^2.
\tag{8}
$$
Indeed, the average of $(n/\varphi(n))^2$ over $n\le X$ is bounded by the convergent product $\prod_p(1+6/p^2)$, by expanding $\prod_{p\mid n}(1+6/p)$ as a sum over squarefree divisors. We used $(p/(p-1))^2\le1+6/p$. For $Y\ge1$, the number of $n$ with $\varphi(n)\le Y$ in $(2^jY,2^{j+1}Y]$ is therefore $O(2^{-j}Y)$. Summing over $j\ge0$ and adding $n\le Y$ gives $O(Y)$ such integers. Consequently the $k$th smallest totient in $E$, with repetitions, is at least an absolute constant times $k$, proving (8).

For fixed $0<\varepsilon<1$, [Stewart II, Eq. (3.1)](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/exceptional_units-5_0.pdf) gives, for every $n\in\mathcal E$,
$$
\frac{\varphi(n)}{2^{\omega(n)}\log(3n)}\ll_\varepsilon d^3(\log(d+1))^4,
$$
where $\omega(n)$ counts distinct prime factors. The left side is $n^{1-o(1)}$ because $\varphi(n)\gg n/\log\log(3n)$ and $\omega(n)=O(\log n/\log\log n)$ as $n\to\infty$. In particular, it is at least $n^{7/8}$ for sufficiently large $n$. Thus $n>d^4$ is impossible for all sufficiently large $d$, as $d^{7/2}$ eventually exceeds the right side. Take $B=d^4$ in (1), use (8), and use Dobrowolski's lower bound $h\gg(\log\log d/\log d)^3$ for the second inequality of (2). The bound is uniform for large $h$ as well. This compares with the estimate $O_\varepsilon(d^{1+(\log2+\varepsilon)/\log\log(d+2)})$ in [Stewart II, Thm 1.2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/exceptional_units-5_0.pdf).

In particular, the number of indices for which $\Phi_n(\alpha)$ is a unit is at most $u/2+O(\sqrt d\,(\log d)^4/(\log\log d)^3)$ by taking $\varepsilon=1/2$. This also bounds the number for which $\alpha^n-1$ is a unit, since $\Phi_n(\alpha)$ divides $\alpha^n-1$. If $P$ is nonreciprocal then $u=0$ by irreducibility, and Smyth's positive lower bound for $h$ in this case gives $O(\sqrt d\log d)$.

For the length $E_0$ of the initial string where $\alpha^n-1$ is a unit, $B=d$ suffices for the eventual bound $E_0\le (1/2+o(1))d$ without invoking the cutoff theorem.

## 5. The initial string for roots of unity

Suppose now that $\alpha$ is a primitive $m$th root of unity. Then $d=\varphi(m)$. If $m=1$ the initial string has length zero. Otherwise let $p^a$ be the largest prime power dividing $m$, with full exponent at $p$. Then $\alpha^{m/p^a}$ has order $p^a$, and its difference from $1$ has absolute norm $\Phi_{p^a}(1)=p$ in its own cyclotomic field. This difference remains a nonunit in $K$, so $E_0<m/p^a$. Since $m$ divides $\operatorname{lcm}(1,\ldots,p^a)$, Chebyshev's estimate gives $p^a\gg\log m$. The standard bound $m/\varphi(m)\ll\log\log(m+2)$ yields $E_0\ll d\log\log(d+2)/\log(d+1)=o(d)$.

Thus $E_0\le (1/2+o(1))d$ applies to all nonzero algebraic integers. This proves an eventual version of the conjecture $E_0<d$ for $d\ge7$ stated in [Stewart, p. 417](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/aa155-4-05.pdf) and discussed in [Stewart II, Section 6](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/exceptional_units-5_0.pdf). It leaves the smaller degrees and the original question of an absolute lower bound for $h$ unresolved.

## 6. A sharper estimate for nonreciprocal polynomials

For nonreciprocal $P$, all $|z_i|<1$ and $P$ is coprime to $P^*$. Hence
$$
\mathcal D_1(P)=\sum_{i,j}-\log|1-z_i\overline z_j|
\le 2dh-\log|\operatorname{Res}(P,P^*)|\le 2dh.
\tag{9}
$$
Indeed, the defining series in (5) converges at $1$ in this case. For $b_i=\max(1,|\alpha_i|)$ we have
$$
|1-z_i\overline z_j|\ge\frac{|1-\alpha_i\overline{\alpha_j}|}{b_i b_j}.
$$
Equality holds if both original moduli are on the same side of one. In the mixed case the right side equals $|z_i-z_j|$. Taking products gives (9) since conjugation permutes the roots.

Keep $r=1-B^{-20}$ and $Q$ as in Section 3, with no orders removed. Then $\mathcal D_r(P)\le\mathcal D_1(P)$ by the nonnegative series. We can bound the error from close pairs in (7) by the same energy. For $|z_i-\zeta|<B^{-12}$ put $a=|z_i|\ge1/2$. The increase in the negative logarithm on removing the smoothing is at most
$$
\log\left(1+\frac{(1-r)a}{1-a}\right)
\le 3\log\frac{1-r a^2}{1-a^2}.
$$
Indeed, $(1+a)/a\le3$ and $1+3x\le(1+x)^3$ for $x\ge0$. There is at most one such pair per $i$. The sum of the logarithms on the right before multiplication by $3$ is bounded above by
$$
\mathcal D_1(P)-\mathcal D_r(P)+\frac{d(d-1)}2\log(1/r).
$$
This follows by including all nonnegative diagonal terms in the difference and using (4) to bound each off-diagonal term below by $\tfrac12\log r$. Consequently (7) gives
$$
\varepsilon h W\ll\sqrt{dh W\log B}+dh+B^{-5}.
$$
By Smyth's bound $h$ is bounded away from zero here. Using (8) and the same cutoff $B=d^4$ yields
$$
|\mathcal E|\ll_\varepsilon \sqrt{d\left(1+\frac{\log d}{h}\right)}
\ll_\varepsilon\sqrt{d\log d}.
$$
