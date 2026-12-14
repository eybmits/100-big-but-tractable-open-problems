"""Search restricted support, check independent exact interval unions."""
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import subprocess,sys
D=Path(__file__).resolve().parent

def strict(V,q):
    intervals=sorted((Fraction(q*k-1,q*v),Fraction(q*k+1,q*v))
                   for v in V for k in range(v+1))
    reach=0
    for a,b in intervals:
        if a>=reach:return False
        reach=max(reach,b)
        if reach>1:return True
    return False

def run(a,b,C,P,limit,m=1,order=0,e=-1):
    args=list(map(str,[a,b,C,P,limit,m,order,e]))
    status={}
    with subprocess.Popen([str(D/'tower'),*args],stdout=subprocess.PIPE,text=True) as proc:
        for line in proc.stdout:
            print(line,end='',flush=True)
            L=line.strip().split()
            q=int(L[0])
            if "COVER" in L:
                V=list(map(int,L[L.index("COVER")+1:]))
                assert len(set(V))==len(V)<=q+e
                assert strict(V,q)
                status[q]='yes'
                if e<0:
                    print("Strictly covered",q,V,flush=True)
                    raise RuntimeError("Counterexample")
            elif "exhausted" in L: status[q]='no'
            else: status[q]='?'
    assert proc.returncode==0
    return status

def validate():
    import random
    rnd=random.Random(31007)
    for _ in range(150):
        q=rnd.randrange(3,10)
        C=rnd.randrange(1,4)
        P=rnd.choice([1,2,3,6])
        m=rnd.choice([1,2,3])
        order=rnd.choice([0,1,2,-1])
        e=rnd.choice([-1,0,1])
        groups={}
        for i in range(1,q*C+1):
            b=i
            while gcd(b,P)>1:b//=gcd(b,P)
            groups.setdefault((i//b,b%m),[]).append(i)
        groups=list(groups.values())
        if order:
            for G in groups:
                if order<0:G.reverse()
                else:G.sort(key=lambda i:abs(i-order*q))
        def brute(i,S):
            if len(S)>q+e:return False
            if len(S)==q+e or i==len(groups):
                return strict(S,q)
            return any(brute(i+1,S+G) for G in
                         (groups[i][:n] for n in range(len(groups[i])+1)))
        status=run(q,q,C,P,100000000,m,order,e)
        assert (status[q]=='yes')==brute(0,[]), (q,C,P,m,order,e)
    print("ok")

def towers():
    for P in [2,3,5,7]:
        run(19,100,100,P,250000)
        for q in [109,121,128,144,167,192,209,211,212,221,240,256,257,284,360,451,479,504,512,600,729,840,1024]:
            run(q,q,32,P,250000)
    for P in [6,10,14,15,21,30]:
        run(19,70,12,P,800000)
        for q in [73,74,78,81,84,89,92,96,98,101,105,109,117,127,128,144,160,169,180,210,212]:
            run(q,q,8,P,600000)

def residue():
    for P,m in [(1,8),(1,12),(1,15),(1,16),(1,18),(1,24),(1,30),(2,3),(3,4),(2,5),(5,4)]:
        for q in [19,20,23,24,29,30,31,32,36,37,42,45,47,48,53,60,61,64,67,71,73,74,81,84,89,95,96,97,103,109,120,128,144,210,212]:
            run(q,q,12,P,300000,m)

if __name__=='__main__':
    dict(validate=validate,towers=towers,residue=residue)[sys.argv[1]]()
