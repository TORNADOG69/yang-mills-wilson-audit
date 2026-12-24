# Exact single-link Dobrushin coefficient for 4D SU(2) Wilson (weight exp(beta * (1/2)Re tr U_p)).
# Conditional law of a link: density exp(beta <x, w>) on S^3 (Haar), w = staple sum (6 unit quaternions), |w| <= 6.
# Changing one neighbour link changes one staple: w' = w - s + s', s, s' unit.  C = sup TV(beta w, beta w').
# Dobrushin: 18 neighbours (each of 6 plaquettes has 3 other links) -> need 18 C < 1 (each neighbour enters one staple).
import numpy as np, sys
rng=np.random.default_rng(0)
X=rng.normal(size=(400000,4)); X/=np.linalg.norm(X,axis=1)[:,None]   # Haar sample on S^3 (common random numbers)
def tv(v1,v2):
    a=X@v1; b=X@v2; ma=max(a.max(),b.max())
    p=np.exp(a-ma); q=np.exp(b-ma); p/=p.mean(); q/=q.mean(); return 0.5*np.abs(p-q).mean()
def C(beta,trials=1500):
    best=0
    for t in range(trials):
        # random staple configuration: 5 fixed unit staples + one that changes; bias toward aligned (large |w|) configs
        k=rng.random()
        base=np.array([1,0,0,0.]); S=[]
        for i in range(5):
            v=base+ (rng.normal(size=4)*k*2); S.append(v/np.linalg.norm(v))
        r=sum(S)
        s=rng.normal(size=4); s/=np.linalg.norm(s); s2=-s if rng.random()<0.5 else rng.normal(size=4); s2/=np.linalg.norm(s2)
        val=tv(beta*(r+s),beta*(r+s2))
        best=max(best,val)
    return best
for beta in [float(b) for b in sys.argv[1].split(',')]:
    c=C(beta); print(f"beta={beta}: C~{c:.4f}  18C={18*c:.3f}  small-beta approx 0.424*beta={0.424*beta:.4f}",flush=True)
