import numpy as np,sys
for f in sys.argv[1:]:
    rows=[l.split('|') for l in open(f) if l.strip()]
    if not rows: continue
    for k in range(len(rows[0])):
        try: Z=np.array([[float(x) for x in r[k].split('SD')[1].split()] for r in rows])
        except: continue
        def est(Z):
            lapF,lapA,ff,fa,aa=Z.mean(0); return np.linalg.solve(np.array([[ff,fa],[fa,aa]]),-np.array([lapF,lapA]))
        b=est(Z); nb=10; idx=np.array_split(np.arange(len(Z)),nb)
        jk=np.array([est(np.delete(Z,i,0)) for i in idx]); err=np.sqrt((nb-1)*((jk-jk.mean(0))**2).mean(0))
        print(f,'k%d'%k,'bF=%.3f(%.3f) bA=%.3f(%.3f)'%(b[0],err[0],b[1],err[1]))
