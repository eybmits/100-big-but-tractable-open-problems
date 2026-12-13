"""Rigorous interval by CRT inclusion-exclusion for neighbor.md."""
from math import gcd,lcm,isqrt
from fractions import Fraction


def primes(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
        p+=1
    if n>1:
        yield n


def families(n):
    H,K=1,3
    for _ in range((n+1)//2+1):
        for h in (H,K):
            s=h*(H+K)-1
            if s==3:
                continue
            r=2*h*h%s
            assert gcd(s,4*r)==1
            yield s,r
        H,K=K,6*K-H


def rigorous_interval(n=16):
    fam=list(families(n))
    allprimes=set()
    for s,r in fam[:n]:
        allprimes.update(primes(s))
    def phi(m):
        ret=m
        for p in allprimes:
            if m%p==0:
                ret=ret//p*(p-1)
        return ret
    total=Fraction()
    parts=[()]
    for i,(s,r) in enumerate(fam[:n]):
        added=[]
        for part in parts:
            if any((r0-r)%gcd(s,s0) for s0,r0 in part):
                continue
            inc=part+((s,r),)
            added.append(inc)
            total+=Fraction((-1)**len(part),phi(lcm(*(m for m,x in inc))))
        parts+=added
        ss=fam[i+1][0]
        u=isqrt(isqrt(ss**3))
        # tail <= (5/4) ss**(-3/4) / (1-5**(-3/4)) <= (15/8)/floor(ss**(3/4))
        print(i+1,s,r,len(parts),float(total),float(total+Fraction(15,8*u)))
    lo=total
    hi=total+Fraction(15,8*u)
    d=10**14
    print('rigorous enclosure',int(d*lo),int(d*hi)+1,'both /',d)

if __name__=='__main__':
    rigorous_interval()
