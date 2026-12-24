# M89 (d1): at the one-cell minimizer, do all four W_j share one axis (same sense) and have angle pi/4?
import numpy as np
from scipy.optimize import minimize
exec(open('cell_copy.py').read().split('res=[]')[0])
rng=np.random.default_rng(5); worst=0; angs=[]
for r in range(30):
    o=minimize(cost,rng.normal(size=9)*1.5,method='BFGS',options={'gtol':1e-10})
    W=[su2(o.x[3*j:3*j+3]) for j in range(3)]; W.append(np.linalg.inv(W[0]@W[1]@W[2])@(-np.eye(2)))
    vecs=[]; 
    for w in W:
        a=np.arccos(np.clip(np.trace(w).real/2,-1,1)); angs.append(a)
        v=np.array([np.imag(w[0,1]+w[1,0])/2, np.real(w[1,0]-w[0,1])/2, np.imag(w[0,0]-w[1,1])/2]); vecs.append(v/np.linalg.norm(v))
    worst=max(worst, max(1-vecs[0]@v for v in vecs))
print("max (1 - n_1.n_j) over restarts:", f"{worst:.2e}", " angle range:", f"{min(angs):.6f}..{max(angs):.6f}", " pi/4 =", f"{np.pi/4:.6f}")
