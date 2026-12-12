# The first-moment endpoint via a sparse quotient

[Technical notebook](../notes.md)

Let $P$ be a nonzero integer polynomial. We allow multiplication and division by finite products of cyclotomic polynomials, and use $P$ for the resulting rational function. Put $h=\log M(P)>0$ and $g(t)=\log|P(e^{it})|-h$, with probability Haar measure on the circle. All logarithms are natural. We prove that a bound for $\|g\|_1$ implies a positive lower bound for $h$, independently of the degree and of the number of roots inside the disk. In particular this still holds if the bound is obtained after choosing the cyclotomic factors separately for each polynomial.

The qualitative rationality of an integer Taylor series of bounded characteristic was proved by [D. G. Cantor in 1963](https://www.ias.edu/sites/default/files/Cantor%20-%20Power%20series%20with%20integral%20coefficients.pdf) using Hankel determinants. The finite argument below bounds the numbers of terms and the coefficient sizes in a quotient representation.

## 1. A sparse quotient lemma

Let $P\in\mathbb Z[[z]]$ be nonzero. Suppose $A,B$ are analytic in the disk, $A=PB$ as Taylor series, their coefficient sequences have Euclidean norms at most $1$, and $|B(0)|\ge\delta>0$. Necessarily $\delta\le1$. Define integers by
$$
J=\lfloor 128\delta^{-8}\rfloor+1,\qquad k_0=0,\qquad
s_j=(16(k_j+1)^2+1)^{k_j},\qquad k_{j+1}=k_j+2s_j.
$$
Then $P=V/U$ as a formal rational function for nonzero $U,V\in\mathbb Z[z]$ with at most $s_{J-1}$ nonzero terms each, all coefficients of modulus at most $\delta^{-2s_{J-1}}$.

**A set of shifts.** For any $k$ distinct nonnegative integers forming a set $D$, there exists a finite nonempty $S\subset\mathbb Z_{\ge0}$ with
$$
M=|S|\le (16(k+1)^2+1)^k,\qquad
|S+(D\cup\{0\})|\le 3M/2.
\tag{1}
$$
Indeed, let $S_i$ be the set of sums of at most $i$ elements of $D$, allowing repetitions and the empty sum. Then $S_{i+1}=S_i+(D\cup\{0\})$ and $|S_i|\le(i+1)^k$. Put $m=16(k+1)^2$. If every step through $S_m$ increased size by a factor greater than $3/2$, we would have $(3/2)^m<(m+1)^k$, impossible since $\log(3/2)>1/3$ and $\log(m+1)\le3+2k$. This includes $k=0$.

**An integral minor.** Fix $S$ as in (1). Consider the $2M$ columns of Taylor coefficients of $z^sP$ and $z^s$ for $s\in S$. If they are dependent over $\mathbb Q$, clearing denominators gives $PU=V$ with both polynomials supported on $S$. Neither can be zero because the series ring is an integral domain. Otherwise, read the rows from index zero onward and mark a row each time it increases the rank over $\mathbb Q$. There are exactly $2M$ marked rows, giving a nonzero integer determinant. Indeed, if the rank were smaller then finitely many basis rows would admit a common nonzero rational null vector for every row.

Multiply all the series by $B$. Each row of the new matrix is $B(0)$ times the original row plus a combination of earlier original rows. At a marked row, these earlier rows lie in the span of the earlier marked rows. Thus the determinant on the same marked indices is multiplied by $B(0)^{2M}$. Denote this new square matrix, formed from the coefficients of $z^s A$ and $z^s B$, by $T$. Then
$$
|\det T|^2\ge\delta^{4M},\qquad \sum_{a,b}|T_{ab}|^2\le2M.
\tag{2}
$$

**Energy at further indices.** Write $e_i=|[z^i]A|^2+|[z^i]B|^2$ for $i\ge0$, with total at most $2$. Sort the positive $e_i$ in decreasing order, adding zeros if there are finitely many. Denote the sorted numbers by $e_1^*,e_2^*,\ldots$. Take $k=k_j$ and choose $D$ as indices of the first $k$ such numbers, resolving ties arbitrarily. Put
$$
\eta=\sum_{k<a\le k+2s_j} e_a^* .
$$
Choose $S$ by (1). In the independent case, at least $M/2$ marked row indices in (2) lie outside $S+(D\cup\{0\})$. Select $\ell=\lceil M/2\rceil$ such rows. In any one column their entries come from distinct coefficient indices outside $D$, or are zero when the shifted index is negative. Their squared moduli sum to at most $\eta$ because $\ell\le2s_j$. The selected rows therefore have total squared norm at most $2M\eta$. Applying Hadamard's inequality and the arithmetic-geometric mean inequality separately to the two groups of rows gives
$$
\delta^{4M}\le
\left(\frac{2M\eta}{\ell}\right)^\ell
\left(\frac{2M}{2M-\ell}\right)^{2M-\ell}.
$$
If $\eta<1/4$, the right side is at most $(4\eta)^{M/2}2^{2M}$ since $M/2\le\ell\le M$. Thus $\eta\ge\delta^8/64$, which also holds if $\eta\ge1/4$.

For $j=0,\ldots,J-1$ these blocks of sorted coefficients are disjoint. Independence at all stages would force total energy at least $J\delta^8/64>2$. Some stage therefore yields the required dependence.

At that stage the rank is $r<2M$. Select the first $r$ rank-increasing rows as before. Take $r$ independent columns and one more column on these rows. The signed maximal minors of the resulting $r$ by $r+1$ integer matrix give a nonzero null vector, valid on all rows since the marked rows span the row space. Multiplication by $B$ scales each such minor by $B(0)^r$. Every transformed minor has modulus at most one by Hadamard's inequality on columns. Thus the original dependence coefficients have modulus at most $\delta^{-r}\le\delta^{-2s_{J-1}}$. This proves the lemma.

## 2. Analytic numerator and denominator

Suppose $\|g\|_1\le K$. It suffices to treat $0<h<1/4$. The rational function $P$ has integer Taylor coefficients since every cyclotomic denominator has constant term $\pm1$. Let $w=\log^+|P|$ on the circle and define
$$
B(z)=\exp\left(-\int_{|u|=1}\frac{u+z}{u-z}w(u)\,du\right),\qquad A(z)=P(z)B(z).
$$
Here $du$ is probability Haar measure. Since $\log|P(z)|$ is bounded above by the Poisson extension of its boundary values, both $A$ and $B$ have modulus at most $1$ in the disk. For the Poisson comparison one may factor the rational function into linear factors. For a zero $\beta$ strictly inside, $|z-\beta|\le|1-\overline\beta z|$ with equality on the circle. The other factors, including zeros and poles on the circle, have harmonic logarithms in the disk equal to the Poisson extensions of their integrable logarithmic boundary values. The last statement for circle factors follows from the power series for $\log(1-z)$ and convergence of its radial values in $L^2$.

By Parseval the coefficient norms of $A$ and $B$ are at most $1$, and
$$
B(0)=e^{-\int w}\ge e^{-h-\|g\|_1/2}\ge\delta:=e^{-1-K}.
$$
Here $\int g=0$ implies $\int g^+=\|g\|_1/2$. Apply Section 1 with this $\delta$ to obtain $P=V/U$ with at most $s=s_{J-1}$ terms in each of $U,V$. Equality of formal series is equality of these rational functions.

## 3. From sparsity to the quantitative moment bound

For any nonzero polynomial $F$ with at most $s$ terms and largest coefficient modulus $H$, set $f=\log(|F|/H)$ on the circle. Then $f\le\log s$. For $s\ge2$, [Dobrowolski's version of Lawton's theorem, Theorem 1.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D75136DCD0531A0DFC6CF88FA8DB9A18/S0008439500023067a.pdf/note_on_lawtons_theorem.pdf) gives
$$
\Pr(f<-v)\le6(s-1)e^{-v/(s-1)}\qquad(v>0).
$$
The theorem uses the actual number of terms, and its bound increases with that number. A monomial has $f=0$. Integrating the tail against $2v\,dv$ gives
$$
\int|\log|F|-\log M(F)|^2\le\int f^2\le (\log s)^2+12(s-1)^3 .
$$
The centered logarithm of $P$ is the difference of those for $V$ and $U$, so
$$
\int g^2\le V_*:=4\big((\log s)^2+12(s-1)^3\big).
$$
Using the quantitative bound in [Section 3 of the moment argument](../moments.md), set
$$
A_*=1+\sqrt{2V_*},\qquad s_*=1+\log(100A_*),\qquad T_*=64A_* s_*^2.
$$
Then
$$
h\ge (400s_*T_*)^{-2}.
$$
This bound also holds trivially for $h\ge1/4$. Its dependence on $K$ is very large. It gives no universal choice of $K$ for a hypothetical sequence of logarithmic Mahler measures tending to zero.
