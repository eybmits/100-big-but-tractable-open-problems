"""Check finite integer moment prefixes subject to bounds on nonzero mixed Hankel determinants."""
import sys
from collections import Counter
from itertools import product
def H(a,b,m,n):
    k=m+n
    M=[list(a[i:i+k]) for i in range(m)]+[list(b[i:i+k]) for i in range(n)]
    assert all(len(row)==k for row in M)
    # Bareiss elimination, pivoting in rows.
    d=s=1
    for i in range(k-1):
        if not M[i][i]:
            for j in range(i+1,k):
                if M[j][i]:
                    M[i],M[j]=M[j],M[i]
                    s=-s
                    break
            else:return 0
        z=M[i][i]
        for j in range(i+1,k):
            x=M[j][i]
            for l in range(i+1,k):
                M[j][l]=(z*M[j][l]-x*M[i][l])//d
        d=z
    return s*M[-1][-1]
def choices(a,b,m,n):
    base=H(a+(0,),b,m,n)
    step=H(a,b,m-1,n)*(-1)**n
    assert step
    for y in vals:
        extra,r=divmod(y-base,step)
        if r==0:yield a+(extra,)
def initial():
    # Normalise with signs and swapping, x -> -x, integral translation.
    for u in range(1,limit+1):
        for v in range(u,limit+1):
            for i in range(u):
                for j in range(1,limit+1):
                    l,r=divmod(j+i*v,u)
                    if r==0:yield (u,i),(v,l)
def solve(a,b,k):
    # All determinant shells <= k are legal, and both streams end at index 2k-2.
    if not all(H(a,b,m,k+1-m) in vals for m in range(2,k)):return
    cnt[k]+=1
    if cnt[k]==1:
        print('first prefix',k,a,b,flush=True)
    if k>=maxshell:
        print(cnt)
        sys.exit()
    if k>=4 and not all(H(a,b,m,k+2-m) in vals for m in range(4,k-1)):return
    def extend(x,y):
        for u in choices(x,y,k,1):
            if k>=5 and H(u,y,k-1,3) not in vals:continue
            for v in choices(u,y,k+1,0):
                if k>=4 and H(v,y,k,2) not in vals:continue
                yield v
    for A,B in product(extend(a,b),extend(b,a)):
        solve(A,B,k+1)
if __name__=='__main__':
    limit=int(sys.argv[1])
    maxshell=int(sys.argv[2])
    vals=frozenset(v for v in range(-limit,limit+1) if v)
    cnt=Counter()
    for a,b in initial():
        for A,B in product(choices(a,b,2,0),choices(b,a,2,0)):
            solve(A,B,2)
    print(cnt)
