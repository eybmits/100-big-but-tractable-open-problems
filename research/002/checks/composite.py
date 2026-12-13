"""Finite tests of the coding identity and centered CRT model. Small scales only."""
from itertools import product
from math import gcd,lcm,prod
from fractions import Fraction

def patterns(P):
    for bits in product(range(7),repeat=len(P)):
        A,B,C=[prod(p for p,b in zip(P,bits) if b>>i&1) for i in range(3)]
        G=gcd(B,C)
        yield bits,(A,B,C,G,B//G,C//G)

def valuation(n,p):
    x=0
    while n%p==0:
        n//=p
        x+=1
    return x

def verify(P,K,t,m,bits,data,a,c,h,d,v):
    A,B,C,G,b,e=data
    R=prod(P)
    n=t*R*m
    assert gcd(2*K,m*R)==gcd(R,m*a*c*h*v)==1
    assert h*v==b*m*a+e*c and K*a*c*d==A*m+G*h
    x=t*R//A*a*c*d
    y=t*R//B*c*d*v
    z=n//C*a*d*v
    assert K*x*y*z == n*(y*z+x*z+x*y)
    assert K*A*x==(A*m+G*h)*t*R
    for p,s in zip(P,bits):
        vals=[valuation(a0,p) for a0 in (x,y,z)]
        assert sum(1<<i for i in range(3) if vals[i]<max(vals))==s
    return x,y,z

def coding():
    n=shared=0
    for K in (1,2,3,4,5,6,12,15):
        P=tuple(p for p in (3,5,7,11,13) if gcd(K,p)==1)[:3]
        R=prod(P)
        for m in range(1,161,2):
            if gcd(m,K*R)>1:
                continue
            seen=set()
            for bits,data in patterns(P):
                A,B,C,G,b,e=data
                for h in (1,2,3,4,5,7,11):
                    if gcd(h,R)>1 or (A*m+G*h)%K or (b*m+e)%h:
                        continue
                    d=(A*m+G*h)//K
                    v=(b*m+e)//h
                    if gcd(v,R)>1:
                        continue
                    triple=verify(P,K,2*K,m,bits,data,1,1,h,d,v)
                    assert triple not in seen
                    seen.add(triple)
                    n+=1
                    shared+=int(gcd(d,R)>1)
    print('Codes for 8 numerators',n,'of which shared d,R',shared)

def check_centers():
    P=(3,5)
    R=prod(P)
    K=4
    primes=(11,13)
    # All weights phi(L)/L are 1/2. Work throughout with twice the weighted count.
    params=[(a,c,q,4*a*c) for a,c,q in product((1,2),(1,2),(1,7)) if gcd(a,c)==1 and q<4*a*c]
    M=lcm(*(L*q*R for a,c,q,L in params))
    H=prod(primes)
    count=trials=shared=local=0
    for bits,data in patterns(P):
        A,B,C,G,b,e=data
        for m,q in product((1,11,121),(1,7)):
            W=Fraction(sum(gcd(j,m)==1 for j in range(m)),m)
            for p in P:
                W*=Fraction(p-1-int((b*e)%p!=0),p)
            for a in (1,2,4):
                obs=sum(gcd(c,m*R)==1 and (b*m*a+e*c)%q==0 and gcd(b*m*a+e*c,R)==1 for c in range(1,m*q*R+1))
                assert obs==W*m*R
                local+=1
        for residue in range(1,M+1):
            small=[]
            nu=[]
            for ell in primes:
                items=[(a,c,q,ell,L) for a,c,q,L in params if (b*residue*a+e*c)%q==0 and (A*residue+G*ell*q)%L==0 and gcd(b*residue*a+e*c,R)==1]
                small.append(items)
                nu.append(Fraction(len(items),ell))
            total=total2=0
            ok=gcd(residue,2*R)==1
            for m in range(residue,residue+H*M,M):
                seen=set()
                hits=0
                for items in small:
                    used=False
                    for a,c,q,ell,L in items:
                        if (b*m*a+e*c)%ell:
                            continue
                        assert not used
                        used=True
                        hits+=1
                        if ok:
                            h=q*ell
                            d=(A*m+G*h)//L
                            v=(b*m*a+e*c)//h
                            triple=verify(P,K,1,m,bits,data,a,c,h,d,v)
                            assert triple not in seen
                            seen.add(triple)
                            count+=1
                            shared+=int(gcd(d,R)>1)
                total+=hits
                total2+=hits*hits
                trials+=1
            assert total==H*sum(nu)
            assert total2==H*(sum(nu)**2+sum(p*(1-p) for p in nu))
    print('Prime-local counts',local,'CRT trials',trials,'eligible hits',count,'shared d,R',shared)

if __name__=='__main__':
    coding()
    check_centers()
