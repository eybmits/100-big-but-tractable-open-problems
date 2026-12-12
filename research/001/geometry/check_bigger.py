"""Independent integer check by cubic rather than binary polynomial powering."""
from math import gcd
from time import monotonic
from collections import Counter
from flint import fmpz_poly

x=fmpz_poly([0,1])
THRESHOLDS=[(119**n,100**n) for n in (3,9,27,81,243,729,2187)]
def large(p):
    d=p.degree()
    for num,den in THRESHOLDS:
        v=p.coeffs()
        a,b,c=(fmpz_poly(v[i::3]) for i in range(3))
        p=a**3+x*(b**3-3*a*b*c+x*c**3)
        if p.degree()!=d:
            raise ValueError("degree")
        # A coefficient of m bits has absolute value at least 2**(m-1).
        if (den << (p.height_bits()-1)) > (num << d):
            return True
    return False

def check(p):
    if large(p):
        return "large"
    content,factors=p.factor()
    if abs(content)!=1 or not all(f.is_cyclotomic() for f,e in factors):
        raise ValueError((p,content,factors))
    return "unit"

if __name__=="__main__":
    counts=Counter()
    start=monotonic()
    for m in range(2,150):
        xm=x**m
        for a in range(1,m):
            if gcd(m,a)>1:
                continue
            left=x**(m-a)
            right=x**(m+a)
            for A in [-4,-3,-2,2,3,4]:
                for sign in [-1,1]:
                    base=xm*xm+sign+A*(right+sign*left)
                    for B in ([0] if sign==-1 else range(-7,8)):
                        label=check(base+B*xm)
                        counts[label]+=1
                        if label!="large":
                            print((m,a,A,B,sign),label,flush=True)
        if m%10==0 or m==149:
            print(m,counts,monotonic()-start,flush=True)
