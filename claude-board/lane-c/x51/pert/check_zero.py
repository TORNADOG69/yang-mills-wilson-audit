import numpy as np, sys, time
sys.path.insert(0,'/home/claude/lc/x51/pert')
from x51_pendulum_toy import Chain
N=int(sys.argv[1]); g2=float(sys.argv[2]); Ng=int(sys.argv[3]) if len(sys.argv)>3 else None
c=Chain(N,g2,Ng=Ng); rr=1/(2*c.h.max())
print("N",N,"g2",g2,"Ng",c.Ng,"Lam",c.Lam)
for rho in [0.90,0.92,0.95,0.97,0.99]:
    w,n,mn=c.winding(rho*rr,maxjump=0.3); print(rho, round(w,3), n, mn)
# locate zero: scan angle on circle rho=0.99 for min |zeta| (normalized by exp(logn))
ph=np.linspace(-0.6,0.6,241)
for rho in [0.92,0.95,0.98]:
    v=[c.zeta(rho*rr*np.exp(1j*p)) for p in ph]; a=np.array([abs(z[0]) for z in v])
    k=np.argmin(a); print("rho",rho,"min|z| at phi",ph[k],a[k],"median",np.median(a))
