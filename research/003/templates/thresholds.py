from math import gcd
import sys
import numpy as np
from fractions import Fraction
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import coo_array

def rows(m,height,depth):
    C=height
    for r in range(m):
        for s in range(m):
            if gcd(m,r,s)>1:continue
            for a in range(1,depth+1):
                for i in [0] if a==1 else range(a):
                    v={}
                    for j in range(1-a,a):
                        h=i*j//a
                        for k in range(-h-1,C//a-h+2):
                            # offset i+eps
                            X=a*k+i*j
                            if X<0 or X==0 and j<=0:continue
                            X+=int(j>0)
                            if X>C:continue
                            u=(r*k+s*j)%m
                            if u not in v or v[u]>X:v[u]=X
                    yield tuple(sorted(v.items()))

def optimize(m,height,depth,intex=1):
    C=height; n=m*C
    a=[];b=[];c=[];d=[]
    def add(entries,rhs):
        for j,h in entries:
            a.append(len(d));b.append(j);c.append(float(h))
        d.append(rhs)
    for r in range(m):
        for j in range(C-1):
            add([(r*C+j,1),(r*C+j+1,-1)],0)
    sr=set(rows(m,C,depth))
    for row in sr:
        add([(r*C+j-1,1) for r,j in row],1)
    sizes=[]
    for g in range(1,C+1):
        if m%g==0:
            add([(r*C+j,-1) for r in range(0,m,g) for j in range(g)],1-m)
    for g in range(2,m+1):
        if m%g==0:
            add([(r*C,1) for r in range(m) if r%g],1)
    z=coo_array((c,(a,b)),shape=(len(d),n)).tocsc()
    out=milp(np.ones(n),constraints=LinearConstraint(z,d,np.inf),bounds=Bounds(0,1),integrality=intex,options={'time_limit':6})
    if out.x is None:
        print(m,C,depth,len(sr),'infeasible' if out.status==2 else 'unknown',flush=True)
        return
    U=out.x.reshape(m,C).sum(axis=1)
    print(m,C,depth,len(sr),out.status,round(out.fun,3),[round(float(x),2) for x in U],flush=True)

if __name__=="__main__":
    for m in range(2,int(sys.argv[1])+1):
        optimize(m,min(m,int(sys.argv[2])),int(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else 1)
