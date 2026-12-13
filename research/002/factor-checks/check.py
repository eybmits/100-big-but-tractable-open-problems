"""Small exact checks for pointwise.md. Uses only Python's standard library."""
from collections import Counter, defaultdict
from functools import lru_cache
from math import gcd, isqrt, lcm

stats = Counter()

def dyadic(k):
    assert k > 0
    return 1 << (k.bit_length() - 1)

@lru_cache(maxsize=16384)
def divisors(k, square=False):
    """Positive divisors of k, or of its square."""
    assert k > 0
    ans = [1]
    p = 2
    while k > 1:
        if p*p > k:
            p = k
        e = 0
        while k % p == 0:
            k //= p
            e += 1
        if e:
            ans = [v*p**i for i in range((2 if square else 1)*e+1) for v in ans]
        p += 1 if p == 2 else 2
    return tuple(ans)

def exact(m,n):
    """Independent enumeration by the first denominator and complementary divisors."""
    for x in range(n//m+1, 3*n//m+1):
        p,q = m*x-n,n*x
        t = gcd(p,q)
        p,q = p//t,q//t
        for r in divisors(q,True):
            if r > q or (r+q)%p:
                continue
            s = q*q//r
            y,z = (q+r)//p,(q+s)//p
            assert (q+s)%p == 0 and y <= z
            if x <= y:
                assert m*x*y*z == n*(y*z+x*z+x*y)
                yield x,y,z

def parameterize(m,n,x,y,z):
    (A,B,C),(u,v,w) = zip(*[(n//gcd(t,n),t//gcd(t,n)) for t in (x,y,z)])
    assert gcd(A,B,C)==gcd(A,u)==gcd(B,v)==gcd(C,w)==1
    d = gcd(u,v,w)
    a,b,c = gcd(u,v)//d,gcd(v,w)//d,gcd(u,w)//d
    assert (u,v,w)==(a*c*d,a*b*d,b*c*d)
    assert m*a*b*c*d==A*b+B*c+C*a and A*b>=max(B*c,C*a)
    assert gcd(a,A*B)==gcd(b,B*C)==gcd(c,A*C)==1
    R,S,T = gcd(B,C),gcd(A,C),gcd(A,B)
    assert gcd(m*a,R*S)==gcd(a,A*S)==gcd(a,B*R)==1
    assert lcm(A,B,C)*R*S*T==A*B*C and n%lcm(A,B,C)==0
    f,g = m*a*c*d-A,m*a*b*d-B
    assert f*g==A*B+C*m*a*a*d and f%R==g%S==0
    assert b*f==B*c+C*a and c*g==A*b+C*a
    assert B*f+A*g+2*A*B==m*a*d*(B*c+A*b)
    U,V,W,H,F,G = map(dyadic,(a,b,c,d,f,g))
    assert m*U*W*H<=3*A and F*G<=A*B+8*C*m*U*U*H
    hard = m*min(U*W,U*H,W*H)**2>n
    if hard:
        assert m*n*max(U,W,H)**2<=9*A*A
        assert m*(C*H)**2<=9*n*(R*S)**2 and m*(B*H)**2<=9*n*(R*T)**2
        assert A*A*B*C<=n*m*R*R*S*T*(U*W)**2
    swap = B*T*W**2 > C*S*U**2
    return hard,swap,(m,n,A,B,C,U,V,W,H,F,G),(a,b,c,d,f,g)

def data(inputs):
    boxes = defaultdict(set)
    for m,n in inputs:
        assert gcd(m,n)==1
        stats['inputs'] += 1
        seen = set()
        for x,y,z in exact(m,n):
            assert (x,y,z) not in seen
            seen.add((x,y,z))
            stats['triples'] += 1
            if x==y or y==z:
                stats['ties'] += 1
            if m>n:
                stats['N<1'] += 1
            hard,swap,key,val = parameterize(m,n,x,y,z)
            h2,s2,k2,v2 = parameterize(m,n,x,z,y)
            assert h2==hard and not (s2 and swap)
            if hard:
                stats['hard triples'] += 1
                if swap:
                    stats['swapped hard triples'] += 1
                    key,val = k2,v2
                m0,n0,A,B,C,U,V,W,H,F,G = key
                R,S = gcd(B,C),gcd(A,C)
                assert (A*B)**2<=n*m*(R*S*U*U)**2
                boxes[key].add(val)
    stats['hard boxes'] = len(boxes)
    return boxes

if __name__ == '__main__':
    pairs = [(m,n) for n in range(1,97) for m in range(1,3*n+1) if gcd(m,n)==1]
    boxes = data(pairs)
    print(stats)
    print(Counter(map(len,boxes.values())))
