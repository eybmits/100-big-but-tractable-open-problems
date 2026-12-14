"""Cross-check branch.cpp against independent exact rational interval unions."""
from itertools import combinations
from pathlib import Path
from subprocess import check_output
from experiment import check

def verify(q,M,k):
    path=Path(__file__).resolve().with_name('branch')
    line=check_output([str(path),str(q),str(M),str(k),'1000000'],text=True)
    assert 'limit' not in line
    exists=any(check(q,V) for V in combinations(range(1,M+1),k))
    assert exists==('COVER' in line), (line,exists)
    if exists:
        result=list(map(int,line.split('COVER')[1].split()))
        assert len(set(result))==len(result)<=k
        assert min(result)>0 and max(result)<=M and check(q,result)

if __name__=='__main__':
    count=0
    for q in range(3,10):
        for M in range(q,13):
            for k in (q-2,q-1,q):
                verify(q,M,k)
                count+=1
    print(count,'bounded decisions matched.')
