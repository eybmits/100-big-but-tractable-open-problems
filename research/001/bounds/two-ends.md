# A compatibility condition for two outer blocks

[Technical notebook](../notes.md)

This uses [the radial square bound and angular estimate](../geometry/slits.md) and [the dominant-coefficient factor bound](factor.md). Let $A,B\in\overline{\mathbb Q}[X]$ be fixed with $A(0)=B(0)=1$. Fix $K\ge1$ and $0<\delta<1$. Suppose a primitive irreducible integer polynomial $P$, other than $X$ or a cyclotomic polynomial up to sign, divides both
$$
X^N A(X^{-a})+G(X),\qquad X^N B(X^{-b})+H(X),
$$
where $a,b$ are positive integers, the two expressions are polynomials, $\deg G,\deg H\le(1-\delta)N$, and the sums of absolute coefficients of $G,H\in\mathbb C[X]$ are at most $K$ each.

**Claim.** There is $c=c(A,B,K,\delta)>0$ such that $\log M(P)\ge c$ unless there exist reciprocals $\lambda,\mu$ of roots of $A,B$ respectively, with $|\lambda|,|\mu|>1$, and positive integers $u,v$ satisfying
$$
ua=vb,\qquad \lambda^u=\mu^v.
\tag{1}
$$
The two divisibilities can be taken from a single polynomial and its reversal, since $P$ of measure at most $1.19$ must be reciprocal up to sign. This includes noncyclotomic leading and trailing blocks of any two fixed shapes with arbitrary dilations. It does not settle the matching reciprocal case.

## 1. Roots that account for the radial second moment

Suppose a sequence violating the assertion has $m=\log M(P)\to0^+$. Put $d=\deg P$, $h=m/d$, $R=N/d$. Eventually $P$ is monic up to sign, its constant term has modulus one and its radial logarithms occur in opposite pairs by the [reciprocal reduction](../five.md). Since the first multiple has leading coefficient one and bounded coefficient length, [the factor estimate](factor.md) gives $m\gg d/N$, hence $R\to\infty$.

For the roots $\alpha_i$ of $P$ write $T_i=N\log^+|\alpha_i|$, $T=d^{-1}\sum_i T_i=Nh$ and $S=d^{-1}\sum_i T_i^2$. By [the radial estimate (1)](../geometry/slits.md) and symmetry,
$$
S\ge R^2/20,\qquad T\le\sqrt S .
\tag{2}
$$
For $T_i>0$ the two relations imply
$$
|A(\alpha_i^{-a})|,\ |B(\alpha_i^{-b})|\le K e^{-\delta T_i}.
$$
If $A$ or $B$ is constant then all $T_i$ are bounded, contrary to (2). Factoring each of the two fixed polynomials, we see that for every sufficiently large $T_i$ there are reciprocal roots $\lambda,\mu$ with
$$
|\alpha_i^a-\lambda|+|\alpha_i^b-\mu|\ll e^{-\kappa T_i}
\tag{3}
$$
for some fixed $\kappa>0$. Indeed at least one of the factors $1-\lambda\alpha_i^{-a}$ is small, and once it is less than $1/2$ in modulus, $|\alpha_i^a|\le2|\lambda|$. Likewise for the other polynomial. Roots of modulus less than one cannot occur in (3) for $T_i$ large enough.

The indices for which one of $\lambda,\mu$ has modulus one have total contribution to $S$ of size $O(1+\log^2(2+T))$. To see this for $|\lambda|=1$, put $r=a/N$. Then $e^{rT_i}-1\ll e^{-\kappa T_i}$ for the indicated indices. Thus $T_i\ll 1+\log^+(1/r)$. For these indices with $T_i>t$ the arguments of $\alpha_i^a$ are within $O(e^{-\kappa t})$ of the argument of $\lambda$. The [angular estimate (7)](../geometry/slits.md) at absolute logarithmic height $a h=rT$, with the conjugates counted with uniform multiplicities, bounds the proportion by
$$
O\left(e^{-\kappa t}+\min(1,(rT)^{1/8})\right).
$$
Integrate against $2t\,dt$ up to the stated cutoff, and use
$$
\min(1,(rT)^{1/8})(1+\log^+(1/r))^2\ll 1+\log^2(2+T).
$$
The other case is identical. Since $S\to\infty$ and $T\le\sqrt S$, this is $o(S)$. The indices with bounded $T_i$ also contribute $o(S)$.

There are finitely many root pairs, so along a subsequence one fixed pair with $|\lambda|,|\mu|>1$ accounts for a positive fraction of $S$. Write $I$ for those indices and $W=N/a$. For these indices (3) gives $T_i\asymp W$ by increasing the fixed lower cutoff on $T_i$ if necessary. Consequently
$$
W\to\infty,\qquad \frac{|I|}{d}\gg R^2/W^2,\qquad T\ll W .
\tag{4}
$$
The last bound follows from $S\ll d^{-1}\sum_{i\in I}T_i^2\ll W^2$.

## 2. A small power close to one

Choose fixed arguments of $\lambda,\mu$ and put
$$
x=\frac{\log|\lambda|}{\log|\mu|},\qquad
y=\frac{\arg\lambda-x\arg\mu}{2\pi}.
$$
Simultaneous Dirichlet approximation, with $Q=\lceil W^{40}\rceil$, gives integers $1\le u\le Q^2$ and $v,n$ with $|ux-v|,|uy-n|\le1/Q$. Thus $v>0$ eventually, $u,v\ll W^{80}$ and $|\lambda^u/\mu^v-1|\ll W^{-40}$. Put $D=ua-vb$. Equation (3) and $T_i\asymp W$ on $I$ now imply
$$
|\alpha_i^D-1|\ll W^{-40}\qquad(i\in I).
\tag{5}
$$
This uses only polynomially large exponents on relative errors exponentially small in $W$.

Suppose $D\ne0$. Taking logs of the modulus in (5) gives $|D|T_i/N\ll W^{-40}$ on $I$. Thus $s=|D|h\ll W^{-40}$ by (4). Write $\beta_i=\alpha_i^D$ and $w_i=\beta_i/|\beta_i|$. The angles of $w_i$ have discrepancy $O(s^{1/8})$ by (7) of the radial note, using the estimate also for complementary arcs. Since $\beta_i$ are conjugates of a non-torsion algebraic unit counted with constant multiplicity,
$$
\frac1d\sum_i\log|\beta_i-1|\ge0,\qquad
\frac1d\sum_i\big|\log|\beta_i|\big|=2s.
$$
For $\epsilon=W^{-4}$ put $g(w)=\log\max(\epsilon,|w-1|)$. Its circle mean is $O(\epsilon)$ by the chord inequality and the zero mean of $\log|w-1|$. Its total variation is $O(\log W)$. Hence its average at the $w_i$ is $O(\epsilon+s^{1/8}\log W)$ by integration in the level sets, which are arcs.

For all $i$ we have
$$
\log|\beta_i-1|\le \log^+|\beta_i|+g(w_i)+\epsilon^{-1}\big|\log|\beta_i|\big|.
$$
Indeed divide the distance by $\max(1,|\beta_i|)$, use the triangle inequality and then $\log(1+x)\le x$. For $i\in I$ the right side exceeds the left side by at least $30\log W$ eventually, by (5) and $g\ge-4\log W$. Averaging gives
$$
0\le O(W^{-4}+s^{1/8}\log W+sW^4)-30\frac{|I|}{d}\log W,
$$
impossible by (4). Thus $D=0$.

Finally (3) and $ua=vb$ imply $|\lambda^u/\mu^v-1|\ll W^{80}e^{-c'W}$ for some $c'>0$. For fixed algebraic $\lambda,\mu$ the [Baker–Wüstholz bound, Theorem 5.2.3 here](https://webspace.science.uu.nl/~beuke106/diophantine/LinearForms.pdf) bounds a nonzero such difference below by a fixed negative power of $\max(2,u,v)$. Apply it to $u\log\lambda-v\log\mu-2j\log(-1)$ with an integer $j=O(u+v)$ chosen for the imaginary part to have modulus at most $\pi$. The exponential upper bound therefore forces $\lambda^u=\mu^v$, proving (1) and the contradiction.
