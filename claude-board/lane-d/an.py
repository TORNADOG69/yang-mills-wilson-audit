import numpy as np, glob, sys
for g in ['su2','u1']:
    R=[]
    for fn in glob.glob(f'/home/claude/laned/d21/{g}_s*.txt'):
        for l in open(fn):
            a=l.split()
            if len(a)==10: R.append(list(map(float,a[1:])))
    R=np.array(R); n=len(R)
    if n<4: print(g,n); continue
    f=R[:,0]; varf=f.var()
    def est(X):
        out=[]
        for d in range(4):
            m1=X[:,1+2*d]; m2=X[:,2+2*d]; out.append(np.mean(m1*m2)-np.mean(m1)*np.mean(m2))
        return np.array(out)
    E=est(R); nb=10; blk=np.array_split(np.arange(n),nb)
    J=np.array([est(R[np.concatenate([b for k,b in enumerate(blk) if k!=i])]) for i in range(nb)]); e=np.sqrt((nb-1)*J.var(0))
    print(g, "n =",n, " Var f =",f"{varf:.4g}")
    for d in range(4): print(f"  d={d+1}: Var_b E[f|b] = {E[d]:.3e} ({e[d]:.1e})   / Var f = {E[d]/varf:.3e}")
