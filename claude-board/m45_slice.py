# Local Coulomb-slice constant: N(a,chi) = d*a'(chi) - d*a - FP chi, ratio |N| / (|a||chi| + |chi|^2), K^3 slice, twisted vacuum.
import numpy as np, itertools
K=4; D=3
sig=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def ex(v):
    t=np.linalg.norm(v)/2
    if t<1e-15: return np.eye(2,dtype=complex)
    n=v/np.linalg.norm(v); return np.cos(t)*np.eye(2)+1j*np.sin(t)*sum(n[k]*sig[k] for k in range(3))
def lg(U):  # SU(2) -> R^3 with U = ex(v)
    c=np.real(np.trace(U))/2
    w=np.array([np.imag(np.trace(U@s))/2 for s in sig]); sw=np.linalg.norm(w)
    t=np.arctan2(sw,c)
    return 2*w*(t/sw if sw>1e-300 else 1.0)
sites=list(itertools.product(range(K),repeat=D)); idx={s:i for i,s in enumerate(sites)}
def sh(x,mu,s=1): y=list(x); y[mu]=(y[mu]+s)%K; return tuple(y)
Om=[1j*s for s in sig]
def vac(x,mu): return Om[mu] if x[mu]==K-1 else np.eye(2)
def Ad(U):
    return np.array([[0.5*np.real(np.trace(sig[a]@U@sig[b]@U.conj().T)) for b in range(3)] for a in range(3)])
def gauge(a,chi):
    # link variable U = vac * ex(a); g.U(x,mu) = g(x) U g(x+mu)^-1 ; a' = log(vac^-1 g.U)
    out={}
    for x in sites:
        for mu in range(D):
            U=vac(x,mu)@ex(a[x,mu]); gU=ex(chi[x])@U@ex(chi[sh(x,mu)]).conj().T
            out[x,mu]=lg(vac(x,mu).conj().T@gU)
    return out
def dstar(a):  # covariant divergence at vacuum: sum_mu a(x,mu) - Ad(vac(x-mu))^{-1} a(x-mu,mu)  (transport to x)
    return {x: sum(a[x,mu]-Ad(vac(sh(x,mu,-1),mu)).T@a[sh(x,mu,-1),mu] for mu in range(D)) for x in sites}
def nrm(d): return np.sqrt(sum(np.sum(v**2) for v in d.values()))
rng=np.random.default_rng(3)
# Coulomb-gauge small a: project random a onto ker d* numerically via least squares in chi-linearization
worst=0
for trial in range(40):
    ra=rng.uniform(0.01,0.1); rc=rng.uniform(0.01,0.2)
    a={k:rng.normal(size=3) for k in [(x,mu) for x in sites for mu in range(D)]}
    s=ra/nrm(a); a={k:v*s for k,v in a.items()}
    chi={x:rng.normal(size=3) for x in sites}; s=rc/nrm(chi); chi={k:v*s for k,v in chi.items()}
    lin=dstar(gauge({k:0*v for k,v in a.items()},chi))   # FP chi at the vacuum (approx, includes O(chi^2))
    # first-order FP chi via small-scaling
    e=1e-6; chis={k:v*e for k,v in chi.items()}; FPc={x:v/e for x,v in dstar(gauge({k:0*v for k,v in a.items()},chis)).items()}
    N={x: dstar(gauge(a,chi))[x]-dstar(a)[x]-FPc[x] for x in sites}
    na,nc=nrm(a),nrm(chi); worst=max(worst,nrm(N)/(na*nc+nc**2))
print("max |N|/(|a||chi|+|chi|^2) =",round(worst,4))
zero={k:0*v for k,v in a.items()}
for (ra,rc) in [(0,0.1),(0,0.01),(0.1,1e-3),(0.01,1e-3),(0.1,1e-2)]:
    a1={k:v*(ra/nrm(a) if ra>0 else 0) for k,v in a.items()}; c1={k:v*rc/nrm(chi) for k,v in chi.items()}
    e=1e-6; FPc={x:v/e for x,v in dstar(gauge(zero,{k:v*e/rc for k,v in c1.items()})).items()}; FPc={x:v*rc for x,v in FPc.items()}
    dg=dstar(gauge(a1,c1)); da=dstar(a1)
    N={x: dg[x]-da[x]-FPc[x] for x in sites}
    print(ra,rc, "|N| =",nrm(N), " |N|/(ra rc + rc^2) =", nrm(N)/(ra*rc+rc**2), " d*a =", nrm(da))
