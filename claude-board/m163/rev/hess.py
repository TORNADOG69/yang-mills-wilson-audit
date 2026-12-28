import json, numpy as np
L=[json.loads(l) for l in open('./err.jsonl') if 'guardcheck' not in l]
rng=np.random.default_rng(1)
def hess(y,p,q):
    A=(y**p).sum(); B=(y**q).sum()
    gA=p*y**(p-1); gB=q*y**(q-1)
    H=(q/p)*(np.diag(p*(p-1)*y**(p-2))/(1+A)-np.outer(gA,gA)/(1+A)**2)-(np.diag(q*(q-1)*y**(q-2))/(1+B)-np.outer(gB,gB)/(1+B)**2)
    return H
worst=np.inf; tested=0
for x in L:
    Q=int(x['Q']); n,a,b=x['n'],x['a'],x['b']; h=int(x['hi'])/Q; p,q=a/n,b/n
    for _ in range(3000):
        k=int(rng.integers(1,40))
        mode=rng.integers(0,4)
        if mode==0: y=rng.dirichlet(np.ones(k))*h*rng.uniform(.5,1)
        elif mode==1: y=rng.dirichlet(np.ones(k)*0.05)*h   # very uneven, many near 0
        elif mode==2: y=np.full(k,h/k)                       # many small equal masses
        else:
            y=np.full(k,1e-12); y[0]=h*(1-1e-9)-(k-1)*1e-12  # one big, rest near zero
        y=np.maximum(y,1e-300)
        H=hess(y,p,q)
        # scale-invariant test: D2 = diag^-1/2 H diag^-1/2 with weights y^{p-2}
        s=y**((2-p)/2); M=H*np.outer(s,s)
        ev=np.linalg.eigvalsh((M+M.T)/2).min(); tested+=1
        worst=min(worst,ev)
print("tested",tested,"min scaled-Hessian eigenvalue",worst)
