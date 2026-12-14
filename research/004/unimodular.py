"""Enumerate integral nearest-neighbour recurrences with unimodular mixed Hankel determinants."""
from itertools import product
from collections import Counter
import sys
def nextlayer(h):
    # kth entry indexed by m, n=k-m. a_0n=0, c_m0=0.
    m0,t,a,c=h[-1]
    k=len(t)-1
    mid=[]
    for i in range(k):
        x=t[i]+t[i+1]-m0[i]-(a[i]+c[i]-a[i+1]-c[i+1])*(t[i+1]-t[i])
        if i and abs(x-mid[-1])!=1:
            return
        mid.append(x)
    for L,R in product((1,-1),repeat=2):
        T=(mid[0]-L,*mid,mid[-1]+R)
        A=(0,)+tuple(a[i]*(T[i+1]-T[i])*(t[i]-t[i-1]) for i in range(1,k+1))
        C=tuple(c[i]*(T[i+1]-T[i])*(t[i+1]-t[i]) for i in range(k))+(0,)
        for X,Y in product((1,-1),repeat=2):
            yield h+[(t,T,A+(X,),(Y,)+C)]
def allinit():
    for X,Y in product((1,-1),repeat=2):
        yield [((0,),(-1,0),(0,X),(Y,0))]
if __name__=='__main__':
    nmax=int(sys.argv[1])
    cnt=Counter()
    def dfs(h):
        n=len(h)
        cnt[n]+=1
        if n>max([k for k in cnt if k<n] or [0]) and cnt[n]==1:
            p,t,a,c=h[-1]
            print(n,'delta', ''.join('+' if x>y else '-' for x,y in zip(t[1:],t[:-1])),t,flush=True)
        if n>=nmax:
            for p,t,a,c in h:
                print(t,a,c)
            sys.exit(0)
        for H in nextlayer(h):
            dfs(H)
    for h in allinit():
        dfs(h)
    print(cnt)
