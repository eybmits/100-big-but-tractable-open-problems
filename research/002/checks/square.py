"""Audit the bounded computations in square.md and nonresidue.md from scratch. Python 3.9+."""
from math import gcd,isqrt,prod,lcm
from fractions import Fraction
from itertools import product
from collections import Counter

if not __debug__: raise RuntimeError("Enable assertions for this checker")
P119 = 220856454395651922487314409884160159935572640422928361
P163 = 3139758321694389972075468143658245009285381740424122836105185541721
P95 = 38409121

def sieve(n):
    ns = bytearray([1])*(n+1)
    ns[:2] = bytes(2)
    for i in range(2, isqrt(n)+1):
        if ns[i]: ns[i*i::i] = bytes((n-i*i)//i+1)
    return [i for i in range(2,n+1) if ns[i]]

primes = sieve(19_300_000)

def factor(n,cutoff=None):
    assert n>0
    fs = []
    for q in primes:
        if cutoff and q>cutoff: return fs, n
        if n<q*q:
            if n>1: fs.append(n)
            return fs,1
        while n%q==0:
            n //= q
            fs.append(q)
    raise ValueError(n)

def pf(n):
    a,b = factor(n)
    assert b==1
    return a

def prime(n): return pf(n)==[n]

def cert(n):
    """For each distinct q in the smooth part of n-1, choose its own base."""
    fs, rem = factor(n-1,cutoff=1_100_000)
    assert rem*prod(fs)==n-1 and prod(fs)**2>n
    bs = []
    for q in sorted(set(fs)):
        assert prime(q)
        a=next(a for a in range(2,200) if pow(a,n-1,n)==1 and
               gcd(pow(a,(n-1)//q,n)-1,n)==1)
        bs.append(a)
    print("Pocklington passed for",n,". Smooth part digits",len(str(prod(fs))),"max base",max(bs))

def jacobi(a,c):
    assert c%2
    return prod(1 if r==1 else (-1 if r else 0)
                for q in pf(c) for r in [pow(a,(q-1)//2,q)])

def residues_squared(fs,c):
    """Residues of divisors of prod(fs)^2, with each factor formally indivisible."""
    r={1}
    for f in fs:
        r={a*b%c for a in r for b in (1,f,f*f)}
    return r

def divs(n):
    return [prod(t) for t in product(*[[q**j for j in range(e+1)] for q,e in Counter(pf(n)).items()])]

def sol(n,*ds):
    assert len(ds)==3 and all(isinstance(d,int) and d>0 for d in ds)
    assert sum(Fraction(1,d) for d in ds)==Fraction(4,n)

def odd_witnesses(p,B):
    return [c for c in range(3,B+1,4) if any(
         (a+p*t)%c==0 for t in divs((c+1)//4) for a in divs((c+1)//(4*t)))]

for p in (P119,P163):
    cert(p)
    assert p%24==1 and (p+3)//4%3==1
    cert((p+3)//4)
b=(P119**2+51)//52
cert(b)
assert 52*b==P119**2+51 and b%3==1 and (P119*b*13)%3==1
for d,cases in [(P119,[51,119]),(P163,[163])]:
    assert [c for c in range(3, cases[-1]+1,4) if jacobi(d,c)!=1]==cases
assert odd_witnesses(P163,163)==[163]
assert (P163-1)==8*22189*prod(q for q in primes if 3<=q<163)
assert 22189==21+136*163
x=(P119**2+119)//4
a=P119+167
sol(P119**2,x,P119**2*x*a//(119*167),P119*x*a//119)
v=(P163+1)//163
assert 163*v==P163+1
sol(P163,41*v,41*P163,41*P163*v)
for j in range(1,4):
    n=P163**(2*j)
    x=(n+163)//4
    sol(n,x,n//P163*x*v,n*x*v)
for p,c,f,g in [(P119,7,131,19),(P163,15,373,25)]:
    x=(p+c)//4
    sol(p,x,g*p*x//2,g*p*x//f)
assert prime(P95) and all(q%3==1 for q in pf((P95+3)//4))

def first(p,B):
    for c in range(3,B+1,4):
        x=(p*p+c)//4
        assert gcd(c,p*p*x)==1
        if (-p*p*x)%c in residues_squared([p,p]+pf(x),c): return c

assert first(P95,95)==95
tier=[p for p in range(13,160,12) if prime(p) and all(q%3==1 for q in pf((p+3)//4))]
assert tier==[73] and first(73,7)==7
print('Prime square examples and small Tier 3 bases verified')
for c,d in ((7,2),(11,3),(15,2),(23,6),(31,4),(39,10)):
    found=set()
    for a in range(1,lcm(24,4*c*d)+1,24):
        if jacobi(a,c)!=-1 or (c==39 and jacobi(a,5)!=1): continue
        x=(a*a+c)//4
        assert x%d==0
        assert (-a*a*x)%c in residues_squared([a,a,x//d]+pf(d),c)
        found.add(a%c)
    assert found=={a for a in range(c) if (a-1)%gcd(24,c)==0 and jacobi(a,c)==-1}
    print('Residue row',c,'covers',sorted(found))
known={3}
cannot=[]
for c in range(3,160,4):
    odd={q for q,e in Counter(pf(c)).items() if e%2}
    if odd<=known: cannot.append(c)
    if c in {7,11,15,23,31,39}:
        assert len(odd-known)==1
        known|=odd
assert cannot==[3,27,35,55,63,75,91,99,115,135,143,147,155]
can=[c for c in range(3,160,4) if c not in cannot]
assert len(can)==27 and all(c>3 and (prime(c) or c%3==0 and prime(c//3) or c in {95,119}) for c in can)
print("Possible first shifts",can,"Impossible",cannot)

# Compare nonresidue conditions by prime factorization and by all divisors.
p=908041
assert prime(p) and p%24==1
res={a*a%p for a in range((p+1)//2)}
for a in range(1,6):
    for h in range(1,5//a+1):
        if gcd(a,h)!=1: continue
        n=a*p+h
        neg=[q for q in pf(n) if q%p not in res]
        assert neg==([11,68791] if (a,h)==(5,1) else [])
        assert all((d+1)%(4*a*h) and (d+p)%(4*a*h) for d in divs(n))
        if neg:
            assert {d%5 for d in divs(n)}=={1,2,3}
            assert all((d+1)%((-p)%d) for d in divs(n) if d%p not in res)
            print('Minimum witnesses and remainders',[(q,(-p)%q) for q in neg])
assert 76 not in res and (-p)%76==7
sol(p,227012,29835503137,2267498238412)
