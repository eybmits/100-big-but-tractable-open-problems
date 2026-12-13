"""Test the proposed shortening step using a nonresidue and small rational factors."""
from math import gcd, isqrt

def ceiling_quotients(a, b):
    while b:
        q = (a+b-1)//b
        yield q
        a, b = b, q*b-a


def search(p, bound):
    # Prime inputs. Primality up through the largest one is also checked in replay.py.
    if p < 10**10:
        assert all(p % a for a in range(2, isqrt(p)+1))
    q = next(a for a in range(2, p) if pow(a, (p-1)//2, p) == p-1)
    assert bound < p
    for t in range(1, bound+1):
        for i, j in [(u,t) for u in range(1,t+1)]+[(t,u) for u in range(1,t)]:
            if gcd(i,j) != 1 or pow(i*j,(p-1)//2,p) != 1:
                continue
            c = i*q*pow(j,-1,p) % p
            for z in (c,p-c):
                r = (-p) % z
                if r and (z+1) % r == 0:
                    assert pow(z,(p-1)//2,p) == p-1
                    n, d = (p+r)//z, (z+1)//r
                    assert n*d*r-n-r == p
                    return q, t, i, j, z, n, d, r


p = 66529
assert list(ceiling_quotients(p,13)) == [5118,3,3,2]
for a in [13,5118,15353,40941]:
    assert pow(a,(p-1)//2,p) == p-1
    print(a, *(len(list(ceiling_quotients(p,k))) for k in (a, p-a)))
for p in (1321,66529,908041,8813281,8803369,2368330969,172538390619841):
    answer = search(p,150)
    assert answer
    print(p, *answer)


# Test the small denominators of opposite character in the Farey approach.
p = 2368330969
q = 17
assert [a for a in range(1, q+1) if pow(a,(p-1)//2,p) == p-1] == [q]
heights = []
for b in range(q,8*q+1):
    if pow(b,(p-1)//2,p) != p-1:
        continue
    for a in range(1,q):
        g = (pow(a,-1,p)+pow(b,-1,p)) % p
        h, rem = divmod(g*a*b-a-b,p)
        assert not rem and h > 0
        heights.append((h,a,b,g))
assert min(heights) == (3,2,89,39915691)
assert pow(1151,(p-1)//2,p) == p-1
assert (p+1151+10) % (1151*10) == 0
print("Smallest height and parameters in the rectangle", min(heights))

d, n, r = 205763, 1151, 10
b, t = d*r-1, (d*n-1)//4
x, y, z = r*t, r*t*b, p*t*b
assert d*p+1 == 4*t*b
assert 4*x*y*z == p*(x*y + y*z + z*x)
print("A solution at this input", x, y, z)
