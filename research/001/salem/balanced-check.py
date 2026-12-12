"""Independent identity and root-squaring certificate for both survivors."""
from balanced import X, fmpz_poly, compare, graeffe

A=(1-X**6)*(1+X**8)*(1-X**10)*(1+X**12)
B=(1-X**5)*(1+X**7)*(1-X**9)*(1+X**11)
L=X**10+X**9-X**7-X**6-X**5-X**4-X**3+X+1
Phi=fmpz_poly.cyclotomic
C=(1-X**2)**2*Phi(3)*Phi(5)*Phi(34)
assert A-X**2*B==C*L(-X)
assert A-X**2*B(-X)==C(-X)*L
P=L
for _ in range(19):
    P=graeffe(P)
assert compare(P,2**19,11762,10000)=='above'
assert compare(P,2**19,11763,10000)=='below'
print("Both identities certified. 1.1762 < M(L) < 1.1763.")
