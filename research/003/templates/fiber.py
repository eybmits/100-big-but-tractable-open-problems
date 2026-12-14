"""Exact search for product-like templates p[1,k] with q−1−k unit fibers."""
from cover import *
from math import gcd
from collections import Counter
import sys

def grid(q,p,k,M):
    A=tuple(range(p,p*(k+1),p))
    B=tuple(w for w in range(1,M+1) if w%p)
    assert max(A)<=M
    covermap={}
    for t in times(M):
        a,b=t
        if any(bad(a,b,v,q) for v in A):
            continue
        row=hits(t,B,q)
        covermap.setdefault(row,t)
        if not row:
            return {():t}
    return covermap

def solve(q,p,k,M,limit=100000):
    cov=grid(q,p,k,M)
    rows=sorted(cov,key=lambda x:(len(x),x))
    universe=(1<<len(rows))-1
    dom=set().union(*rows)
    cover={v:0 for v in dom}
    rowmask=[]
    for i,row in enumerate(rows):
        rowmask.append(sum(1<<v for v in row))
        for v in row:
            cover[v]|=1<<i
    def bits(x):
        while x:
            y=x&-x
            yield y.bit_length()-1
            x-=y
    calls=0
    def search(uncovered,avail,slots):
        nonlocal calls
        calls+=1
        if calls>limit: raise TimeoutError
        if not uncovered: return []
        if not slots: return None
        used=0
        packing=0
        best=None
        for i in bits(uncovered):
            vset=avail&rowmask[i]
            if not vset: return None
            if best is None or vset.bit_count()<best.bit_count():
                best=vset
            if not (vset&used):
                used|=vset
                packing+=1
                if packing>slots: return None
        for v in sorted(bits(best),key=lambda v:-(cover[v]&uncovered).bit_count()):
            avail^=1<<v
            rest=search(uncovered&~cover[v],avail,slots-1)
            if rest is not None: return [v]+rest
        return None
    try:
        ans=search(universe,sum(1<<v for v in dom),q-1-k)
        if ans is not None:
            vlist=sorted(ans+list(range(p,p*(k+1),p)))
            assert len(vlist)<=q-1 and not witnesses(vlist,q)
            ans=vlist
    except TimeoutError:
        ans="timeout"
    print(q,p,k,M, "rows",len(rows), "short",len(rows[0]), "nodes",calls,"answer",ans,flush=True)

if __name__=="__main__":
    for q in map(int,sys.argv[1:]):
        for M in (3*q,6*q,10*q):
            solve(q,2,(q-1)//2,M)
