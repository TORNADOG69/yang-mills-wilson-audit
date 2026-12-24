import numpy as np, sys, glob
def eff(fn,nbin=40):
    d=np.load(fn); ops=d['ops']; L=int(d['L']); T=int(d['T']); ops=ops[ops.shape[0]//10:]
    wl=ops[:,:,1:4,:]
    series={'plaq s0':ops[:,0,0,:],'plaq s2':ops[:,1,0,:],'plaq s4':ops[:,2,0,:],
            'w^2 s2':(wl[:,1]**2).sum(1),'w^2 s4':(wl[:,2]**2).sum(1)}
    print(f"L={L} beta={float(d['beta'])} N={ops.shape[0]}")
    for k,O in series.items():
        O=O-O.mean(); F=np.fft.fft(O,axis=-1); C=np.real(np.fft.ifft(F.conj()*F,axis=-1))/T
        n=C.shape[0]//nbin*nbin; Cb=C[:n].reshape(nbin,-1,T).mean(1)
        def m(c): c=0.5*(c+np.roll(c[::-1],1)); return np.log(c[1:5]/c[2:6])
        full=m(Cb.mean(0)); jk=np.array([m(np.delete(Cb,b,0).mean(0)) for b in range(nbin)]); e=np.sqrt((nbin-1)*np.nanvar(jk,0))
        print(f"   {k:8s} E*P(t=1..4): "+' '.join(f"{x*L:6.2f}({y*L:.2f})" for x,y in zip(full,e)))
for fn in sys.argv[1:]: eff(fn)
