"""Exact search through balanced products of adjacent binomials.

Run from this directory with python3 balanced.py
Each certificate of a lower or upper bound uses integer arithmetic.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, gcd, prod
import argparse
from flint import fmpz_poly

X = fmpz_poly([0,1])

@lru_cache(maxsize=1024)
def binomial(a, sign):
    return 1+sign*X**a

def pair(base, step, r, gap, kind, swap=False):
    """Optionally exchange alternating pairs for reduced degree imbalance."""
    A=B=fmpz_poly([1])
    for i in range(r):
        b=base+i*step
        a=b+gap
        if swap and i%3==2:
            a,b=b,a
        sign=(-1,1,1 if i%2 else -1,1 if i%3 else -1)[kind]
        A=A*binomial(a,sign)
        B=B*binomial(b,sign)
    g=A.gcd(B)
    A=A//g
    B=B//g
    delta=A.degree()-B.degree()
    assert delta>0 and delta%2==0
    return A,B.left_shift(delta//2)

def graeffe(P):
    c=P.coeffs()
    return fmpz_poly(c[::2])**2-(fmpz_poly(c[1::2])**2).left_shift(1)

@lru_cache(maxsize=60)
def binoms(d):
    return tuple(comb(d,j) for j in range((d//2)+1))

@lru_cache(maxsize=60)
def power(m,a,b):
    return a**m,b**m

def compare(P,m,a,b):
    """Strict verdict on M(original) vs a/b through M(P)=M(original)^m."""
    d=P.degree()
    A,B=power(m,a,b)
    if P.height_bits()-1>=d + (A//B).bit_length():
        return 'above'
    c=P.coeffs()
    bound=binoms(d)
    if any(abs(c[j])*B>A*v for j,v in enumerate(bound)):
        return 'above'
    if (sum(abs(t) for t in c))*B<A:
        return 'below'
    return None

def assess(F,a=6,b=5):
    """Early Graeffe rejection. Only factor survivors."""
    assert F[0] in (-1,1) and F.leading_coefficient() in (-1,1)
    F,deflation=F.deflation()
    d=F.degree()
    assert d>0
    m=1
    H=F
    while m<4*d:
        if compare(H,m,a,b)=='above':
            return 'above',m,None
        H=graeffe(H)
        m*=2
    if compare(H,m,a,b)=='above':
        return 'above',m,None
    G=prod((f**e for f,e in F.factor()[1] if not f.is_cyclotomic()), start=fmpz_poly([1]))
    if G.degree()==0:
        return 'unit',m,None
    m=1
    H=G
    while m<=2**16:
        verdict=compare(H,m,a,b)
        if verdict:
            return verdict,m,G
        m*=2
        H=graeffe(H)
    return 'unknown',m,G

def search(lengths,width,steps,gaps,kinds,swaps):
    below=Counter()
    for r in lengths:
        counts=Counter()
        max_degree=0
        for base,step,gap,kind,swap in product(range(1,width+1),range(1,steps+1),range(1,gaps+1),range(kinds),range(swaps)):
            if gcd(gcd(base,step),gap)!=1:
                continue
            A,B=pair(base,step,r,gap,kind,swap)
            assert A.degree()>B.degree()
            for sign in (-1,1):
                F=A+sign*B
                max_degree=max(max_degree,F.degree())
                verdict,m,G=assess(F)
                counts[verdict]+=1
                if verdict in ('below','unknown'):
                    arg=(base,step,r,gap,kind,swap,sign)
                    if not below[str(G)]:
                        print('candidate',arg,verdict,m,G,flush=True)
                    below[str(G)]+=1
        print('r',r,'dmax',max_degree,'summary',dict(counts),flush=True)
    print('survivors',dict(below),flush=True)

if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument('--lengths',type=int,nargs='+',default=[4,6,8,10,12,16,20])
    arg.add_argument('--width',type=int,default=5)
    arg.add_argument('--steps',type=int,default=4)
    arg.add_argument('--gaps',type=int,default=2)
    arg.add_argument('--kinds',type=int,default=4)
    arg.add_argument('--swaps',type=int,default=2)
    opts=arg.parse_args()
    search(**vars(opts))
