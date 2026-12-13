[Three terms](pointwise.md) · [Technical notebook](notes.md)

# A local estimate using common divisors on lattice lines

This is a refinement for particular boxes in the [three-term bound](pointwise.md). We give it because it identifies more precisely which shapes of an Erdős–Straus solution could contribute to a large count. It provides no positive lower bound.

Use the notation of §§1–3 of that note. Thus $a,b,c$ are pairwise coprime and

$$
 mabcd=Ab+Bc+Ca,\qquad
 f=macd-A,\qquad g=mabd-B,\qquad fg=AB+Cma^2d.
$$

Put $R=(B,C)$ and $S=(A,C)$. For given coefficient choices and dyadic scales $a\asymp U$, $d\asymp H$, $f\asymp F$, $g\asymp G$, the number of triples is
$$
 \ll_* U+\sqrt{\frac{FG}{m^2 RS U}}
 \ll_* U+\sqrt{\frac{AB}{m^2 RS U}}+\sqrt{\frac{CUH}{m RS}}.
 \tag{1}
$$
This takes the geometric mean of the two sources of cost in the comparison by differences, except for the cost of the $a$'s themselves.

## Proof

Fix $a$. Put $s=cd$, $t=bd$. Because $R\mid f$, $S\mid g$ and $(ma,RS)=1$, we can write
$$
 s=s_0+Ri,\qquad t=t_0+Sj
$$
for fixed representatives $s_0,t_0$. The indices lie in intervals of lengths $I=F/(maR)$ and $J=G/(maS)$ if the dyadic intervals are $[F,2F)$ and $[G,2G)$. Also
$$
 BRi+ASj\equiv -Bs_0-At_0\pmod a
$$
because $a\mid Bc+Ab$. Since $AS$ is coprime to $a$, the homogeneous congruence has index $a$ in $\mathbb Z^2$.

We can cover all these pairs by $O(1+\sqrt{IJ/a})$ parallel lines. Indeed, among the integer points in a rectangle of side lengths $2\sqrt{a I/J},2\sqrt{a J/I}$ starting at the origin there are more than $a$ points. Two have the same residue under the linear form. Their difference $(r,w)\ne(0,0)$ solves the homogeneous congruence. Any two solutions of the original congruence have determinants $rj-wi$ differing by a multiple of $a$, since $AS$ is invertible. The range of the determinants has length at most $|r|J+|w|I\ll\sqrt{a I J}$. This proves the covering bound, even for very short intervals.

On a fixed line the integer
$$
 D=Rr\,t-Sw\,s
$$
is fixed. If $D\ne0$, then $d\mid D$. All quantities here are polynomial in $2n$, so there are $\ll_*1$ choices for $d$. For each of them factor $AB+Cma^2d$ to find $f,g$ and then $s,t$. If $D=0$, a positive pair $(s,t)$ has its ratio fixed. Because $(b,c)=1$ this fixes $b,c$, and hence $d$. The cost at this $a$ is therefore $\ll_*1+\sqrt{IJ/a}$. Sum over $a$ and use the product formula for $fg$ to obtain (1).

## An application at primes

For the Type I parametrization with $A=C=p$, $B=1$, $m=4$, one has $R=1$, $S=p$. The box count becomes
$$
 \ll_* U+\sqrt{UH}.
$$
For example $U,W$ of order $p^{1/4}$ and $H$ of order $p^{1/2}$ give exponent $3/8$ instead of $1/2$. This gain is local. The estimate still charges one per $a$, and when $U$ is of order $p^{1/2}$ it does not improve the global exponent. We also tried to use the line construction in reverse to force a solution. The determinant condition only restricts $d$ to divisors. No line need contain a point satisfying the full equations.


## Constructive version

The line count can also replace the lattice enumeration in §4 of the three-term note. Express the congruence as $j\equiv \gamma i+\kappa\pmod a$, with $0\le\gamma<a$. Put $X=\sqrt{a I/J}$. To find a nonzero homogeneous vector with $|r|\le X$ and $|w|\le a/X$, proceed as follows.

* Start with $(0,a)$ and $(1,\gamma)$. Use the first if $X\le1$.
* Otherwise run the Euclidean algorithm on the second components. Apply each remainder operation to the entire vectors. Stop at the first $w\le a/X$, possibly zero.
* Consecutive vectors have absolute determinant $a$. The first components alternate in sign after the initial zero and the second components are nonnegative. Thus $|r|$ times the preceding remainder is at most $a$, proving the requested bound. Comparisons with $X$ can use integer squares.

For the rectangle of admissible $i,j$, take the minimum and maximum of $rj-wi$ at its corners. For every integer $h$ in this interval with $h\equiv r\kappa\bmod a$, form
$$
 D=Rr\,t_0-Sw\,s_0+RS h.
$$
This takes $O(1+\sqrt{IJ/a})$ iterations whether or not a solution exists. If $D\ne0$, factor $|D|$ to enumerate $d$ and then factor $fg$ as above. If $D=0$, use $b/c=Sw/(Rr)$ in lowest terms when the ratio is defined and positive. Check all conditions from the original problem.

In the boxes satisfying (6) of the three-term note choose the orientation from its §3 and skip boxes violating the product bounds there and in §4. Each expression under a square root on the right of (1) is then $U$ times $O(\sqrt{N}/m)$ and $U=O(\sqrt N)$. This proves the same $O_\varepsilon(n^\varepsilon\sqrt{n/m})$ expected time for the whole enumeration using the factoring theorem there.


The [integer implementation](factor-checks/lines.py) uses the same [independent input generator](factor-checks/check.py) as the rectangular search. Run `python3 factor-checks/lines.py` from this directory. The line method recovered all 2,828 expected triples in the 2,814 nonempty test boxes satisfying (6). The run covered 3,233 lines with nonzero determinant and seven with a usable positive proportionality ratio.
