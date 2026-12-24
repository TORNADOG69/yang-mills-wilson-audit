import numpy as np
from core import evaluate, check_chain
rng=np.random.default_rng(0)
nbad=0; worst=0
for trial in range(4000):
    n=rng.integers(2,9)
    m=rng.uniform(0.1,3)
    E=np.concatenate([[0.0], m+np.sort(rng.exponential(1.0,n-1))])
    E[1]=m
    Xr=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))*rng.integers(0,2)
    X=(Xr+Xr.conj().T)/2
    if rng.random()<0.3: X[0,:]=0; X[:,0]=0; X[0,1]=X[1,0]=rng.normal()*1e-3
    b=rng.uniform(0.1,2); s=rng.uniform(0.1,3); r=rng.uniform(0.05,2)
    P=rng.uniform(2*(s+b+2*b)+r+0.5, 60)
    blocks=[(1,E,X)]
    if rng.random()<0.5:
        n2=rng.integers(2,5); E2=m+np.sort(rng.exponential(1.0,n2)); Y=rng.normal(size=(n2,n2)); Y=(Y+Y.T)/2
        blocks.append((float(rng.integers(1,1000)),E2,Y))
    o=evaluate(blocks,b,s,P,r)
    if o['delta']<=0 or r>2*o['delta']: continue
    bad=check_chain(o)
    if bad: nbad+=1; print(trial,bad,o['ratio'],o['bound'])
    worst=max(worst,o['ratio']/o['bound'])
print('violations',nbad,'max ratio/bound',worst)
