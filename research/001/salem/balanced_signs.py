"""Exhaustive aligned and reversed sign variants of balanced.py."""
from balanced import X, fmpz_poly, binomial, assess, Counter, gcd, product
import argparse

def run(r, width=6, steps=4, gaps=2):
    counts=Counter()
    survivors=Counter()
    degree=0
    for b,s,g in product(range(1,width+1),range(1,steps+1),range(1,gaps+1)):
        if gcd(gcd(b,s),g)!=1 or (g*r)%2:
            continue
        for signs in product((-1,1), repeat=r):
            A=fmpz_poly([1])
            for i,h in enumerate(signs):
                A=A*binomial(b+s*i+g,h)
            for rev in (0,1):
                B=fmpz_poly([1])
                for i,h in enumerate(signs[::-1] if rev else signs):
                    B=B*binomial(b+s*i,h)
                common=A.gcd(B)
                A1=A//common
                B1=(B//common).left_shift(g*r//2)
                for sign in (-1,1):
                    F=A1+sign*B1
                    degree=max(degree,F.degree())
                    verdict,m,G=assess(F)
                    counts[verdict]+=1
                    if verdict in ('below','unknown'):
                        if not survivors[str(G)]:
                            print('example',r,b,s,g,signs,rev,sign,verdict,m,G,flush=True)
                        survivors[str(G)]+=1
    print('summary',r,degree,dict(counts),dict(survivors),flush=True)

if __name__=="__main__":
    args=argparse.ArgumentParser()
    args.add_argument('--lengths',type=int,nargs='+',default=[3,4,5,6,7,8])
    opts=args.parse_args()
    for r in opts.lengths:
        run(r)
