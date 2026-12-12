"""Independent Chebyshev-coordinate search on Boyd's example #32.
Uses python-flint. Run in the repository with
python3 chebcheck.py
"""
from flint import fmpz_poly, fmpz_mat
from collections import Counter

X=fmpz_poly([0,1])
P=X**30-X**28-X**25-X**24+X**20+X**17-X**15+X**13+X**10-X**6-X**5-X**2+1
r=15
A=list(map(int,P.coeffs()))
C=[fmpz_poly([2]),X]
for j in range(2,2*r):
    C.append(X*C[-1]-C[-2])
p=sum(A[j+r]*C[j] for j in range(1,r+1))+A[r]
assert len(p.factor()[1])==1 and p.factor()[1][0][1]==1
# Exact positivity tests on the Chebyshev coordinates c_n = sum w_j C_n(t_j).
# The root interval (-2,207/100) is verified directly by the signs of p.
separators=[-200,-195,-185,-160,-140,-110,-75,-20,0,65,95,130,155,185,200,207]
def sign(x):
    v=sum(int(a)*x**j*100**(r-j) for j,a in enumerate(p.coeffs()))
    return (v>0)-(v<0)
assert [sign(x) for x in separators]==[(-1)**(r-j) for j in range(r+1)]
assert (4*4+3*3)*100>207*12  # 4/3 + 3/4 > 207/100

def positive(c):
    # At even j check just the unweighted Gram matrix, at odd j check
    # t + 2 and 207 - 100t. The identity C_a C_b = C_(a+b)+C_|a-b|
    # gives these matrices directly, taking C_0=2.
    j=len(c)-1
    n=j//2+1
    if j%2==0:
        return fmpz_mat([[c[a+b]+c[abs(a-b)] for a in range(n)] for b in range(n)]).det()>0
    def test(mode):
        def val(s):
            t=c[s+1]+c[abs(s-1)]
            return 2*c[s]+t if mode==0 else 207*c[s]-100*t
        return fmpz_mat([[val(a+b)+val(abs(a-b)) for a in range(n)] for b in range(n)]).det()>0
    return test(0) and test(1)

def extend(c):
    n=len(c)-r
    v=-sum(A[j]*c[abs(n+j-r)] for j in range(1,2*r))
    if n==0:
        assert v%2==0
        return v//2
    return v-c[abs(n-r)]
count=Counter()
def search(c):
    j=len(c)
    count[j]+=1
    if j>=2*r-1:
        raise AssertionError('candidate found '+str(c))
    if j>=r:
        z=extend(c)
        if positive(c+[z]): search(c+[z])
    else:
        bound=(16**j+9**j)//12**j
        for z in range(-bound,bound+1):
            if positive(c+[z]): search(c+[z])
search([2])
print([count[i] for i in range(1,2*r)])
print('No admissible Chebyshev moments for leading coefficient 1.')
