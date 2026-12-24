import numpy as np, sys
def load(fn,tag):
    return np.array([l.split()[1:] for l in open(fn) if l.startswith(tag+' ')],float)
def corr_cfg(X):  # X: (N, T) per-config time series -> per-config correlator averaged over origins
    N,T=X.shape; Xc=X-X.mean()  # global mean subtraction
    return np.array([[np.mean(Xc[n]*np.roll(Xc[n],-d)) for d in range(T//2+1)] for n in range(N)])
def jack(C,f,nb=20):
    n=len(C); bs=n//nb; C=C[:nb*bs]; full=f(C.mean(0))
    est=np.array([f(np.concatenate([C[:i*bs],C[(i+1)*bs:]]).mean(0)) for i in range(nb)])
    return full, np.sqrt((nb-1)*np.var(est,axis=0))
meff=lambda c: np.log(np.abs(c[:-1]/c[1:]))
for fn in sys.argv[1:]:
    G=load(fn,'G'); P=load(fn,'P'); N,T=G.shape
    Pd=P.reshape(N,T,3)
    CG=corr_cfg(G)
    CP=np.mean([corr_cfg(Pd[:,:,i]) for i in range(3)],axis=0)
    mg,eg=jack(CG,meff); mp,ep=jack(CP,meff)
    Pabs=np.abs(Pd.mean(1)).mean()/ (int(fn.split('_L')[1].split('.')[0])**2)
    print(f"{fn}: N={N} T={T} <|P|>/site={Pabs:.3f}")
    print("  0++  m_eff(t=0..4): "+"  ".join(f"{a:.3f}({b:.3f})" for a,b in zip(mg[:5],eg[:5])))
    print("  torelon m_eff(t=0..4): "+"  ".join(f"{a:.3f}({b:.3f})" for a,b in zip(mp[:5],ep[:5])))
