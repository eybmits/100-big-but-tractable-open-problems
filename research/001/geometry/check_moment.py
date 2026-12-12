"""Independent Sturm count for auxiliary polynomial and exact Laurent coefficient extraction."""
from sympy import symbols,ZZ,QQ,Rational,Poly,fraction,together
from flint import fmpz_poly
from math import gcd
from fractions import Fraction
x=symbols('x')
p=(-6200+99835*x-681795*x**2+839352*x**3-283231*x**4+29901*x**5)/10**6
for f,max_x in [(-p,1),(sum(x**(2*j+1)/(2*j+1) for j in range(25))-p.subs(x,1/(1-x*x)),Rational(866026,10**6))]:
    num,den=map(lambda y: Poly(y,x),(fraction(together(f))))
    print(num.degree(),num.count_roots(0,max_x),den.count_roots(0,max_x),f.subs(x,0),flush=True)
z=fmpz_poly([0,1])
results=[]
for a in range(1,11):
    for b in range(a+1,12):
        if gcd(a,b)>1:
            continue
        for sign in (-1,1):
            for delta in (-1,1):
                y=z**(b+a)+delta*z**(b-a)+sign*(z**(2*b)+delta)
                ans=0
                for j in range(6):
                    moment=Fraction(int((y**(2*j))[2*b*j]),(4*delta)**j)
                    ans+=moment*Fraction(Poly(p,x).nth(j))
                results.append((ans,a,b,sign,delta))
print(min(results))
