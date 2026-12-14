"""Enumerate rational nearest-neighbour recurrences whose scaled subleading and leading determinants are integral."""
from itertools import product
from math import lcm
from collections import Counter
import sys
def setM(m):
    global vals,S,SS,h,limit,multiples
    vals=tuple(k for k in range(-m,m+1) if k)
    h=lcm(*range(1,m+1))
    S=h**2
    SS=S**2
    limit=m
def nextlayer(hst):
    # kth entry indexed by m, n=k-m. a_0n=0, c_m0=0.
    p,t,D=hst[-1]
    d=hst[-2][2]
    k=len(t)-1
    E=[]
    for i in range(k):
        dt=t[i+1]-t[i]
        val,rem=divmod(dt*D[i]*D[i+1],S*d[i])
        if rem!=0 or not (1<=abs(val)<=limit): return
        E.append(val)
    def ac(i):
        # 0 < i < k
        return S*(E[i]*d[i-1]+E[i-1]*d[i])//(D[i]*D[i])
    def ti(i,u,v):
        # t_{i+1, k-i}
        val,rem=divmod((u-v)*S,t[i+1]-t[i])
        if rem: return None
        a=t[i]+t[i+1]-p[i]-val
        if a*E[i]%S: return None
        return a
    C=[0]+[ac(i) for i in range(1,k)]+[0]
    T=[0]*k
    for i in range(1,k-1):
        a=ti(i,C[i],C[i+1])
        if a is None:return
        T[i]=a
        if i>=2:
            val,rem=divmod((a-T[i-1])*E[i-1]*E[i],S*D[i])
            if rem or not (1<=abs(val)<=limit):return
    def side(right):
        i=k-1 if right else 0
        j=k if right else 0
        for B in vals:
            ac0=S*B*d[i]//(D[j]*D[j])
            a=ti(i,C[k-1],ac0) if right else ti(i,ac0,C[1])
            if a is None:continue
            if k>=3:
                l=k-2 if right else 1
                val,rem=divmod((a-T[l])*E[i]*E[l],S*D[k-1 if right else 1])
                if rem or not (1<=abs(val)<=limit):continue
            for H in vals:
                delta,rem=divmod(S*H*D[j],B*E[i])
                if rem:continue
                t0=a+delta if right else a-delta
                if t0*B%S==0:yield B,a,t0
    if k==1:
        for B,F in product(vals, repeat=2):
            a=ti(0,S*B*d[0]//D[0]**2,S*F*d[0]//D[1]**2)
            if a is None:continue
            for H,G in product(vals,repeat=2):
                dl,r=divmod(S*H*D[0],B*E[0])
                dr,u=divmod(S*G*D[1],F*E[0])
                if r or u or (a-dl)*B%S or (a+dr)*F%S:continue
                yield hst+[(t,(a-dl,a,a+dr),(B,*E,F))]
        return
    for (B,a,L),(F,b,R) in product(side(0),side(1)):
        if k==2:
            val,r=divmod((b-a)*E[0]*E[1],S*D[1])
            if r or not (1<=abs(val)<=limit):continue
        yield hst+[(t,(L,a,*T[1:-1],b,R),(B,*E,F))]
def allinit():
    for A in range(1,limit+1):
        for B in range(A,limit+1):
            for l in range(A):
                t1=l*S//A
                for D in range(1,limit+1):
                    t0=t1-S*D//(A*B)
                    if t0*B%S: continue
                    yield [((),(0,),(1,)),((0,),(t0,t1),(B,A))]
if __name__=='__main__':
    setM(int(sys.argv[1]))
    nmax=int(sys.argv[2])
    cnt=Counter()
    def dfs(h):
        n=len(h)-1
        cnt[n]+=1
        if cnt[n]==1:
            p,t,D=h[-1]
            print(n,'delta', tuple((x-y)/S for x,y in zip(t[1:],t[:-1])), D,flush=True)
        if n>=nmax:
            for p,t,D in h:
                print(tuple(x/S for x in t),D)
            print(cnt)
            sys.exit(0)
        for H in nextlayer(h):
            dfs(H)
    for h in allinit():
        dfs(h)
    print(cnt)
