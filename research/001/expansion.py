#!/usr/bin/env python3
"""Elementary exact checks for the periodic-expansion obstruction."""
from math import comb
from fractions import Fraction as Q
from sparse import divide

P = [1, -1, 1, -1, 0, 0, -1, 0, 0, -1, 1, -1, 1]
F = [0]*49
for i in [0,48]:
    F[i] = 1
for i in [1,8,20,28,40,47]:
    F[i] = -1


def value(poly, x):
    return sum(a*x**i for i,a in enumerate(poly))


def check(test):
    if not test:
        raise ArithmeticError("Failed exact check")


def main():
    a, b = Q(31,25), Q(5,4)
    check(value(P,a)<0<value(P,b))
    check(1/a+1/a**8 < 1)
    trace = [-1,-2,5,4,-5,-1,1]
    computed = [sum(a*comb(i,j) for i,a in enumerate(trace)
                    for j in range(i+1) if 6+i-2*j==k) for k in range(13)]
    check(computed==P)
    for i,n in enumerate([-40,-37,-17,-6,14,28,40,41]):
        check(value(trace,Q(n,20))*(1 if i in (0,2,4,7) else -1)>0)
    # Test every monic nonconstant divisor of degree at most three mod 2.
    for divisor in range(2,16):
        remainder = sum((x%2)<<i for i,x in enumerate(trace))
        while remainder.bit_length()>=divisor.bit_length():
            remainder ^= divisor << (remainder.bit_length()-divisor.bit_length())
        check(remainder!=0)
    cofactor = divide(F,P)
    # A positive simple root of P in (a,b) is the only positive
    # root of F above 1 by the strictly decreasing digit sum.
    # Isolate a zero of F/P where P is nonzero by Rouche estimates.
    x,y,r = Q(899,1000),Q(642,1000),Q(1,1000)
    check(x*x+y*y>(1+r)**2)
    for poly,dominant in [(cofactor,1),(P,0)]:
        powers=[(Q(1),Q(0))]
        for _ in range(len(poly)-1):
            u,v = powers[-1]
            powers.append((x*u-y*v,y*u+x*v))
        sizes=[]
        for j in range(len(poly)):
            c = [a*comb(i,j) for i,a in enumerate(poly) if i>=j]
            real = sum(t*powers[i][0] for i,t in enumerate(c))
            imag = sum(t*powers[i][1] for i,t in enumerate(c))
            sizes.append((max(abs(real),abs(imag))*r**j,(abs(real)+abs(imag))*r**j))
        check(sizes[dominant][0] > sum(b for j,(_,b) in enumerate(sizes) if j!=dominant))
    print("verified the Salem trace polynomial, real signs, greedy tail bound, division and two disk tests")


if __name__ == "__main__":
    main()
