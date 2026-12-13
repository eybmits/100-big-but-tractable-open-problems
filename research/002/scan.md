[Technical notebook](notes.md) · [Problem 002](../../problems/002.md)

# How far from $p/4$ is the first denominator?

For a prime $p$ with a solution let $x(p)$ be the smallest denominator occurring in any solution of the equation. Define the shift $c(p)=4x(p)-p$. Only primes reached in a finite search are considered. If any lacked a solution in the tested range of shifts we would have retained it for further examination.

Merlijn Witteveen’s [OEIS A400619](https://oeis.org/A400619) and [A400620](https://oeis.org/A400620) list nine record primes and shifts, ending at $119\,945\,383\,009$ with shift $111$. Those entries report a search below $4\cdot10^{11}$. We sought later records. This is a more specific statistic than verifying the existence of some solution.

## Results

For every prime through $2\cdot10^{16}$ we found a solution with $4x-p\le155$. The maximum first occurs at $p=172\,538\,390\,619\,841$. The [replay](replay.py) returns, for example,
$$
 (x,y,z)=(43\,134\,597\,654\,999,\;48\,015\,316\,516\,502\,146\,586\,034\,030,\;567\,275\,091\,541\,152\,628\,215\,802\,033\,426\,900\,470).
$$
This is a finite computation on the least shift. It does not extend the general solvability range reported by [Mihnea and Bogdan](https://arxiv.org/abs/2509.00128).

The first nine rows agree with the linked sequences. Each subsequent row is a strict record in our scan. The last column gives the actual first denominator.

| Prime $p$ | $c(p)$ | $x(p)$ |
| ---: | ---: | ---: |
| 2 | 2 | 1 |
| 5 | 3 | 2 |
| 73 | 7 | 20 |
| 1,129 | 11 | 285 |
| 1,201 | 23 | 306 |
| 21,169 | 31 | 5,300 |
| 118,801 | 59 | 29,715 |
| 8,803,369 | 107 | 2,200,869 |
| 119,945,383,009 | 111 | 29,986,345,780 |
| 1,889,389,369,729 | 119 | 472,347,342,462 |
| 3,153,419,441,929 | 127 | 788,354,860,514 |
| 6,367,024,012,441 | 131 | 1,591,756,003,143 |
| 172,538,390,619,841 | 155 | 43,134,597,654,999 |

## Exact test at a single shift

For odd $p$ take $0<c<p$ with $x=(p+c)/4$ integral. Then $(c,px)=1$. Writing $t=px$, completing $1/x$ requires $1/y+1/z=c/t$. Equivalently

$$
 (cy-t)(cz-t)=t^2.
$$

Both factors must be positive. A divisor $D\mid t^2$ with $D\equiv-t\bmod c$ suffices, since $t^2/D$ has the same residue. We recover $y=(t+D)/c$ and $z=(t+t^2/D)/c$.

In the scan $p\equiv1\bmod24$ and $c\equiv3\bmod4$. As $p\nmid x$, write $D=p^j d$ with $d\mid x^2$, $j\in\{0,1,2\}$. By interchanging the factors we can take $j=1$ or $2$. Since $4x\equiv p\bmod c$, the two tests are

$$
 d\equiv-x\bmod c\qquad\text{or}\qquad 4d\equiv-1\bmod c.
$$

The latter target is $(3c-1)/4$. The scan builds the possible residues by successive multiplications by $1,r,r^2$ for every prime factor $r$ of $x$, counted with multiplicity. For a known divisor $m\mid x$ the same test with $m$ in place of $x$ is sufficient. Indeed $4d\equiv-1$ still works and $d\equiv-m$ gives $d(x/m)\equiv-x$ with $d(x/m)\mid x^2$. If we know $x\bmod c$, we may also add $x/m$ as one factor, even before factoring it.

## Why the sieve does not omit a potential record

* For odd primes $p\equiv3\bmod4$ shift one works, by splitting the residual $1/(px)$ in two. For $p\equiv1\bmod4$ outside $1\bmod24$, either $p\equiv5\bmod8$ or $p\equiv2\bmod3$. In the first case $x=(p+3)/4$ is even, giving $d=2$ in the second test. In the other case $x\equiv2\bmod3$, giving $d=1$ in the first test.
* The large scan uses $W=24\cdot5\cdot7\cdot11\cdot13\cdot17=2\,042\,040$. For $p>W$ only unit classes $R\bmod W$ with $R\equiv1\bmod24$ are relevant. In each class $h=\gcd((R+c)/4,W/4)$ divides $x$. If $c\mid W$ we know $x\bmod c$ too. A successful test on these data discards the whole class.
* The later scan enlarges $W$ by $19\cdot23$ to $892\,371\,480$. It caches the rule for each $(h,c)$, also including $x\bmod c$ when $c\mid W$. For the other $c$ the rule only uses $h$ and $c$. The cache keys encode all fields separately.
* For each prime $r$ outside the wheel, up to 3001 in the first version and 1409 in the larger wheel, remove multiples of $r$ and test the class $p\equiv-c\bmod r$ with $m=hr$. The latter ensures $r\mid x$ and $r\nmid h$. We use it only if $(r,c)=1$. All discarded primes have a witness at or below the specified cutoff.
* A failed Fermat test to base two also excludes a candidate. Passing is insufficient for primality. Try small factors of each $x$ and its remaining cofactor, then use full trial division on any shifts still needed for a surviving number. No product of size $x^2$ is formed in the C++ test. For each survivor past the cutoff, trial division certifies primality before reporting a hit. For any hit lacking a solution by shift 255 the program reports that fact explicitly.
* [The separate Python check](replay.py) tests every prime through $8\,803\,369$ and every listed hit, including primality, using trial factors and the original $D\mid (px)^2$ test. It prints a complete triple for each record and checks the cleared identity. It checks that every new interval starts by the end of the last one plus one, and that each cutoff is at most the record already achieved. It does not independently repeat the complete sieve.

## Reproduction and interval records

Use a C++17 compiler with unsigned 128-bit integers, such as Clang or GCC. In this directory run

```sh
c++ -O3 -std=c++17 scan.cpp -o scan
c++ -O3 -std=c++17 -DWHEEL=437 cached.cpp -o cached
python3 replay.py records/*.txt
```

The Python command uses the recorded outputs. Keep assertions enabled. To reproduce the complete computation run `./scan LOWER UPPER CUTOFF SIEVE` for the first four rows and `./cached LOWER UPPER CUTOFF SIEVE` for the remaining rows. Supply the integers without thousands separators. Both endpoints are included. The upper input limit in the cached version was raised as the scan expanded. The final limit is the endpoint of row 11.

| Record | Lower | Upper | Cutoff | Sieve | Full factor checks | Hits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [01](records/01.txt) | 2,042,041 | 10,000,000,000,000 | 107 | 3,001 | 9,895 | 18 |
| [02](records/02.txt) | 10,000,000,000,001 | 100,000,000,000,000 | 127 | 3,001 | 27,266 | 2 |
| [03](records/03.txt) | 100,000,000,000,001 | 500,000,000,000,000 | 131 | 3,001 | 82,505 | 2 |
| [04](records/04.txt) | 500,000,000,000,001 | 1,000,000,000,000,000 | 151 | 3,001 | 35,241 | 0 |
| [05](records/05.txt) | 1,000,000,000,000,001 | 3,000,000,000,000,000 | 155 | 1,409 | 201,109 | 0 |
| [06](records/06.txt) | 3,000,000,000,000,001 | 5,000,000,000,000,000 | 155 | 1,409 | 198,126 | 0 |
| [07](records/07.txt) | 5,000,000,000,000,001 | 7,000,000,000,000,000 | 155 | 1,409 | 196,671 | 0 |
| [08](records/08.txt) | 7,000,000,000,000,001 | 10,000,000,000,000,000 | 155 | 1,409 | 293,831 | 0 |
| [09](records/09.txt) | 10,000,000,000,000,001 | 14,000,000,000,000,000 | 155 | 1,409 | 388,621 | 0 |
| [10](records/10.txt) | 14,000,000,000,000,001 | 17,000,000,000,000,000 | 155 | 1,409 | 291,389 | 0 |
| [11](records/11.txt) | 17,000,000,000,000,001 | 20,000,000,000,000,000 | 155 | 1,409 | 288,878 | 0 |

A hit is a prime that requires a shift **above** the cutoff. The records contain the hit list and counts at the intermediate stages, without machine timings. The separately verified small range overlaps the first interval. Each cutoff lies below or at the running record, so discarding an input at that cutoff cannot hide a new record.

A cross-check of the two wheels is `./cached 172538390619831 172538390619851 131 1409`. This small overlap returns the same hit at shift 155 as row 03. The Python replay verified all 22 hits, including all smaller positive admissible shifts at each of those primes. The completeness claim for the long intervals relies on the C++ sieves.
