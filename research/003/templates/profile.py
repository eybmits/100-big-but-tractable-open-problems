"""Look for integer strict covers invariant on coarse speed bins and congruence classes."""
from cover import *
import numpy as np
from scipy.sparse import coo_array
from scipy.optimize import linprog
import warnings,sys
warnings.filterwarnings("ignore",message="Unrecognized options detected")

def make_cells(P,L,C,q):
    cells=[[] for _ in range(P*L*C)]
    for v in range(1,C*q+1):
        id=((v-1)*L//q)*P+v%P
        cells[id].append(v)
    return cells

def rows_from_cells(cells,q):
    M=max(max(row) for row in cells)
    addresses=np.zeros(M+1,dtype=int)
    for idx,cell in enumerate(cells):
        addresses[cell]=idx
    order=np.arange(1,M+1,dtype=np.int32)
    rows=set()
    for b in range(2,2*M+1):
        a=np.arange(1,b//2+1,dtype=np.int32)
        a=a[np.gcd(a,b)==1]
        r=a[:,None]*order[None,:]%b
        i,j=np.where(np.minimum(r,b-r)*q<b)
        starts=np.searchsorted(i,np.arange(len(a)+1))
        jj=addresses[order[j]].tolist()
        rows.update(tuple(sorted(set(jj[l:r]))) for l,r in zip(starts[:-1],starts[1:]))
    return sorted(rows,key=lambda x:(len(x),x))

def solve(P,L,C,q,timeout=10):
    cells=make_cells(P,L,C,q)
    rows=rows_from_cells(cells,q)
    n=len(cells)
    idx=[(i,v) for i,row in enumerate(rows) for v in row]
    A=coo_array((-np.ones(len(idx)),tuple(zip(*idx))),shape=(len(rows),n)).tocsc()
    weights=np.array(list(map(len,cells)))
    obj=weights/np.min(weights)
    res=linprog(obj,A,-np.ones(len(rows)),bounds=(0,1),integrality=1,options={'time_limit':timeout,'threads':1,'mip_rel_gap':0})
    if res.status==2:
        print(P,L,C,q,"infeasible",flush=True)
        return
    if res.x is None:
        print(P,L,C,q,"unknown",len(rows),flush=True)
        return
    chosen=np.flatnonzero(res.x>.5)
    speeds=sorted(v for i in chosen for v in cells[i])
    verify=witnesses(speeds,q)
    assert not verify,verify
    print(P,L,C,q,len(rows),res.status,len(speeds),round(res.mip_dual_bound*np.min(weights),2),chosen.tolist(),flush=True)
    if len(speeds)<q: print("VIOLATION",speeds,flush=True)

if __name__=="__main__":
    for c in map(int,sys.argv[1:]):
        for p,l in [(1,12),(2,6),(3,4),(4,3),(6,2),(12,1),(4,4),(2,10),(5,4),(6,4),(12,2)]:
            solve(p,l,c,3*p*l)
