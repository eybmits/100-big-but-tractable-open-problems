"""Reproduce the adaptive search from the folder containing walk and this file.

Usage: python3 experiment.py MODE LOWER UPPER MOVES
"""
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import subprocess
import sys
import tempfile

def pool(mode, q):
    if mode=='dense':
        return list(range(1,5*q+1))
    if mode=='shifted':
        return list(range(q//2+1, 8*q+1))
    if mode=='products':
        return sorted({a*b for a in range(1,15) for b in range(1,q+1)})
    if mode=='divisors':
        return sorted({lcm(a,b) for a,b in combinations(range(1,q+1),2)})
    if mode=='squares':
        return sorted({j*i*i for i in range(1,q+1) for j in (1,2,3,5,6)})
    if mode=='upper':
        return list(range(q, 9*q+1))
    if mode=='neighbors':
        return sorted({i*j+h for i in range(1,q+1) for j in (2,3,5,7,11) for h in (-1,0,1)})
    if mode=='composite':
        return sorted({a*b for a in range(2, 18) for b in range(max(2,q//4),q+1)})
    raise ValueError(mode)

def check(q,speeds):
    # Independent sweep of the open arcs. Intervals that only touch leave a gap.
    from fractions import Fraction
    arcs=sorted((Fraction(q*k-1,q*v),Fraction(q*k+1,q*v))
                for v in speeds for k in range(v+1))
    reach=Fraction(0)
    for left,right in arcs:
        if left>=reach:
            return False
        reach=max(reach,right)
        if reach>1:
            return True
    return False

def run(mode,lo,hi,moves):
    path=Path(__file__).resolve().with_name('walk')
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/'speeds'
        for q in range(lo,hi+1):
            values=pool(mode,q)
            f.write_text(' '.join(map(str,values)))
            seed=71131*q+sum(map(ord,mode))
            args=[str(path),str(q),str(q-1),str(seed),str(moves),str(f)]
            p=subprocess.run(args,text=True,capture_output=True,check=True)
            print(p.stdout,end='',flush=True)
            if '\nCOVER ' in p.stdout:
                speeds=list(map(int,p.stdout.split(' V ')[-1].split()))
                assert len(set(speeds))==len(speeds)==q-1
                assert check(q,speeds)
                print('Confirmed',q,speeds,flush=True)
                break

if __name__=='__main__':
    run(sys.argv[1], *map(int,sys.argv[2:]))
