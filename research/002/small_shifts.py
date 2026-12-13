"""Finite residue checks and the example at c=95. Run with Python 3.9+."""
from math import gcd, prod
from square_check import small_prime, jacobi, check


def residue_test(c, d):
    # For p in this row, write x=(p^2+c)/4 = d*L.
    # Check that some divisor p^i * e * L^j of p^4 x^2 is -p^2*x mod c.
    for p in range(1, c):
        if (p-1) % gcd(c,24) or jacobi(p,c) != -1:
            continue
        x = p*p*pow(4,-1,c) % c
        L = x*pow(d,-1,c) % c
        assert any((p**i*e*L**j + p*p*x) % c == 0
                   for i in range(5) for j in range(3)
                   for e in range(1,d*d+1) if d*d % e == 0)


def example_95():
    p = 38409121
    assert small_prime(p) and p % 24 == 1
    assert (p+3)//4 == 13*31*23827
    assert all(small_prime(r) and r % 3 == 1 for r in (13,31,23827))
    assert [c for c in range(3,96,4) if jacobi(p,c) == -1] == [19,67,95]
    for c, factors in [(19,[5,73763028799633]),(67,[17,23,943261237847])]:
        x = (p*p+c)//4
        assert prod(factors) == x and all(map(small_prime,factors))
        ds = {p**i for i in range(5)}
        for r in factors:
            ds = {d*r**j for d in ds for j in range(3)}
        assert all((d+p*p*x) % c for d in ds)
    c = 95
    x = (p*p+c)//4
    t = p*p*x
    d = 614545936
    assert t*t % d == 0 and (t+d) % c == 0
    check(p*p,x,(t+d)//c,(t+t*t//d)//c)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions when checking this certificate")
    rows = [(7,2),(11,3),(15,2),(23,6),(31,4),(39,10)]
    for c,d in rows:
        residue_test(c,d)
    example_95()
    candidates = [c for c in range(7,160,4) if small_prime(c)
                  or (c%3 == 0 and small_prime(c//3)) or c in (95,119)]
    first = {3:0,5:15,7:7,11:11,13:39,23:23,31:31}
    excluded = [c for c in range(3,160,4) if c not in candidates]
    for c in excluded:
        remainder = c
        for r, threshold in first.items():
            if threshold < c:
                while remainder % r == 0:
                    remainder //= r
        assert remainder == 1
    print("Possible first shifts through 159:", candidates)
    print("Impossible:", excluded)


if __name__ == "__main__":
    main()
