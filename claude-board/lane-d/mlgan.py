import sys, numpy as np, scipy.linalg as sl
NO=3; W=4
def parse(fns):
    A=[];K=[]
    for fn in fns:
        a=[];k=[]
        for l in open(fn):
            if l[0]=='A': a.append(list(map(float,l.split()[1:])))
            elif l[0]=='K': k.append(list(map(float,l.split()[1:])))
        n=min(len(a),len(k)); A+=a[:n]; K+=k[:n]
    return np.array(A), np.array(K)
def cmat(A,K,T):
    D=W-1; Tm=T//2; A=A.reshape(len(A),NO,T); K=K.reshape(len(K),NO,NO,T,D)
    inter=[t for t in range(T) if t%W]; mu=A[:,:,inter].mean(axis=(0,2))
    C=np.zeros((Tm+1,NO,NO)); n=np.zeros(Tm+1); Cs=np.zeros((Tm+1,NO,NO)); ns=np.zeros(Tm+1)
    dA=A-mu[None,:,None]
    for t in inter:
        for d in range(D):
            if t+d<T and (t+d)%W and t//W==(t+d)//W:
                M=K[:,:,:,t,d].mean(0)+np.einsum('ni,nj->ij',dA[:,:,t],dA[:,:,t+d])/len(A); Cs[d]+=0.5*(M+M.T); ns[d]+=1
    for i,t1 in enumerate(inter):
        for t2 in inter[i+1:]:
            if t1//W==t2//W: continue
            s=min(t2-t1,T-(t2-t1)); M=np.einsum('ni,nj->ij',dA[:,:,t1],dA[:,:,t2])/len(A); C[s]+=0.5*(M+M.T); n[s]+=1
    return np.array([C[s]/n[s] if n[s] else Cs[s]/ns[s] for s in range(Tm+1)])
def gevp_masses(C,T,t0=1):
    out=[]; lam=[]
    for t in range(len(C)):
        w=sl.eigh(C[t],C[t0],eigvals_only=True); lam.append(np.sort(w)[::-1][0])
    lam=np.array(lam)
    for t in range(len(lam)-1):
        r=lam[t+1]/lam[t]
        from scipy.optimize import brentq
        try: out.append(brentq(lambda m: np.cosh(m*(t+1-T/2))/np.cosh(m*(t-T/2))-r,1e-6,20))
        except Exception: out.append(np.nan)
    return np.array(out)
def single(C,T,o):
    c=C[:,o,o]; out=[]
    from scipy.optimize import brentq
    for t in range(len(c)-1):
        r=c[t+1]/c[t]
        try: out.append(brentq(lambda m: np.cosh(m*(t+1-T/2))/np.cosh(m*(t-T/2))-r,1e-6,20))
        except Exception: out.append(np.nan)
    return np.array(out)
def jk(A,K,f,nb=30):
    n=len(A)//nb*nb; bs=n//nb; full=f(A[:n],K[:n]); reps=[]
    for i in range(nb):
        m=np.ones(n,bool); m[i*bs:(i+1)*bs]=False; reps.append(f(A[:n][m],K[:n][m]))
    reps=np.array(reps); return full,np.sqrt((nb-1)*np.nanvar(reps,axis=0))
name=sys.argv[1]; fns=sys.argv[2:]; A,K=parse(fns); T=A.shape[1]//NO
print(f"{name}: nouter={len(A)} T={T}")
for o in range(NO):
    m,e=jk(A,K,lambda a,k: single(cmat(a,k,T),T,o)); print(f"  op{o} m_cosh: "+" ".join(f"{x:.3f}({y:.3f})" for x,y in zip(m,e)))
for t0 in (0,1):
    m,e=jk(A,K,lambda a,k: gevp_masses(cmat(a,k,T),T,t0)); print(f"  GEVP t0={t0} m: "+" ".join(f"{x:.3f}({y:.3f})" for x,y in zip(m,e)))
