"""Cross-check (7), rectangular counting, line subtraction and reconstruction."""
from check import data, divisors, dyadic, stats
from math import gcd,isqrt
from random import Random

def ceil(a,b):
    return -((-a)//b)

def floors(k,u,v,w):
    if not k:
        return 0
    q,u = divmod(u,w)
    r,v = divmod(v,w)
    ans = q*k*(k-1)//2+r*k
    h = (u*(k-1)+v)//w
    return ans if not h else ans+k*h-floors(h,w,w-v+u-1,u)

def count(box,a,u,v,t,ref=None):
    xl,xh,yl,yh=box
    if xl>=xh or yl>=yh:
        return 0
    p=pow(v,-1,a)
    alpha,beta=-p*u%a,p*t%a
    def upto(h):
        return floors(xh-xl,-alpha,h-1-beta-xl*alpha,a)
    ans=upto(yh)-upto(yl)
    if ref is None:
        return ans
    x,y=ref
    if xl<=x<xh:
        ans-=ceil(yh-y,a)-ceil(yl-y,a)
    if yl<=y<yh:
        ans-=ceil(xh-x,a)-ceil(xl-x,a)
    k=gcd(u,v)
    dx,dy=v//k,u//k
    lo=max(ceil(xl-x,dx),ceil(y+1-yh,dy))
    hi=min((xh-1-x)//dx,(y-yl)//dy)
    ans-=max(0,hi+1-lo)
    if xl<=x<xh and yl<=y<yh:
        ans+=2
    assert ans>=0
    return ans

def points(box,a,u,v,t,ref=None):
    total=count(box,a,u,v,t,ref)
    if total==0:
        return
    xl,xh,yl,yh=box
    if xh-xl>1:
        mid=(xl+xh)//2
        children=[(xl,mid,yl,yh),(mid,xh,yl,yh)]
    elif yh-yl>1:
        mid=(yl+yh)//2
        children=[(xl,xh,yl,mid),(xl,xh,mid,yh)]
    else:
        assert total==1 and (u*xl+v*yl-t)%a==0
        yield xl,yl
        return
    for child in children:
        yield from points(child,a,u,v,t,ref)

def crosscheck(box,a,u,v,t,check_all=False):
    xl,xh,yl,yh=box
    direct=[(x,y) for x in range(xl,xh) for y in range(yl,yh) if (u*x+v*y-t)%a==0]
    assert len(direct)==count(box,a,u,v,t)
    if not direct:
        return
    assert direct[0]==next(points(box,a,u,v,t))
    for ref in (direct if check_all else direct[:1]):
        i,j=ref
        want=[(x,y) for x,y in direct if x!=i and y!=j and u*(x-i)+v*(y-j)]
        got=list(points(box,a,u,v,t,ref))
        assert want==got and len(got)==count(box,a,u,v,t,ref)
    return direct[0]

def reconstruct(key,expected,check_all=False):
    m,n,A,B,C,U,V,W,H,F,G=key
    R,S=gcd(B,C),gcd(A,C)
    u,v=B*R,A*S
    hits=set()
    for a in range(U,2*U):
        if gcd(a,A*B)>1:
            continue
        stats['admissible a']+=1
        ma=m*a
        fx,gy=ma*R,ma*S
        fstar=(-A*pow(R,-1,ma)%ma)*R
        gstar=(-B*pow(S,-1,ma)%ma)*S
        assert (fstar*gstar-A*B)%ma==0
        t=(fstar*gstar-A*B)//ma
        box=(ceil(F-fstar,fx),ceil(2*F-fstar,fx),ceil(G-gstar,gy),ceil(2*G-gstar,gy))
        ref=crosscheck(box,a,u,v,t,check_all)
        if ref is None:
            stats['empty lattice']+=1
            continue
        i,j=ref
        f0,g0=fstar+i*fx,gstar+j*gy
        assert F<=f0<2*F and G<=g0<2*G
        if not any(row[0]==a and row[-2:]==(f0,g0) for row in expected):
            stats['reference not a solution']+=1
        def test(f,g,tag):
            if not (F<=f<2*F and G<=g<2*G):
                return
            d,rem=divmod(f*g-A*B,C*ma*a)
            if rem or not H<=d<2*H:
                return
            c,rem=divmod(f+A,ma*d)
            if rem or not W<=c<2*W:
                return
            b,rem=divmod(g+B,ma*d)
            if rem or not V<=b<2*V:
                return
            if (gcd(a,b)!=1 or gcd(a,c)!=1 or gcd(b,c)!=1 or
                gcd(A,a*c*d)!=1 or gcd(B,a*b*d)!=1 or gcd(C,b*c*d)!=1):
                return
            assert m*a*b*c*d==A*b+B*c+C*a
            x,y,z=n//A*a*c*d,n//B*a*b*d,n//C*b*c*d
            if x>min(y,z):
                return
            assert m*x*y*z==n*(x*y+y*z+x*z)
            stats[tag]+=1
            hits.add((a,b,c,d,f,g))
        for x,y in points(box,a,u,v,t,ref):
            assert (u*(x-i)+v*(y-j))%a==0
            stats['ordinary points']+=1
            test(fstar+x*fx,gstar+y*gy,'ordinary valid')
        cd=(f0+A)//ma
        for c in divisors(cd):
            b,r=divmod(B*c+C*a,f0)
            if not r:
                test(f0,ma*b*(cd//c)-B,'f fixed valid')
        bd=(g0+B)//ma
        for b in divisors(bd):
            c,r=divmod(A*b+C*a,g0)
            if not r:
                test(ma*c*(bd//b)-A,g0,'g fixed valid')
        s=B*f0+A*g0
        for d in divisors(s+2*A*B):
            p=A*B+C*ma*a*d
            discr=s*s-4*A*B*p
            if discr<0 or isqrt(discr)**2!=discr:
                continue
            root=isqrt(discr)
            for k in {root,-root}:
                f,rf=divmod(s+k,2*B)
                g,rg=divmod(s-k,2*A)
                if rf==rg==0:
                    test(f,g,'weighted other valid' if f!=f0 else 'weighted reference valid')
    assert expected<=hits,(key,expected,hits)
    return hits

def random_checks():
    rng=Random(139837)
    for k in range(3000):
        a=rng.randrange(1,100)
        def unit():
            while True:
                z=rng.randrange(1,1000)
                if gcd(z,a)==1:
                    return z
        u,v,t=unit(),unit(),rng.randrange(-1000,1000)
        x,y=rng.randint(-20,20),rng.randint(-20,20)
        box=x,x+rng.randint(0,14),y,y+rng.randint(0,14)
        crosscheck(box,a,u,v,t,True)
        stats['random boxes']+=1

if __name__=='__main__':
    random_checks()
    pairs = [(m,n) for n in range(1,97) for m in range(1,3*n+1) if gcd(m,n)==1]
    boxes=data(pairs)
    for key,expected in boxes.items():
        reconstruct(key,expected,True)
    print(stats)
