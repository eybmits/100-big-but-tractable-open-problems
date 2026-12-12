"""Independent six-term phase certificate. python-flint 0.9.0.
No imports from the proposed certificates. Computes Laurent coefficients
of the v integrand by homogeneous Chebyshev composition and integrates
the resulting individual exponentials. Arithmetic is exact except for
final outward-rounded Arb intervals. Includes the fourth phase where
permitted, since this is also a test of the symmetry reduction.
"""
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd,lcm
from flint import fmpz,fmpz_poly,arb,ctx

@lru_cache(None)
def one_plus(m):
    return fmpz_poly([1,1])**m

@lru_cache(maxsize=16384)
def rad(n,ell):
    # Coefficients of U_n(x cos u) at exp(i ell u).
    if n < ell or (n-ell)%2:
        return ()
    return tuple((-1)**i*fmpz.bin_uiui(n-i,i)*fmpz.bin_uiui(n-2*i,(n-ell)//2-i)
                 for i in range((n-ell)//2+1))

@lru_cache(maxsize=16384)
def cc(n,ell):
    # 2 T_n = U_n-U_{n-2}.  Return coefficients of x^{n-2i}.
    newer=rad(n,ell)
    older=(fmpz(0),) + rad(n-2,ell)
    if not newer:
        return ()
    if len(newer) != len(older):
        raise ArithmeticError
    return tuple(x-y for x,y in zip(newer,older))

def homogeneous(c):
    # sum c_i Y^i (1+Y)^{2(len(c)-1-i)}
    if len(c)==1:
        return fmpz_poly([c[0]])
    m=len(c)//2
    return homogeneous(c[:m])*one_plus(2*(len(c)-m)) + homogeneous(c[m:]).left_shift(m)

@lru_cache(maxsize=4096)
def angular(n,ell):
    # Y=V^2, V=exp(i v). This polynomial is V^n * 2 D_{n,ell}(V+V^{-1}).
    c=cc(n,ell)
    if not c:
        return ()
    pr=homogeneous(c)*one_plus(ell)
    return tuple(pr.coeffs())

@lru_cache(None)
def sines(N):
    # d*A_k = -sin(2k*pi/3)/(2k) * 2d/sqrt(3), for 1<= k <= 3N/2.
    d=fmpz(2*lcm(*range(1,3*N//2+1)))
    return d,(fmpz(0),)+tuple((0,-1,1)[i%3]*(d//(2*i)) for i in range(1,3*N//2+1))

@lru_cache(maxsize=16384)
def unit_integral(n,ell,p,N):
    # I = integral (2D cos(p v)) dv / pi over [pi/3,pi/2].
    # By symmetry use frequencies 2j-n+p in the real-part expansion.
    a=angular(n,ell)
    if not a:
        return arb(0)
    d,tab=sines(N)
    origin=(n-p)//2
    if 2*origin != n-p:
        raise ArithmeticError
    constant=a[origin] if 0<=origin<len(a) else 0
    b=sum(x*tab[abs(j-origin)] for j,x in enumerate(a))
    return arb(constant)/6 + arb(b)*arb(3).sqrt()/(2*d*arb.pi())

@lru_cache(maxsize=32768)
def weighted_integral(n,ell,p,c):
    # Direct coefficient in V of 2 D_{n,ell}((V+V^{-1})/c).
    if p>n or (n-p)%2:
        return arb(0)
    z=sum(a*fmpz.bin_uiui(n-2*i,(n-p)//2-i)*c**(2*i)
          for i,a in enumerate(cc(n,ell)) if n-2*i>=p)
    return arb(z)/(2*c**n)

def certificate(r,s,t,c,N):
    H=N//r*r
    if not (100<=H<=2000):
        raise ArithmeticError
    ctx.prec=3*N+128 if c==1 else 128
    vals={}
    for b in range(4):
        if b%2 and (r+s+t)%2==0:
            continue
        if (r,s,t,b)==(4,3,3,2):
            continue
        if c==1:
            val=arb(73)/(72*arb.pi())
            # Direct integral of the Cauchy-Schwarz tail, Jensen on sqrt.
            tail=4*(arb(21)+51*(arb(276)/100+arb(H).log()/2).sqrt())/(100*arb.pi()*r*arb(H).sqrt())
        else:
            val=arb(c).log()
            tail=4*(arb(140)+17*c*(arb(H).log()+2).sqrt())/(100*r*arb(H).sqrt())
        for n in range(r,H+1,r):
            j=n//r
            ell=j*(s-t)
            p=j*(s+t)
            if (n-ell)%2 or (b*j)%2:
                continue
            integ=unit_integral(n,ell,p,N) if c==1 else weighted_integral(n,ell,p,c)
            val-=2*integ*(-1)**(n+b*j//2)/n
        vals[b]=val-tail
    return vals

def main():
    for coeffs in [(1,),range(2,13)]:
        total=nonduplicate=0
        lowest=arb(10)
        label=()
        for t,s,r in combinations_with_replacement(range(10),3):
            if r<2 or gcd(r,s,t)!=1 or not s or (r,s,t)==(2,1,1):
                continue
            if r==s and not t:
                continue
            for c in coeffs:
                if c>1 and s+t>r:
                    continue
                for N in (200,400,800,1600):
                    vals=certificate(r,s,t,c,N)
                    if all(100*val>23 for val in vals.values()):
                        break
                else:
                    raise ArithmeticError((r,s,t,c,vals))
                total+=len(vals)
                nonduplicate+=len(vals)-(3 in vals)
                if N>200:
                    print("refine",r,s,t,c,N,min(map(float,vals.values())),flush=True)
                for b,x in vals.items():
                    if x<lowest:
                        lowest=x
                        label=r,s,t,b,c,N
        print("Including paired phases",total,"up to phase symmetry",nonduplicate,
              "lowest bound",lowest.str(14),"at",label,flush=True)
if __name__=="__main__":
    main()
