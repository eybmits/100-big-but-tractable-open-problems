"""Finite pentanomial check, using direct Arb enclosures and FLINT factorization."""
from check_boyd import z,measure,gcd,Counter,arb,certify

def member(a,b,A,B):
    return z**(2*b)+1+A*(z**(a+b)+z**(b-a))+B*z**b

if __name__=="__main__":
    best={}
    counts=Counter()
    nextbest=arb(10)
    for a in range(1,32):
        for b in range(a+1,64-a):
            if gcd(a,b)!=1:
                continue
            for A in (-1,1):
                for B in (-3,-2,-1,1,2,3):
                    p=member(a,b,A,B)
                    v=measure(p)
                    if 100*v>119:
                        counts[">119"]+=1
                        if v<nextbest:
                            nextbest=v
                            best=(a,b,A,B)
                    else:
                        label=certify(p)
                        counts[label]+=1
                        print((a,b,A,B),label,p.factor(),flush=True)
        if a%4==0:
            print("through",a,counts,flush=True)
    print(sum(counts.values()),counts)
    print(best,nextbest)
