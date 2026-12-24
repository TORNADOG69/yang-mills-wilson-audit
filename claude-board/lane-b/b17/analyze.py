#!/usr/bin/env python3
import numpy as np, sys, glob, scipy.linalg as sl
def corr(O):  # O: (nconf, nop, T) -> (nconf, nop, nop, T) time-averaged
    T=O.shape[-1]; F=np.fft.fft(O,axis=-1)
    C=np.real(np.fft.ifft(F[:,:,None,:].conj()*F[:,None,:,:],axis=-1))/T
    return C
def analyze(fn,nbin=50):
    d=np.load(fn); ops=d['ops']; L=int(d['L']); T=int(d['T'])
    N=ops.shape[0]; ops=ops[N//10:]  # drop extra therm
    wl=ops[:,:,1:4,:]     # (n, smear, dir, T)
    w2=(wl**2).sum(2)     # e=0 two-quantum ops (n, smear, T)
    gl=np.concatenate([ops[:,:,0,:],w2],axis=1); gl=gl-gl.mean(axis=(0,2),keepdims=True)
    res={}
    for name,O in (("0++ e=0",gl),("winding e!=0",None)):
        if O is None:
            C=np.mean([corr(wl[:,:,i,:]) for i in range(3)],axis=0)
        else: C=corr(O)
        n=C.shape[0]//nbin*nbin; C=C[:n].reshape(nbin,-1,*C.shape[1:]).mean(1)
        def meff(Cm,t0=1):
            Cs=0.5*(Cm+np.roll(Cm[...,::-1],1,axis=-1))
            A=Cs[...,t0]; out=[]
            for t in range(1,min(5,T//2)):
                try:
                    w=sl.eigh(Cs[...,t],A,eigvals_only=True); w1=sl.eigh(Cs[...,t+1],A,eigvals_only=True)
                    out.append(np.log(w.max()/w1.max()))
                except Exception: out.append(np.nan)
            return np.array(out)
        full=meff(C.mean(0)); jk=np.array([meff(np.delete(C,b,0).mean(0)) for b in range(nbin)])
        err=np.sqrt((nbin-1)*np.nanvar(jk,axis=0))
        res[name]=(full,err)
    return L,T,float(d['beta']),float(d['plaq'].mean()),res
for fn in sorted(glob.glob(sys.argv[1] if len(sys.argv)>1 else 'run_L*.npz'),key=lambda f:int(f.split('_L')[1].split('.')[0])):
    L,T,b,pl,res=analyze(fn)
    print(f"L={L} T={T} beta={b} plaq={pl:.4f}")
    for k,(m,e) in res.items():
        print("  ",k," aE_eff(t=1..):",' '.join(f"{x:.3f}({y:.3f})" for x,y in zip(m,e)),"  E*P:",' '.join(f"{x*L:.2f}" for x in m))
