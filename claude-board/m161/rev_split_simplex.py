import json, math, numpy as np, itertools
P=[json.loads(l) for l in open('rev_sector_params.jsonl')]
def Dcfg(e0,ej,gs,n,a,b):
    xs=[e0]+[w+ej[j]/g for j,(g,w) in enumerate(gs) for _ in range(int(g))]
    xs=np.array(xs,dtype=float)
    return (b/a)*math.log1p((xs**(a/n)).sum())-math.log1p((xs**(b/n)).sum())
worst=-1
for p in P:
    n,a,b,h,gs=p['n'],p['a'],p['b'],p['hi'],p['gs']
    mass=sum(g*w for g,w in gs); e=h-mass; G=len(gs)
    verts=[Dcfg(e,[0]*G,gs,n,a,b)]+[Dcfg(0,[e if i==j else 0 for i in range(G)],gs,n,a,b) for j in range(G)]
    vb=max(verts); best=vb
    N=400
    # sample simplex of splits (e0, e1..eG)
    for k in itertools.product(range(N+1),repeat=G):
        if sum(k)>N: continue
        fr=[ki/N for ki in k]; e0=e*(1-sum(fr))
        best=max(best,Dcfg(e0,[e*f for f in fr],gs,n,a,b))
    worst=max(worst,best-vb)
    print(n,p['m'],a,b,"G",G,"vertex max",vb,"grid max",best,"excess",best-vb)
print("worst",worst)
