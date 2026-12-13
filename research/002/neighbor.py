"""Diagnostic counterexample for the one-term update from 4/(p-1)."""
from math import isqrt, gcd
q = 98680457
p = 24*q + 1
m = 6*q
assert p == 2368330969
assert all(z % d for z in (p,q) for d in range(2, isqrt(z)+1))

def divisors(n):
    return {e for i in range(1, isqrt(n)+1) if n % i == 0 for e in (i,n//i)}

def test(A, N):
    # To enumerate divisors of q*n, take d, q*d for d|n.
    if N % q == 0:
        R = {c*d % A for c in (1,q) for d in divisors(N//q)}
    else:
        R = {d % A for d in divisors(N)}
    assert gcd(A,N)==1
    return any(A-r in R for r in R)

for d in sorted(divisors(36)):
    for v in (d,d*q):
        A = 4*v-1
        for N in (m+v, p*v-m):
            assert not test(A,N), (d,v,A,N)
    # v=d*q*q ruled out by the size argument in neighbor.md
print("Small powers excluded. Higher powers use the divisibility proof.")
for v in range(1,300):
    A=4*v-1
    for N in (m+v,p*v-m):
        if test(A,N):
            D=divisors(N)
            a,b=next((x,y) for x in sorted(D) for y in sorted(D) if gcd(x,y)==1 and (x+y)%A==0)
            print("Unrestricted witness v,A,N,a,b,h", v,A,N,a,b,(a+b)//A)
            t=N//(a*b)
            h=(a+b)//A
            x,y,z=(t*a*b,p*h*t*a,p*h*t*b) if N==m+v else (h*t*a,h*t*b,p*t*a*b)
            assert 4*x*y*z==p*(x*y+y*z+z*x)
            print("x,y,z",x,y,z)
            raise SystemExit
