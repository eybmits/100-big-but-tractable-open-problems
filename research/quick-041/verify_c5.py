"""Finite local verifier for spanning pentagons. No external dependencies."""
from itertools import product
from functools import lru_cache

def power(n):
    return n >= 4 and n & (n-1) == 0

def histories(k):
    # Reverse chronological, with the current attempted move first.
    for a in product('12',repeat=k):
        w=''.join(a)
        if not any(t in w for t in ('22','212','1111')):
            yield tuple(map(int,w))

@lru_cache(None)
def hit(dist):
    lengths={len(dist)}
    for d in dist:
        lengths={x+y for x in lengths for y in ((d,5-d) if d else (0,))}
    return any(map(power,lengths))

def test(w,r,p,q,prior,last=None):
    # pentagon 0 = endpoint, others in reverse order. Old outlet 0, inlet w[i].
    s=len(w)+1
    V=range(5*s)
    adj=[set() for _ in V]
    def edge(a,b):
        adj[a].add(b)
        adj[b].add(a)
    for i in V:
        edge(i,i-4 if i%5==4 else i+1)
    for i in range(s-1):
        edge(5*i+(w[i] if i else 0), 5*(i+1))
    edge(w[0],5*(r-1)+p)
    edge(5-w[0],5*((last or s)-1)+q)
    if prior:
        # Every run 111 marks a first failed 2-move at its newest (leftmost) 1.
        for i in range(s-3):
            if w[i:i+3]==(1,1,1):
                for d in (2,3):
                    edge(5*i+((w[i] if i else 0)+d)%5,5*(i+2))
    def dfs(path,k):
        if len(path)==k:
            return path if path[0] in adj[path[-1]] else ()
        for v in adj[path[-1]]:
            if v>path[0] and v not in path:
                a=dfs(path+[v],k)
                if a:return a
        return ()
    for k in (4,8,16,32):
        if k>len(V):break
        for v in V:
            a=dfs([v],k)
            if a:return a
    return ()

def verify():
    bad=set()
    for r in range(2,9):
        for w in histories(r-1):
            for d in (0,1,2):
                if not hit(w+(d,)):
                    bad.add((r,w.count(2),d))
    print("Allowed single returns",sorted(bad))
    assert bad=={(2,0,0),(3,0,1),(3,1,0),(5,1,1),(7,1,0)}
    pairs=[]
    for s in (2,3,5,7):
        for w in histories(s-1):
            for r in range(2,s+1):
                for p,q in product(range(5),repeat=2):
                    if hit(w[:r-1]+(min(p,5-p),)) or hit(w+(min(q,5-q),)):continue
                    if test(w,r,p,q,False):continue
                    pairs.append((w,r,p,s,q))
                    if w[0]==2 and w[:4]!=(2,1,1,1):
                        assert r==s==3 and p==q==0
                    else:
                        cycle=test(w,r,p,q,True)
                        assert cycle,(w,r,p,s,q)
                        print('Additional cycle',w,r,p,s,q,cycle)
    assert sorted((''.join(map(str,w)),r,p,s,q) for w,r,p,s,q in pairs)==sorted([
        ('21',3,0,3,0),('1112',3,1,5,1),('1112',3,1,5,4),
        ('2111',5,1,5,1),('2111',5,4,5,4),
        ('111211',5,4,7,0),('112111',5,4,7,0)])
    # A retry right after the first failed 2-move can also give two r=3 returns.
    # In that case the previous trap lies outside the r=3 prefix.
    retry=test((2,1,1,1),3,0,0,True,last=3)
    assert retry
    print('Retry of a double r=3 return',retry)
    assert {(''.join(map(str, w)), r, p, s, q) for w,r,p,s,q in pairs} == {
        ('21', 3, 0, 3, 0),
        ('1112', 3, 1, 5, 1), ('1112', 3, 1, 5, 4),
        ('2111', 5, 1, 5, 1), ('2111', 5, 4, 5, 4),
        ('111211', 5, 4, 7, 0), ('112111', 5, 4, 7, 0),
    }
    print('Pair exceptions without prior traps',len(pairs))
    print('First blocked 2-moves',[a for a in pairs if a[0][0]==2 and a[0][:4]!=(2,1,1,1)])
if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions")
    verify()
