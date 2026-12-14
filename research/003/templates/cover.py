"""Finite hitting formulation of strict lonely-runner violations."""
from math import gcd
from fractions import Fraction

def bad(a,b,v,q):
    r = (a*v) % b
    return q*min(r,b-r) < b

def hits(t, speeds, q):
    a,b=t
    return tuple(v for v in speeds if bad(a,b,v,q))

def endpoints(speeds, q):
    return ((q*j+1,q*v) for v in speeds for j in range(v))

def witnesses(speeds, q):
    return sorted({Fraction(a,b) for a,b in endpoints(speeds,q) if not hits((a,b), speeds,q)})

def times(M):
    for b in range(2,2*M+1):
        for a in range(1,b//2+1):
            if gcd(a,b)==1:
                yield a,b

def score(speeds):
    return max((min(Fraction(min((a*v)%b,(-a*v)%b),b) for v in speeds),Fraction(a,b)) for a,b in times(max(speeds)))

def kernel(M,q,subset=None):
    domain=range(1,M+1) if subset is None else subset
    rows={}
    for t in times(M):
        row=hits(t,domain,q)
        rows.setdefault(row,t)
    out={}
    pivot={}
    for row in sorted(rows,key=lambda x:(len(x),x)):
        mask=sum(1<<v for v in row)
        if any(s&mask==s for i in row for s in pivot.get(i,())):
            continue
        out[row]=rows[row]
        if not row:
            return out
        pivot.setdefault(row[0],[]).append(mask)
    return out

def relax(M,q,sparse=True,integral=False,limit=15):
    import numpy as np
    from scipy.sparse import coo_array
    from scipy.optimize import linprog
    kernel_rows=kernel(M,q) if sparse else {hits(t,range(1,M+1),q):t for t in times(M)}
    idx=[(i,v-1) for i,row in enumerate(kernel_rows) for v in row]
    A=coo_array((-np.ones(len(idx)),tuple(zip(*idx))),shape=(len(kernel_rows),M)).tocsc()
    res=linprog(np.ones(M),A,-np.ones(len(kernel_rows)),integrality=int(integral),options={'time_limit':limit,'threads':1})
    return kernel_rows,res

if __name__=="__main__":
    from collections import Counter
    import sys
    for q in map(int,sys.argv[1:]):
        for d in (2,3,4,5,6):
            M=q*d
            rows,res=relax(M,q)
            print(q,M,len(rows),Counter(map(len,rows)),res.fun,flush=True)
