"""Exact integer certificate for Boyd's historical example #32.
Source: https://www.cecm.sfu.ca/organics/papers/boyd/paper/html/Salem.html .
Run with Python 3, no dependencies. Coefficients are in ascending order.
"""
from math import comb

p = [-1,-32,-24,256,50,-586,-35,615,10,-341,-1,103,0,-16,0,1]
q = [0,10,56,-54,-285,92,476,-64,-366,19,142,-2,-27,0,2]
r = 15
P = [sum(a*comb(i,j) for i,a in enumerate(p) for j in range(i+1)
         if r+i-2*j==k) for k in range(2*r+1)]
half = [1,0,-1,0,0,-1,-1,0,0,0,1,0,0,1,0,-1]
assert P == half+half[-2::-1]

# Irreducibility of p mod 2. Any proper monic divisor of least positive
# degree has degree <=7. Bit j represents the coefficient of X^j.
bits = sum((a%2)<<j for j,a in enumerate(p))
for divisor in range(2,1<<8):
    b = bits
    while b.bit_length() >= divisor.bit_length():
        b ^= divisor<<(b.bit_length()-divisor.bit_length())
    assert b != 0

def eval_scaled(poly,x):
    return sum(a*x**i*10000**(len(poly)-1-i) for i,a in enumerate(poly))

# Bracket all simple real roots by sign changes on a rational grid.
# An exact zero is bracketed by its two neighbours.
flips = []
previous = [0,0]
for x in range(-20000,20701):
    for j,f in enumerate((p,q)):
        v = eval_scaled(f,x)
        if previous[j]*v<0:
            flips.append((j,x))
        if v:
            previous[j]=v
assert [j for j,x in flips] == [i%2 for i in range(2*r-1)]
assert all(b-a>=3 for (_,a),(_,b) in zip(flips,flips[1:]))
assert flips[-3][1]<20000<flips[-1][1]
print('Sign changes of p (0) and q (1), at grid spacing 1/10000:', flips)

def det(A):
    # Fraction-free elimination. All leading minors except possibly the
    # last are positive here by the tests on shorter prefixes.
    prev=1
    for i in range(len(A)-1):
        a=A[i][i]
        assert a>0
        for j in range(i+1,len(A)):
            for k in range(i+1,len(A)):
                A[j][k]=(A[j][k]*a-A[j][i]*A[i][k])//prev
        prev=a
    return A[-1][-1]

def tests(m):
    # The moment of degree j only occurs in the lower-right entries
    # of the two matrices. Each determinant is therefore affine in m_j.
    j=len(m)-1
    n=j//2
    if j%2:
        forms=((n+1,[2,1]),(n+1,[207,-100]))
    else:
        forms=((n+1,[1]),(n,[414,7,-100]))
    for size,w in forms:
        a=[sum(c*m[i+s] for s,c in enumerate(w)) for i in range(2*size-1)]
        yield det([a[i:i+size] for i in range(size)])

counts=[0]*(2*r-1)
def search(m):
    counts[len(m)-1]+=1
    if len(m)>=r:
        if len(m)==2*r-1:
            raise AssertionError(('monic interlacer found',m))
        t=-sum(a*b for a,b in zip(p,m[-r:]))
        if min(tests(m+[t]))>0:
            search(m+[t])
        return
    a,b=tests(m+[0])
    c,d=tests(m+[1])
    assert c>a and d<b
    # Necessity of a+(c-a)*t>0 and b-(b-d)*t>0 determines the range.
    for t in range((-a)//(c-a)+1,(b-1)//(b-d)+1):
        search(m+[t])

search([1])
print('Prefix counts for monic interlacers:',counts)
print('No monic integer interlacer. Minimum positive leading coefficient is 2.')
