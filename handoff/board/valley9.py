# Path-integral MC for the 9-variable valley QM h = 1/2 |p|^2 + 1/2 sum_{i<j} |C_i x C_j|^2, C_i in R^3 (i spatial, components color).
# Euclidean time step eps, N slices, periodic. Correlators of color-singlet operators: A1: sum_i |C_i|^2 ; E: |C_1|^2 - |C_2|^2 ;
# T2: C_1.C_2 (+ perms). Large beta = N eps so ground-state dominated. Effective masses give e_n - e_0 in the singlet sector.
import numpy as np, sys, time
eps=float(sys.argv[1]); N=int(sys.argv[2]); sweeps=int(sys.argv[3]); seed=int(sys.argv[4])
rng=np.random.default_rng(seed)
X=rng.normal(size=(N,3,3))*0.5
def V(x):  # x (...,3,3): rows i spatial, cols color
    c12=np.cross(x[...,0,:],x[...,1,:]); c23=np.cross(x[...,1,:],x[...,2,:]); c13=np.cross(x[...,0,:],x[...,2,:])
    return 0.5*((c12**2).sum(-1)+(c23**2).sum(-1)+(c13**2).sum(-1))
step=0.5*np.sqrt(eps)
def sweep():
    for par in (0,1):
        idx=np.arange(par,N,2)
        for comp in range(9):
            i,a=divmod(comp,3)
            old=X[idx].copy(); new=old.copy(); new[:,i,a]+=rng.uniform(-step,step,len(idx))
            xp=X[(idx+1)%N]; xm=X[(idx-1)%N]
            def S(y): return ((y-xp)**2).sum((1,2))/(2*eps)+((y-xm)**2).sum((1,2))/(2*eps)+eps*V(y)
            dS=S(new)-S(old); acc=np.log(rng.random(len(idx)))<-dS
            X[idx[acc]]=new[acc]
def ops(x):
    r=(x**2).sum(-1)   # |C_i|^2, shape (N,3)
    A=r.sum(-1); E=r[:,0]-r[:,1]; T=(x[:,0,:]*x[:,1,:]).sum(-1)
    return np.stack([A,E,T])
t0=time.time()
for _ in range(2000): sweep()
taus=np.arange(0,int(4/eps)+1)
nb=10; per=sweeps//nb; blocks=[]
for b in range(nb):
    acc=np.zeros((3,len(taus))); m=np.zeros(3)
    for _ in range(per):
        sweep(); O=ops(X); m+=O.mean(1)
        for k,t in enumerate(taus): acc[:,k]+=(O*np.roll(O,-t,axis=1)).mean(1)
    blocks.append((acc/per,m/per))
def meff(bl):
    C=np.mean([a-np.outer(mm,np.ones(len(taus)))*mm[:,None] for a,mm in bl],0)
    return C
Cf=meff(blocks); jk=[meff(blocks[:k]+blocks[k+1:]) for k in range(nb)]
names=['A1','E','T2']
for o in range(3):
    line=[]
    for t in [int(0.5/eps),int(1/eps),int(1.5/eps),int(2/eps),int(2.5/eps)]:
        dt=int(0.5/eps)
        m=np.log(Cf[o,t]/Cf[o,t+dt])/(dt*eps) if Cf[o,t+dt]>0 else np.nan
        ms=[np.log(c[o,t]/c[o,t+dt])/(dt*eps) if c[o,t+dt]>0 and c[o,t]>0 else np.nan for c in jk]
        err=np.sqrt((nb-1)/nb*np.nansum((np.array(ms)-np.nanmean(ms))**2))
        line.append(f"t={t*eps:.1f}: {m:.3f}±{err:.3f}")
    print(f"{names[o]}: "+"  ".join(line),flush=True)
print(f"eps={eps} N={N} sweeps={sweeps} <V>={V(X).mean():.3f} time={time.time()-t0:.0f}s")
