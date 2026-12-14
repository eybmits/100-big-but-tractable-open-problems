"""Enumerate exact nearest half-lattice points after diagonal scaling."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd

def contenders(v, alpha=None):
    if alpha is None:
        alpha=[Q(1)]*len(v)
    mids=[Q(1,2*x) for x in v]
    prev=0
    best=None
    winners=[]
    for end in sorted({Q(k,x) for x in v for k in range(1,x+1)}):
        t=sum(a*m for a,m in zip(alpha,mids))/sum(alpha)
        if prev<t<end:
            obj=sum(a*(t-m)**2 for a,m in zip(alpha,mids))
            if best is None or obj<=best:
                if best is None or obj<best:
                    winners.clear()
                best=obj
                D=min(min(x*(Q(1,2*x)+sgn*(t-m)) for sgn in (-1,1)) for m,x in zip(mids,v))
                stretched=min((Q(1,x)+Q(1,y)-2*abs(p-q))/(2*(Q(1,x)+Q(1,y))) for p,x in zip(mids,v) for q,y in zip(mids,v))
                winners.append((t,D,stretched,tuple(mids)))
        for i,x in enumerate(v):
            if (end*x).denominator==1:
                mids[i]+=Q(1,x)
        prev=end
    return winners

if __name__=="__main__":
    for n in range(2,10):
        for v in combinations(range(1,18),n):
            if gcd(*v)!=1: continue
            winners=contenders(v)
            if max(b[2] for b in winners)<Q(1,n+1):
                print("failure",v,"target",Q(1,n+1),"states",winners[:2])
                break
        else: print(n,"passed")
