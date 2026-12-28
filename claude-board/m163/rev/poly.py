import json, numpy as np, math
L=[json.loads(l) for l in open('./err.jsonl') if 'guardcheck' not in l]
rng=np.random.default_rng(7)
def D(y,p,q): return (q/p)*math.log1p((y**p).sum())-math.log1p((y**q).sum())
worst=-1;cnt=0
for x in L:
    Q=int(x['Q']); n,a,b=x['n'],x['a'],x['b']; h=int(x['hi'])/Q; p,q=a/n,b/n
    gs=[(int(g),int(w)/Q) for g,w in x['gs']]; mass=sum(g*w for g,w in gs); e=h-mass
    verts=[]
    for j in range(-1,len(gs)):
        y=[e] if j==-1 else []
        for i,(g,w) in enumerate(gs): y+= [w+(e/g if i==j else 0)]*g
        verts.append(D(np.array(y),p,q))
    vmax=max(verts)
    for _ in range(20000):
        tot=h*rng.uniform(0.9,1) if rng.uniform()<.5 else h
        ex=tot-mass
        split=rng.dirichlet(np.ones(len(gs)+1)*rng.choice([.1,1,10]))*ex
        y=list(rng.dirichlet(np.ones(int(rng.integers(1,6))))*split[0])
        for i,(g,w) in enumerate(gs):
            spec=rng.dirichlet(np.ones(int(rng.integers(1,5)))*rng.choice([.1,1]))*(w+split[i+1]/g)
            y+=list(spec)*g
        d=D(np.array(y),p,q)-vmax; cnt+=1
        worst=max(worst,d/abs(vmax))
print(cnt,"max relative excess over vertex max",worst)
