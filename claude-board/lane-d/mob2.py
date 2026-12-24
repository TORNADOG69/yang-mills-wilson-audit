import sys,numpy as np, glob
for b in ['2.3','2.5']:
    rows=[l for f in sorted(glob.glob(f'mo24_b{b}_s*.txt')) for l in open(f) if '|' in l]
    for k in (0,1,2):
        mo=[];pl=[]
        for l in rows:
            seg=l.split('|')[k]
            if 'MO' not in seg: continue
            a=seg.split('MO')[1]; m=a.split('PL')[0].split(); p=a.split('PL')[1].split()
            mo.append([float(x) for x in m]); pl.append([float(x) for x in p])
        if not mo: continue
        mo=np.array(mo); pl=np.array(pl); L=mo.shape[1]; n=len(mo)
        def C(a,c): a=a-a.mean(); c=c-c.mean(); return np.array([np.mean(a*np.roll(c,-d,axis=1)) for d in range(min(4,L//2+1))])
        def st(I): cm=C(mo[I],mo[I]); cp=C(pl[I],pl[I]); return np.concatenate([cm[1:]/cm[0],cp[1:]/cp[0],[C(mo[I],pl[I])[0]/np.sqrt(cm[0]*cp[0])]])
        F=st(np.arange(n)); nb=20; bl=np.array_split(np.arange(n),nb)
        J=np.array([st(np.concatenate([x for i2,x in enumerate(bl) if i2!=i])) for i in range(nb)]); e=np.sqrt((nb-1)*J.var(0))
        h=(len(F)-1)//2
        f=lambda a,b_:" ".join(f"{x:.3f}({y:.3f})" for x,y in zip(a,b_))
        print(f"beta {b} k{k} L={L} n={n} rho={mo.mean()/L**3:.3f} mono C/C0 t=1..: {f(F[:h],e[:h])} | plaq: {f(F[h:2*h],e[h:2*h])} | corr {F[-1]:.2f}")
