import numpy as np, sys
L=16
for f in sys.argv[1:]:
    rows=[l for l in open(f) if 'MO' in l][200:]
    mo=np.array([float(l.split('MO')[1].split()[0]) for l in rows]); ts=np.array([[float(x) for x in l.split('MO')[1].split()[1:1+L]] for l in rows])
    pl=np.array([[float(x) for x in l.split()[3:3+L]] for l in rows]); P=np.array([float(l.split()[1]) for l in rows])
    def C(a,b): a=a-a.mean(); b=b-b.mean(); return np.array([np.mean(a*np.roll(b,-d,axis=1)) for d in range(5)])
    def stat(I): cm=C(ts[I],ts[I]); cp=C(pl[I],pl[I]); return np.concatenate([cm[1:]/cm[0], cp[1:]/cp[0], [C(ts[I],pl[I])[0]/np.sqrt(cm[0]*cp[0])]])
    n=len(rows); nb=20; bl=np.array_split(np.arange(n),nb); F=stat(np.arange(n))
    J=np.array([stat(np.concatenate([b for k,b in enumerate(bl) if k!=i])) for i in range(nb)]); e=np.sqrt((nb-1)*J.var(0))
    fmt=lambda a,b:" ".join(f"{x:.3f}({y:.3f})" for x,y in zip(a,b))
    print(f"{f}: P {P.mean():.4f} rho_mono {mo.mean():.4f} | mono C(t)/C0 t=1..4: {fmt(F[0:4],e[0:4])} | plaq C(t)/C0: {fmt(F[4:8],e[4:8])} | corr {F[8]:.3f}({e[8]:.3f})")
