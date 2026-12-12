"""Independent finite check with Arb root enclosures, direct two-variable substitution and FLINT factorization."""
from math import gcd
from collections import Counter
from flint import fmpz_poly,arb,ctx

ctx.prec=80
z=fmpz_poly([0,1])
L=z**10+z**9-z**7-z**6-z**5-z**4-z**3+z+1
H=z**18-z**17+z**16-z**15-z**12+z**11-z**10+z**9-z**8+z**7-z**6-z**3+z**2-z+1
def member(x,y):
    return x*(x+1)*y*y+(x*x+x+1)*y+(x+1)
def measure(poly):
    roots=poly.complex_roots()
    if sum(m for _,m in roots)!=poly.degree():
        raise ValueError(poly)
    bound=arb(abs(poly[poly.degree()]))
    for root,m in roots:
        bound*=abs(root).max(arb(1))**m
    return bound
def certify(poly):
    content,factors=poly.factor()
    if abs(content)!=1:
        raise ValueError(poly)
    label="unit"
    for factor,m in factors:
        if factor==z or any(not ((z**r-1)%factor) for r in range(1,101)):
            continue
        if label!="unit" or m!=1:
            raise ValueError((poly,factors))
        if factor in [L,L(-z)]:
            label="L"
        elif factor in [H,H(-z)]:
            label="H"
        else:
            raise ValueError((poly,factor))
    return label

if __name__=="__main__":
    print("L",measure(L))
    print("H",measure(H))
    counts=Counter()
    nextbest=arb(10)
    total=0
    for a in range(32):
        for b in range(a,64-a):
            if gcd(a,b)!=1:
                continue
            for s in (-1,1):
                for t in (1,-1):
                    total+=1
                    p=member(s*z**a,t*z**b)
                    m=measure(p)
                    if 100*m>119:
                        counts[">1.19"]+=1
                        if m<nextbest:
                            nextbest=m
                            best=(a,b,s,t)
                        continue
                    label=certify(p)
                    counts[label]+=1
                    print((a,b,s,t),label,m,flush=True)
    print(total,counts)
    print("smallest M>1.19",best,nextbest)
