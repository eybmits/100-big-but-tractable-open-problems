[Technical notebook](../notes.md) · [Session report](../README.md)

# Lattice geometry and finite cyclic groups

Write $n$ for the number of positive speeds and $D$ for the required distance. The two targets are $1/(n+1)$ and $1/(n+2)$. The trajectory $t\mapsto tv$ modulo integers has compact image for integer $v$. A witness exists exactly when projecting the box $[D,1-D]^n$ along $v$ gives a set containing a point of the projected integer lattice. This asks about one specific translate. [Blanco, Criado and Santos](https://arxiv.org/abs/2603.24784) give counterexamples for arbitrary translates at the classical distance, starting at $n=5$.

## Squared distances

The rank-one specialization of [Alon, Bucić and Davies, §4](https://arxiv.org/pdf/2609.36220) minimizes
$$
 F(t,m)=\sum_i(t-m_i)^2,\qquad m_i\in(1/2+\mathbb Z)/v_i,\quad t\in\mathbb R.
$$
At a minimum $t$ is the mean of the $m_i$. Adjusting $m_i$ by $\pm1/v_i$ and updating the mean gives
$$
 0\le \frac{1-1/n}{v_i^2}-\frac{2|t-m_i|}{v_i},
 \qquad \|v_i t\|\ge\frac1{2n}.
$$
Positive weights $\alpha_i$ give $\|v_i t\|\ge \alpha_i/(2\sum_j\alpha_j)$. The smallest such guarantee never exceeds $1/(2n)$.

We tried holding a minimizing vector $m$ fixed and optimizing $t$ in its cell. The closed intervals centered at $m_i$ with radii $(1/2-D)/v_i$ intersect precisely when
$$
 D\le\frac12-\max_{i,j}\frac{|m_i-m_j|}{1/v_i+1/v_j}.
$$

For speeds $(1,2,3)$, reflection leaves two cells, $(0,1/3)$ and $(1/3,1/2)$. Their midpoint vectors are $(1/2,1/4,1/6)$ and $(1/2,1/4,1/2)$. The nearest vectors put $t$ at $5/12$ or $7/12$, with gap $1/6$. Optimizing in those cells gets only $1/5$, yet $t=1/4$ works. Even the weaker target fails for this strategy at $(1,2,3,5)$. The nearest cells give $t=7/16$ or $9/16$, a gap of $1/8$ and a best gap of $1/7$ within the cells, below $1/6$.

[The rational enumeration](exchange.py) uses the cells bounded by the fractions $k/v_i$. At a boundary at least one summand has a negative jump in its derivative and none has a positive jump, so a global minimum cannot occur there. Run `python3 exchange.py` in this directory.

## A limitation of Fourier positivity

For a compact subgroup parametrized by $t\mapsto tv$ with distinct absolute nonzero speeds, all character integrals are zero or one. Those involving only one nonzero entry or two entries of equal nonzero magnitude always vanish. If we retain just nonnegativity and these vanishing conditions, the following example violates even the weaker bound.

Take $n=7$, $p=29$ and $v=(1,4,16,6,24,9,7)$, the powers of four modulo 29 up to exponent six. For every nonzero residue $a$ some $av_j$ is congruent to $\pm1$ or $\pm2$. See [the finite check](finite_witness.py). Choose $a$ uniformly modulo $p$ and add independent triangular noise to each coordinate of $av/p$ modulo one. Each noise variable is a difference of two independent uniform variables on $[0,1/p]$. The resulting Fourier coefficients are

$$
 \mathbf 1_{m\cdot v\equiv0\bmod p}\prod_i \operatorname{sinc}^2(\pi m_i/p),
 \qquad \operatorname{sinc}(u)=\sin(u)/u,\quad \operatorname{sinc}(0)=1.
$$

They are nonnegative and have the indicated zeros, since the $v_j$ are nonzero and distinct up to sign modulo $p$. Yet every point of the support has one coordinate at distance at most $3/29<1/9$ from an integer. The smoothed law does not describe a runner trajectory. It excludes a universal trigonometric minorant with positive mean, arbitrary coefficients on those known vanishing characters, all other real Fourier coefficients nonnegative and value at most zero on the bad set. Integrating such a minorant against this law would contradict the positive mean. Similarly $p=13$, $v=(1,3,4)$ rules out this criterion for $n=3$ and $D=1/4$.

The [dilation argument](../criteria/dilation.md) retains stronger conditions that are valid on actual trajectories.
