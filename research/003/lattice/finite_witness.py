"""Small exact witnesses for the signed Fourier relaxation. No packages required."""
from itertools import combinations
from math import gcd

def witness(q, v, r):
    assert all(gcd(x,q)==1 for x in v)
    assert all((x+y)%q and (x-y)%q for x,y in combinations(v,2))
    hits=[]
    for a in range((q+1)//2):
        hit=min(min((a*x)%q,(-a*x)%q) for x in v)
        assert hit<=r
        hits.append(hit)
    print(q,v,r,hits)

if __name__=="__main__":
    witness(13,(1,3,4),2)
    witness(29,tuple(pow(4,k,29) for k in range(7)),2)
