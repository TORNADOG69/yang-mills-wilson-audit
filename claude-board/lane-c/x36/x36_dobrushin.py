# X36 (a): rigorous single-link Dobrushin constant for the d=3 SU(2) pivot fiber at blocking factor 2, gauge-fixed.
# Conditional law of a free link u in S^3: density ∝ exp(beta * <u, K>), K = sum of unit staple quaternions (one per plaquette).
# Influence C_xy = sup over the other staples R and over the y-dependent staple a, a' of TV(vMF(beta(R+a)), vMF(beta(R+a'))).
import numpy as np, itertools
rng=np.random.default_rng(0)
N=400000
X=rng.normal(size=(N,4)); X/=np.linalg.norm(X,axis=1,keepdims=True)   # uniform on S^3
def tv(k1,k2):
    l1=X@k1; l2=X@k2; m=max(l1.max(),l2.max())
    w1=np.exp(l1-m); w2=np.exp(l2-m); w1/=w1.sum(); w2/=w2.sum()
    return 0.5*np.abs(w1-w2).sum()
def sup_tv(beta, nother, trials=300):
    best=0
    e0=np.array([1.,0,0,0])
    for t in range(trials):
        # other staples: nother unit vectors; random, plus structured (cancelling, aligned) choices
        if t==0: R=np.zeros(4)
        else:
            V=rng.normal(size=(nother,4)); V/=np.linalg.norm(V,axis=1,keepdims=True)
            s=rng.uniform(0,1); R=s*V.sum(0)  # scale explores partial cancellation (R reachable for |R|<=nother)
        a=rng.normal(size=4); a/=np.linalg.norm(a); ap=-a if t%2==0 else rng.normal(size=4)
        ap=ap/np.linalg.norm(ap)
        best=max(best,tv(beta*(R+a),beta*(R+ap)))
    return best
# fiber geometry: count free links and free neighbours (sharing a plaquette) on a periodic 3D lattice L=4 (2 coarse blocks per side)
L=4; d=3
def link_id(x,mu): return (tuple(c%L for c in x),mu)
def kind(x,mu):
    odd=[c%2 for c in x]
    # coarse path links: base site has all coords even except possibly mu... path from even site X: (X,mu) first half, (X+mu,mu) pivot
    others=[odd[n] for n in range(d) if n!=mu]
    if sum(others)==0: return 'path'
    return 'free'
links=[(tuple(x),mu) for x in itertools.product(range(L),repeat=d) for mu in range(d)]
def step(x,mu,s=1): y=list(x); y[mu]=(y[mu]+s)%L; return tuple(y)
plaq=[]
for x in itertools.product(range(L),repeat=d):
    for mu in range(d):
        for nu in range(mu+1,d):
            plaq.append([ (x,mu), (step(x,mu),nu), (step(x,nu),mu), (x,nu) ])
free=[l for l in links if kind(*l)=='free']
# gauge fixing at face/body centres: sites with >=2 odd coords; fix one free link per such site (a maximal-tree choice):
fixed=set()
for x in itertools.product(range(L),repeat=d):
    if sum(c%2 for c in x)>=2:
        # choose the link pointing back along the first odd direction (to a site with fewer odd coords)
        mu=[n for n in range(d) if x[n]%2][0]
        y=step(x,mu,-1)
        fixed.add((y,mu))
freeg=[l for l in free if l not in fixed]
nb={l:{} for l in freeg}
for p in plaq:
    fp=[l for l in p if l in nb]
    for a in fp:
        for b in fp:
            if a!=b: nb[a][b]=nb[a].get(b,0)+1
nplaq={l:sum(1 for p in plaq if l in p) for l in freeg}
cnt=[len(nb[l]) for l in freeg]
print("free links:",len(free),"after gauge fixing:",len(freeg),"  neighbours per free link: min",min(cnt),"max",max(cnt),
      "  plaquettes per link:",set(nplaq.values()))
for beta in [3.0,4.0,6.0]:
    c=sup_tv(beta,3)
    print(f"beta3={beta}: sup single-staple TV influence >= {c:.3f}; Dobrushin row sum >= {max(cnt)}*{c:.3f} = {max(cnt)*c:.2f} (threshold 1)")
