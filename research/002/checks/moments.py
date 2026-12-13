from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod

def primes(N):
    sieve = bytearray([1])*(N+1)
    sieve[:2] = b"\x00\x00"
    for r in range(2, int(N**0.5)+1):
        if sieve[r]:
            for n in range(r*r, N+1, r):
                sieve[n] = 0
    return [p for p in range(N+1) if sieve[p]]

def verify(n, x, y, z):
    assert 4*x*y*z == n*(x*y + x*z + y*z)
    assert min(x,y,z)>0

def prime_checks():
    large = [p for p in primes(113) if p>36]
    ps = [p for p in primes(40000) if p>113**2]
    totals = [0,0]
    for p in ps:
        hits = [dict(),dict()]
        seen = [set(),set()]
        for a,c in product(range(1,7),repeat=2):
            if gcd(a,c)>1: continue
            L = 4*a*c
            H = p*a+c
            for ell in large:
                if H%ell: continue
                for q in (1,3):
                    f = q*ell
                    if H%f or gcd(q,L)>1: continue
                    v=H//f
                    assert max(a,c)<v<p
                    for branch,rho in enumerate((p,1)):
                        if (rho+f)%L: continue
                        d=(rho+f)//L
                        assert 0<d<p
                        xyz = (a*c*d,v*c*d,a*v*d*p) if not branch else (c*d*v,a*c*d*p,a*v*d*p)
                        verify(p,*xyz)
                        mux = [x for x in xyz if bool(x%p) != bool(branch)]
                        assert len(mux)==2
                        rec=4*min(mux)-p if not branch else 4*(min(mux)//p)-1
                        assert rec==f
                        assert ell not in hits[branch] and tuple(sorted(xyz)) not in seen[branch]
                        hits[branch][ell]=(a,c,q)
                        seen[branch].add(tuple(sorted(xyz)))
                        totals[branch]+=1
    print("Toy prime checks",len(ps),"primes, type counts",totals)
    assert all(totals)

def valuation(t,p):
    k=0
    while t%p==0:
        t//=p
        k+=1
    return k

def composite_checks():
    ps=(5,7,11)
    R=prod(ps)
    by_m=defaultdict(dict)
    counts=[0,0]
    for pattern in product(range(7),repeat=len(ps)):
        al,be,ga=(prod(p for p,mask in zip(ps,pattern) if mask>>i&1) for i in range(3))
        G=gcd(be,ga)
        b,e=be//G,ga//G
        for m in range(1,101,2):
            if gcd(m,R)>1: continue
            n=m*R
            for a,c in product(range(1,5),repeat=2):
                if gcd(a,c)>1: continue
                L=4*a*c
                for h in range(1,40,2):
                    if gcd(h,L*R)>1 or (al*m+G*h)%L or (b*m*a+e*c)%h: continue
                    d=(al*m+G*h)//L
                    v=(b*m*a+e*c)//h
                    if gcd(v,R)>1: continue
                    xyz=(R//al*a*c*d,R//be*c*d*v,n//ga*a*d*v)
                    verify(n,*xyz)
                    for p,mask in zip(ps,pattern):
                        vals=[valuation(z,p) for z in xyz]
                        assert mask==sum(1<<j for j,x in enumerate(vals) if x<max(vals))
                    assert 4*al*xyz[0]//R-al*m==G*h
                    old=by_m[m].setdefault(xyz,(pattern,h))
                    assert old==(pattern,h)
                    counts[int(gcd(d,R)>1)]+=1
    print("Composite checks, d a unit or nonunit modulo R",counts)
    assert all(counts)

def crt_checks():
    # The small modulus need not be a product of independent test periods.
    triples=[(1,1,1),(1,1,3),(1,2,1),(2,1,1),(1,2,3)]
    ells=(11,13,17)
    small=lcm(*(4*a*c*q for a,c,q in triples))
    period=small*prod(ells)
    scale=2*prod(ells)
    for branch in [0,1]:
        moments=[0,0,0,0]
        for r in range(small):
            probs,means={},{}
            for ell in ells:
                classes={}
                for a,c,q in triples:
                    if (a*r+c)%q or (ell*q+(1 if branch else r))%(4*a*c): continue
                    key=(-c*pow(a,-1,ell))%ell
                    assert key not in classes
                    classes[key]=1
                probs[ell]=classes
                means[ell]=len(classes)*(scale//(2*ell))
            center=sum(means.values())
            vals=[]
            for n in range(r,period,small):
                val=sum((n%ell in probs[ell])*(scale//2) for ell in ells)-center
                vals.append(val)
                for j in range(4): moments[j]+=val**(2*j+2)
            assert sum(vals)==0
            theory=sum(Fraction(len(probs[p])*(p-len(probs[p])),4*p*p) for p in ells)
            assert Fraction(sum(x*x for x in vals),len(vals)*scale**2)==theory
        print("CRT conditional mean and variance checked over",period,"residues for type",branch+1)
        for k,total in enumerate(moments,1):
            assert total <= period*(4*27*k)**k*scale**(2*k)

if __name__=="__main__":
    prime_checks()
    composite_checks()
    crt_checks()
