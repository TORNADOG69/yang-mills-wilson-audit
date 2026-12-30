# free field: law of beta*S_cell(flowed) for one colour, cell side l, flow time l^2/16, infinite-volume limit via torus side 4l. Generating function = det(1 - 2c Q)^(-1/2)
import numpy as np
for l in (2,3,4,5):
    n=4*l;p=2*np.pi*np.arange(n)/n;ph=[p.reshape([-1 if i==m else 1 for i in range(4)]) for m in range(4)]
    z=[1-np.exp(1j*q) for q in ph];lam=sum(abs(w)**2 for w in z);lam[0,0,0,0]=1
    N=l*l;sm=(1-lam/16)**(2*N);sm[0,0,0,0]=0
    pl=[(m,k) for m in range(4) for k in range(m)]
    # covariance of F_mk,F_rs = <(dA)(dA)>, A propagator 1/lam (action 1/2 sum F^2 = beta S)
    cov={}
    for i,(m,k) in enumerate(pl):
        for j,(r,s) in enumerate(pl):
            f=0
            for (a,za,sa) in ((k,z[m],1),(m,z[k],-1)):
                for (b,zb,sb) in ((s,z[r],1),(r,z[s],-1)):
                    if a==b: f=f+sa*sb*za*zb.conj()
            cov[i,j]=np.fft.ifftn(f*sm/lam).real if np.ndim(f) else np.zeros((n,)*4)
    X=np.array(np.unravel_index(np.arange(l**4),(l,)*4)).T;d=(X[:,None]-X[None])%n
    Q=np.block([[cov[i,j][d[...,0],d[...,1],d[...,2],d[...,3]] for j in range(6)] for i in range(6)])
    w=np.linalg.eigvalsh((Q+Q.T)/2)
    print("l %d mean of beta*S per colour %.4f (unsmoothed %.1f), largest eigenvalue %.4f, log E exp(S beta/4) per colour %.4f"%(l,w.sum()/2,1.5*l**4,w[-1],-.5*np.log(1-w/4).sum()),flush=True)
