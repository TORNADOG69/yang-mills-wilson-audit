# Dobrushin-Wasserstein (geodesic W1 on S^3) single-link coefficient: c = beta * sup_{w,e} sup_{f 1-Lip} Cov_w(f, <x,e>).
# Lower-bound check of the sup with test functions f = arcsin(<x,u>) for u in a few directions (1-Lipschitz in the geodesic metric).
import numpy as np
from scipy.special import iv
rng=np.random.default_rng(1); X=rng.normal(size=(2000000,4)); X/=np.linalg.norm(X,axis=1)[:,None]
def cov(beta,w,e,u):
    a=X@(beta*w); p=np.exp(a-a.max()); p/=p.sum()
    f=np.arcsin(np.clip(X@u,-1,1)); g=X@e
    return (p*f*g).sum()-(p*f).sum()*(p*g).sum()
e1=np.array([1.,0,0,0]); e2=np.array([0,1.,0,0])
for beta in [0.252,0.3]:
    for r in [0,1,3,6]:
        w=r*e1
        cpar=cov(beta,w,e1,e1); cperp=cov(beta,w,e2,e2)
        print(f"beta={beta} |w|={r}: Cov(arcsin<x,e>,<x,e>) e||w {cpar:.4f}  e perp w {cperp:.4f}   (w=0 exact K=0.2829)")
print("Wilson u(beta)=I2/I1:", {b: round(iv(2,b)/iv(1,b),5) for b in [0.252,0.27,0.3]})
