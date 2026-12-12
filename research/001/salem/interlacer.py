"""Enumerate a finite Salem test set and search exact integer interlacers.

Python 3.10+ and python-flint. Run from this directory with
  python3 interlacer.py
The default set contains all reciprocal degree 4 to 16 ternary monic Salem
polynomials of measure below 3/2. Irreducibility and root tests are exact.
"""
from flint import fmpz_poly, fmpz_mat
from itertools import product
from math import comb
from collections import Counter
import argparse

X = fmpz_poly([0,1])

def cheby(r):
    C = [fmpz_poly([2]), X]
    while len(C) <= r:
        C.append(X * C[-1] - C[-2])
    return C

def gram(m, n, w=(1,)):
    """Hankel matrix for the positive measure tilted by sum w[i] x^i."""
    return fmpz_mat([[sum(a * m[s + t + j] for j, a in enumerate(w))
                      for t in range(n)] for s in range(n)])

def positive(m):
    """False if these moments violate necessary positivity on (-2,13/6)."""
    t = len(m)-1
    n = t//2
    if t % 2:
        return (gram(m,n+1,(2,1)).det()>0 and gram(m,n+1,(13,-6)).det()>0)
    return (gram(m,n+1).det()>0 and gram(m,n,(26,1,-6)).det()>0)

def interlacer(p,h,cap=(3,2)):
    """Produce q if there is an integer interlacer with leading coefficient h."""
    r = p.degree()
    poly = list(map(int,p.coeffs()))
    def visit(m,c):
        j = len(m)
        if j==r:
            e = list(m)
            for k in range(r-1):
                e.append(-sum(poly[i]*e[k+i] for i in range(r)))
                if not positive(e): return None
            # m_j are the coefficients of z^(-j-1) in q(z)/p(z).
            q = fmpz_poly([sum(poly[k+u+1]*m[u] for u in range(r-k))
                           for k in range(r)])
            return q
        a,b = cap
        bound = h*(a**(2*j)+b**(2*j))//((a*b)**j)
        origin = sum(comb(j,t)*c[j-2*t] for t in range(1,(j+1)//2))
        if j%2==0:
            origin += h*comb(j,j//2)
        for v in sorted(range(-bound,bound+1),key=abs):
            mm = m+[origin+v]
            if not positive(mm):
                continue
            result = visit(mm,c+[v])
            if result is not None:
                return result
        return None
    return visit([h],[2*h])

def classify(P,p):
    """Positive definite trace matrices check reality and the lower endpoint.

    The upper endpoint >2 is unique iff the signature jump in the interval
    is one. Test this by checking that (2-x)H has exactly one negative
    eigenvalue via the characteristic polynomial and Descartes' rule.
    """
    r = p.degree()
    if p(2)>=0 or p(-2)*(-1)**r<=0:
        return False
    if sum(e for _,e in p.factor()[1])!=1:
        return False
    s = [r]
    coeff = list(map(int,p.coeffs()))
    for j in range(1,2*r):
        t = -sum(coeff[r-i]*s[j-i] for i in range(1,min(j,r+1)))
        if j<=r: t-=j*coeff[r-j]
        s.append(t)
    for n in range(1,r+1):
        for tilt in [(1,), (2,1), (13,-6)]:
            if gram(s,n,tilt).det()<=0: return False
    e = [int(a) for a in gram(s,r,(-2,1)).charpoly().coeffs() if a]
    if sum(a*b<0 for a,b in zip(e,e[1:]))!=1:
        return False
    # For r>=2, the trace field is totally real with embeddings inside (-2,2).
    # Thus x^2-tx+1 is irreducible over it. Verify as an extra check.
    assert sum(e for _,e in P.factor()[1])==1
    return True

def candidates(r):
    C=cheby(r)
    for interior in product((-1,0,1), repeat=r):
        P=fmpz_poly([1]+list(interior[1:][::-1])+list(interior)+[1])
        p=C[r]+interior[0]+sum(interior[i]*C[i] for i in range(1,r))
        if classify(P,p):
            yield P,p

if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument('--max-r',type=int,default=8)
    arg.add_argument('--max-h',type=int,default=2)
    a=arg.parse_args()
    for r in range(2,a.max_r+1):
        results=Counter()
        for P,p in candidates(r):
            for h in range(1,min(a.max_h,r-1)+1):
                q=interlacer(p,h)
                if q is not None:
                    label=h
                    break
            else:
                q=p.derivative()
                label=r if r<=a.max_h+1 else '>'+str(a.max_h)
            if not results[label]:
                print("ex",2*r,label,"P",P,"p",p,"q",q,flush=True)
            results[label]+=1
        print("summary",2*r,dict(results),flush=True)
