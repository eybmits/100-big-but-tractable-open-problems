"""MILP screening for speed sets with one selection in each prescribed block."""
from cover import *
import numpy as np
from scipy.sparse import coo_array
from scipy.optimize import linprog
import warnings
warnings.filterwarnings("ignore",message="Unrecognized options detected")

def solve_partition(q,blocks,limit):
    M=max(max(block) for block in blocks)
    domain=sorted(set().union(*blocks))
    assert len(set(domain))==sum(map(len,blocks))
    rows=kernel(M,q,domain)
    if not all(rows):
        return "miss "+str(rows[()])
    idx=[(i,v-1) for i,row in enumerate(rows) for v in row]
    A=coo_array((-np.ones(len(idx)),tuple(zip(*idx))),shape=(len(rows),M)).tocsc()
    equality=[(i,v-1) for i,row in enumerate(blocks) for v in row]
    E=coo_array((np.ones(len(equality)),tuple(zip(*equality))),shape=(len(blocks),M)).tocsc()
    res=linprog(np.zeros(M),A,-np.ones(len(rows)),E,np.ones(len(blocks)),integrality=1,bounds=(0,1),options={'time_limit':limit,'threads':1})
    if res.status==2:
        return "infeasible"
    if res.x is None:
        return "unknown"
    speeds=[v for v in domain if res.x[v-1]>.5]
    assert len(speeds)==q-1
    assert not witnesses(speeds,q)
    return speeds

def templates(q,B):
    for j in [0, B//2, B-1]:
        yield f'consecutive offset {-j}',[range(i*B-j,(i+1)*B-j) for i in range(1,q)]
    yield "grid",[range(i,B*q,q) for i in range(1,q)]
    yield "accelerations",[tuple(i*j for j in range(1,B+1) if i*j>=q or j==1) for i in range(1,q)]

if __name__=="__main__":
    import sys
    for q in map(int,sys.argv[1:]):
        for B in (3,4,5,7,9):
            for name,blocks in templates(q,B):
                if name in {"accelerations","grid"}: continue
                print(q,B,name,solve_partition(q,blocks,5),flush=True)
