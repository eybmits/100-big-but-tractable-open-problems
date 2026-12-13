"""An example with least shift 119 for p^2 on the shift-three failure set."""
from math import gcd, prod
from square_check import small_prime, jacobi, check


def pocklington(n, g, factors):
    f = prod(factors)
    assert (n - 1) % f == 0 and f*f > n
    assert all(map(small_prime, factors))
    assert pow(g, n-1, n) == 1
    for r in set(factors):
        assert gcd(pow(g, (n-1)//r, n)-1, n) == 1


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions when checking this certificate")
    factors = [2, 29, 1023943] + [r for r in range(3,119)
                                 if r != 17 and small_prime(r)]
    p = 1 + 4*prod(factors)
    k = (p+3)//4
    b = (p*p+51)//52
    pocklington(p, 17, factors+[2,2])
    pocklington(k, 7, factors)
    factors.remove(13)
    pocklington(b, 18, factors+[2,1163])
    assert p % 24 == k % 3 == b % 3 == 1
    assert (p*p + 51)//4 == 13*b
    assert [c for c in range(3,120,4) if jacobi(p,c) == -1] == [51,119]
    y = (p+7)//4
    assert y % (2*131) == 0
    check(p,y,19*p*y//2,19*p*y//131)
    c, r = 119, 167
    x = (p*p+c)//4
    assert (p+r)%c == x%r == 0
    check(p*p,x,p*p*x*(p+r)//(c*r),p*x*(p+r)//c)
    print("p =", p)
    print("First shift at p^2 =", c)


if __name__ == "__main__":
    main()
