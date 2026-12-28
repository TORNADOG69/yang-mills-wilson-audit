# Targeted adversarial search against the 'stronger next-defect majorization' (sectorR1 full branch),
# using the 19 actual parameter sets dumped from frontier.js. Maximize D(a,b) over admissible spectra:
# masses at time n relative to lambda0; nu(n) <= hi; each of g_j identical copies of group j has total mass >= w_j.
import json, math, numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(1)
P=[json.loads(l) for l in open('rev_sector_params.jsonl')]
def bound(h,gs,n,a,b):
    e=h-sum(g*w for g,w in gs); best=-1e9
    for j in range(-1,len(gs)):
        Sa=(e**(a/n) if j==-1 else 0)+sum(g*((w+(e/g if i==j else 0))**(a/n)) for i,(g,w) in enumerate(gs))
        Sb=(e**(b/n) if j==-1 else 0)+sum(g*((w+(e/g if i==j else 0))**(b/n)) for i,(g,w) in enumerate(gs))
        best=max(best,(b/a)*math.log1p(Sa)-math.log1p(Sb))
    return best
def D(xs,n,a,b):
    return (b/a)*math.log1p((xs**(a/n)).sum())-math.log1p((xs**(b/n)).sum())
worst_overall=-1
for p in P:
    n,a,b,h,gs=p['n'],p['a'],p['b'],p['hi'],p['gs']
    Bd=bound(h,gs,n,a,b)
    K=6; L=3; G=len(gs)
    def build(v):
        # v: neutral K logits+scale, per group L logits + extra scale; total <= h enforced by scaling
        v=np.asarray(v)
        neu=np.exp(v[:K]); neu=neu/neu.sum()
        idx=K; grp=[]
        for j in range(G):
            lv=np.exp(v[idx:idx+L]); lv=lv/lv.sum(); idx+=L; grp.append(lv)
        fr=1/(1+np.exp(-v[idx:idx+G+1])); idx+=G+1
        mass=sum(g*w for g,w in gs); e=(h-mass)*fr[-1]  # total excess used
        # split of excess among neutral and groups
        sp=np.exp(v[idx:idx+G+1]); sp=sp/sp.sum()
        xs=list(neu*e*sp[0])
        for j,(g,w) in enumerate(gs):
            tot=w+e*sp[j+1]/g
            xs+=list(grp[j]*tot)*g
        return np.array(xs)
    dim=K+G*L+(G+1)+(G+1)
    best=-1e9
    for start in range(300):
        v0=rng.normal(0,3,dim)
        f=lambda v: -D(build(v),n,a,b)
        r=minimize(f,v0,method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-10,'fatol':1e-16})
        best=max(best,-r.fun)
    print(f"n{n} m{p['m']} a{a} b{b} h={h:.4g}: adversarial max D={best:.12g}  bound={Bd:.12g}  code best={p['best']:.12g}  excess={best-Bd:.3g}")
    worst_overall=max(worst_overall,best-Bd)
print("worst excess",worst_overall)
