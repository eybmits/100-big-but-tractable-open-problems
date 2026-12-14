"""Cross-check the small dyadic tests using endpoint distances and integer cube limits."""
import subprocess
import sys

def maximum(i, n, M):
    a, b = 2*n*i, 2*n*(i+1)
    peak = a + (M-a) % (2*M)
    if peak <= b:
        return M
    return max(abs((v + M) % (2*M) - M) for v in (a, b))

def verify(D):
    pending = {(0, 0)}
    k = 0
    counts = []
    biggest = 0
    while pending:
        k += 1
        assert k <= 24
        M = 1 << k
        left = set()
        for x,y in pending:
            n = 1
            while D*n**3 < 4*M*M:
                if n*maximum(x,n,M)*maximum(y,n,M)*D < 4*M*M:
                    biggest = max(biggest, n)
                    break
                n += 1
            else:
                left.add((x,y))
        counts.append([k, len(pending),len(left)])
        pending = {(2*x+a,2*y+b) for x,y in left for a in range(2) for b in range(2) if 2*x+a<=2*y+b}
    out = subprocess.check_output([sys.argv[1],str(D),'24','5000000'], text=True).splitlines()
    assert 'status=covered' in out[0] and out[0].endswith('max_witness='+str(biggest))
    assert counts == [list(map(int,row.split())) for row in out[1:]]
    print(out[0],flush=True)

for D in range(5,15):
    verify(D)
