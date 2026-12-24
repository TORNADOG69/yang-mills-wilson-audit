import numpy as np, sys
# connected correlator of time-slice plaquette sums, per-(orientation,t) mean removed (fiber breaks translations by 2); jackknife over 30 bins
for fn in sys.argv[1:]:
    d=np.load(fn); O=d['ops']; O=O[len(O)//10:]
    n,no,T=O.shape; O=O-O.mean(axis=0,keepdims=True)
    C=np.zeros((n,T))
    for dt in range(T): C[:,dt]=(O*np.roll(O,-dt,axis=2)).mean(axis=(1,2))
    nb=30; m=n//nb*nb; Cb=C[:m].reshape(nb,-1,T).mean(1)
    def eff(c):
        c=0.5*(c+np.roll(c[::-1],1)); return c[:5]/c[0], np.log(np.abs(c[0:3]/c[1:4]))
    r,mf=eff(Cb.mean(0)); jk=np.array([eff(np.delete(Cb,i,0).mean(0))[1] for i in range(nb)]); e=np.sqrt((nb-1)*jk.var(0))
    jr=np.array([eff(np.delete(Cb,i,0).mean(0))[0] for i in range(nb)]); er=np.sqrt((nb-1)*jr.var(0))
    print(f"{fn:22s} n={n} C(t)/C(0) t=1..4: "+' '.join(f"{a:+.4f}({b:.4f})" for a,b in zip(r[1:],er[1:]))+"  m_eff t=0,1,2: "+' '.join(f"{a:.2f}({b:.2f})" for a,b in zip(mf,e)))
