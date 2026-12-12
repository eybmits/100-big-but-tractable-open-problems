"""Independent cubic powering check of the signed cases left after 12 binary steps."""
from collections import Counter
from csv import DictReader
from math import gcd
from pathlib import Path
from flint import fmpz_poly

x = fmpz_poly([0, 1])
thresholds = [(3**k, 119**(3**k), 100**(3**k)) for k in range(1, 11)]


def certify(p):
    d = p.degree()
    for n, num, den in thresholds:
        v = p.coeffs()
        a, b, c = (fmpz_poly(v[i::3]) for i in range(3))
        p = a**3 + x*(b**3-3*a*b*c+x*c**3)
        if p.degree() != d:
            raise ArithmeticError("Degree changed")
        if den * max(map(abs, p)) > (num << d):
            return n
    raise ArithmeticError("Unresolved")


if __name__ == "__main__":
    counts, seen = Counter(), set()
    with Path(__file__).with_name("deep.tsv").open() as source:
        for row in DictReader(source, delimiter="\t"):
            key = tuple(map(int, row.values()))
            m, b, a, sign, A, B = key
            if (not 0 < a < b < m <= 200 or gcd(m, b, a) != 1
                    or any(abs(t) != 1 for t in (sign, A, B))
                    or (A*(-1)**(m+b), B*(-1)**(m+a)) <= (A, B) or key in seen):
                raise ValueError(key)
            seen.add(key)
            p = (x**(2*m) + sign + A*(x**(m+b) + sign*x**(m-b))
                 + B*(x**(m+a) + sign*x**(m-a)))
            counts[certify(p)] += 1
    if len(seen) != 329:
        raise ArithmeticError(len(seen))
    print("verified", len(seen), "orbits by first passing cube power", counts)
