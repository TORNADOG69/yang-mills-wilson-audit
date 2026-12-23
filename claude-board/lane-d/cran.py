import numpy as np, sys, glob
for fn in sorted(glob.glob('cr_b*.txt')):
    D=np.array([l.split()[1:] for l in open(fn) if l.startswith('W')],float).reshape(-1,4,4)
    def chi(D,R): W=D.mean(0); return -np.log(W[R-1,R-1]*W[R-2,R-2]/W[R-1,R-2]**2)
    out=[]
    for R in (2,3):
        f=chi(D,R); nb=20; n=len(D)//nb*nb; reps=[chi(np.delete(D[:n],slice(i*(n//nb),(i+1)*(n//nb)),0),R) for i in range(nb)]
        out.append(f"chi({R})={f:.3f}({np.sqrt((nb-1)*np.var(reps)):.3f})")
    print(fn, 'n=%d'%len(D), 'plaq=%.4f'%D.mean(0)[0,0], *out)
