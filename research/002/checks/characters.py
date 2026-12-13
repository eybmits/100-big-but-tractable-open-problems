"""Exact cluster and arithmetic checks of fixed-shift obstructions."""
from collections import Counter
from itertools import product, combinations_with_replacement
from math import gcd, lcm, prod, isqrt

def factors(x):
    out=[]
    k=2
    while k*k<=x:
        while x%k==0:
            x//=k
            out.append(k)
        k+=1
    return out+([x] if x>1 else [])

def divisors_squared(facs):
    ans=[1]
    for q,a in Counter(facs).items():
        ans=[d*q**i for i in range(2*a+1) for d in ans]
    return ans

def table(d,vals):
    v=[x for x in vals if x]
    n=len(v)
    if d in (2,4): return not v
    if d==6: return n==2 and all(x in (1,5) for x in v)
    if d==8: return not v or (n==2 and v[0]%2 and v[1] in (v[0],8-v[0]))
    if d!=10: return False
    if n==2: return all(gcd(x,10)==1 for x in v)
    if n==4: return gcd(v[0],10)==1 and all(x in (v[0],10-v[0]) for x in v)
    if n==3:
        for i,w in enumerate(v):
            if w%2==0 and all(x in ((5+2*w)%10,(5-2*w)%10) for j,x in enumerate(v) if i!=j):
                return True
    return False

def characters(c):
    pp=[q**a for q,a in Counter(factors(c)).items()]
    units=[a for a in range(c) if gcd(a,c)==1]
    logs=[]
    for m in pp:
        n=sum(gcd(a,m)==1 for a in range(m))
        for g in range(2,m):
            t={pow(g,j,m):j for j in range(n)}
            if len(t)==n and gcd(g,m)==1:
                logs.append(t)
                break
    assert len(logs)==len(pp)
    h=lcm(*(len(t) for t in logs))
    chars=[]
    for v in product(*(range(len(t)) for t in logs)):
        acc={a:sum(k*t[a%m]*(h//len(t)) for k,m,t in zip(v,pp,logs))%h for a in units}
        j=gcd(h,*acc.values())
        if acc[c-1]==h//2:
            chars.append((h//j,{k:w//j for k,w in acc.items()}))
    assert len(chars)*2==len(units)
    return units,chars

def check_primes():
    stats=Counter()
    primes=[p for p in range(73,100001,24) if all(p%d for d in range(2,isqrt(p)+1))]
    pair={11:(2,6),23:(5,14)}
    examples=[]
    for c in range(3,64,4):
        G,chars=characters(c)
        Q={a*a%c for a in G}
        for p in primes:
            for i,V in enumerate(((p+c)//4,(p*c+1)//4)):
                facs=factors(V)+([p] if i==0 else [])
                N=prod(facs)
                target=(-N)%c
                residues={d%c for d in divisors_squared(facs)}
                bad=target not in residues
                vals=[q%c for q in facs]
                rows=any(table(d,[chi[q] for q in vals]) for d,chi in chars if d<=10)
                assert not rows or bad
                stats['tests']+=1
                if c in pair:
                    a,b=pair[c]
                    exceptional=sorted(q%c for q in factors(V//((c+1)//4)) if q%c!=1)
                    assert bad==(all(x in Q for x in exceptional) or exceptional==[a,b] or (i==0 and exceptional in ([a],[b])))
                if c==15:
                    assert bad==all(q in (1,2,4,8) for q in vals)
                if not bad: continue
                stats["failures"]+=1
                H=[a for a in G if {a*d%c for d in residues}==residues]
                d=len(G)//len(H)
                r=sum(q not in H for q in vals)
                assert rows or d>10
                assert r<=d//2-1-(d%4==0)
                visible=any(chi[target] not in {chi[d] for d in residues} for _,chi in chars)
                if not visible:
                    stats["invisible"]+=1
                    assert d>=16 and (d!=16 or r<=4)
                    if c==51 and (p,i) in ((18121,0),(93481,1)):
                        assert set(G)-{r*pow(N,-1,c)%c for r in residues}=={35,50}
                        assert H==[1,16] and d==16
                        examples.append((p,i))
    assert len(examples)==2
    print("Fixed shifts",dict(stats),examples)

def check_rank():
    counts=Counter()
    for r in (2,3,4):
        for signs in product((-1,1),repeat=2*r):
            A={(0,)* (1+r)}
            for j,s in enumerate(signs):
                g=(1,)+tuple(s if i==j//2 else 0 for i in range(r))
                A={tuple((a+k*b)%(2 if i==0 else 3) for i,(a,b) in enumerate(zip(x,g))) for x in A for k in (-1,0,1)}
            assert (1,)+(0,)*r not in A and len(A)==2*3**r-1
            counts[r]+=1
    print("Rank sign patterns",dict(counts))

if __name__=="__main__":
    check_primes()
    check_rank()
