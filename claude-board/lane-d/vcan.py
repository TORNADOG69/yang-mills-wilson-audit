import numpy as np, glob, sys
L=12
rows=[]
for fn in sorted(glob.glob(sys.argv[1] if len(sys.argv)>1 else 'vc_b2.3_s*.txt')):
    for l in open(fn):
        a=l.split()
        if len(a)!=3+8*L: continue
        v=np.array(list(map(float,a[3:])))
        rows.append((v[:4*L].reshape(4,L), v[4*L:].reshape(4,L)))
n=len(rows); print("configs",n)
Sc=np.array([r[0] for r in rows]); Sv=np.array([r[1] for r in rows])
def corr(A,B):
    a=A-A.mean(); b=B-B.mean()
    C=np.zeros(L//2+1)
    for t in range(L//2+1): C[t]=np.mean(a*np.roll(b,-t,axis=2))
    return C
def full(idx):
    A=Sc[idx]; B=Sv[idx]
    return corr(A,A),corr(B,B),corr(A,B)
nb=min(20,n); blk=np.array_split(np.arange(n),nb)
F=full(np.arange(n)); J=[full(np.concatenate([b for k,b in enumerate(blk) if k!=i])) for i in range(nb)]
names=["plaq-plaq","vortex-vortex","plaq-vortex"]
for k in range(3):
    C=F[k]; Cj=np.array([j[k] for j in J]); e=np.sqrt((nb-1)*Cj.var(0))
    meff=[np.log(C[t]/C[t+1]) if C[t]>0 and C[t+1]>0 else np.nan for t in range(L//2)]
    mj=np.array([[np.log(c[t]/c[t+1]) if c[t]>0 and c[t+1]>0 else np.nan for t in range(L//2)] for c in Cj]); me=np.sqrt((nb-1)*np.nanvar(mj,0))
    print(names[k]); 
    for t in range(L//2): print(f"  t={t} C={C[t]:.4g}({e[t]:.2g})  C/C0={C[t]/C[0]:.4g}  meff={meff[t]:.3f}({me[t]:.3f})")
