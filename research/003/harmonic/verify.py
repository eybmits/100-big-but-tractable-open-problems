"""Exact signed Fourier law verification using only the Python standard library."""
from fractions import Fraction as F
from math import factorial
from functools import lru_cache
from itertools import combinations_with_replacement
from pathlib import Path
import sys,json
q,n,A=json.loads(Path(sys.argv[1]).read_text())
assert q%2 and n>=3
assert all(a==sorted(a) and len(a)==n and 0<=a[0] and 2*a[-1]<q and (a[0]+1)*(n+1)<q and isinstance(w,int) and w>0 for a,w in A)
piup=F(3141593,10**6)
scale=10**8
low=[]
for j in range(q):
    x=2*piup*min(j,q-j)/q
    assert x < F(3141592,10**6)
    low.append(int((sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(12))*scale)//1))
@lru_cache(maxsize=None)
def hist(k,a):
    if not k:return (1,)+(0,)*(q-1)
    r=[0]*q
    for i,x in enumerate(a):
        s=hist(k[:-1],a[:i]+a[i+1:])
        t=k[-1]*x
        for b in range(q):
            r[b]+=s[(b+t)%q]+s[(b-t)%q]
    return tuple(r)
M=(2**n)*factorial(n)*sum(w for _,w in A)
m=M*scale
num=0
for k in combinations_with_replacement(range(q//2+1),n):
    H=[0]*q
    for a,w in A:
        for i,v in enumerate(hist(k,tuple(a))):H[i]+=v*w
    assert sum(H)==M
    if k[-1]==0:continue
    if k[-2]==0 or k[-3]==0 and k[-1]==k[-2]:
        assert len(set(H))==1
    else:
        num+=1
        L=sum(u*v for u,v in zip(H,low))
        assert L>0,(k,L)
        m=min(m,L)
print('masses',len(A),'total',sum(w for _,w in A),'classes',num,'minimum lower bound',F(m,M*scale))
