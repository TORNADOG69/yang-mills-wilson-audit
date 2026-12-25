# B66: co-plaquette colourings of the 81 links of the 3^3 torus. Exact backtracking (DSATUR order).
import itertools, sys, time
n=3
links=[(x,a) for x in itertools.product(range(n),repeat=3) for a in range(3)]
idx={l:i for i,l in enumerate(links)}
def sh(x,a): y=list(x); y[a]=(y[a]+1)%n; return tuple(y)
plaqs=[]
for x in itertools.product(range(n),repeat=3):
    for a in range(3):
        for b in range(a+1,3):
            plaqs.append([idx[(x,a)],idx[(sh(x,a),b)],idx[(sh(x,b),a)],idx[(x,b)]])
assert len(plaqs)==81 and all(len(set(p))==4 for p in plaqs)
inc=[0]*81
for p in plaqs:
    for e in p: inc[e]+=1
assert set(inc)=={4}
adj=[set() for _ in range(81)]
for p in plaqs:
    for e in p:
        for f in p:
            if e!=f: adj[e].add(f)
print("conflict degrees:",sorted(set(len(a) for a in adj)))
def color(K,limit=60):
    col=[-1]*81; t0=time.time(); nodes=[0]
    def pick():
        best=None;bs=-1
        for v in range(81):
            if col[v]<0:
                s=len({col[u] for u in adj[v] if col[u]>=0})
                if s>bs or (s==bs and len(adj[v])>len(adj[best])): best,bs=v,s
        return best
    def rec(nc):
        nodes[0]+=1
        if time.time()-t0>limit: raise TimeoutError
        v=pick()
        if v is None: return True
        used={col[u] for u in adj[v] if col[u]>=0}
        for c in range(min(K,nc+1)):   # symmetry breaking: new colour only as next index
            if c in used: continue
            col[v]=c
            if rec(max(nc,c+1)): return True
            col[v]=-1
        return False
    ok=rec(0); return (col if ok else None), nodes[0]
for K in (6,5):
    try:
        c,nn=color(K, limit=240)
        if c:
            sizes=[c.count(i) for i in range(K)]
            assert all(c[e]!=c[f] for e in range(81) for f in adj[e])
            print(K,"colours: FOUND, class sizes",sizes,"nodes",nn); print("witness",c)
        else: print(K,"colours: IMPOSSIBLE (exhaustive, nodes %d)"%nn)
    except TimeoutError: print(K,"colours: undecided within time limit")
