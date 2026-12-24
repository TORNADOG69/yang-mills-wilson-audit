import numpy as np,glob,sys
for pat in sys.argv[1:]:
    R=np.array([list(map(float,l.split()[1:])) for f in glob.glob(pat) for l in open(f) if l.startswith('O')])
    if len(R)<5: print(pat,len(R)); continue
    m=R[:,0]; a11=R[:,1::2]; a12=R[:,2::2]; n=len(R)
    # jackknife-ish via blocks
    nb=min(20,n); idx=np.array_split(np.arange(n),nb)
    def est(I):
        pm=m[I].mean(); full=a11[I].mean(0)-pm**2; fib=a11[I].mean(0)-a12[I].mean(0); return full,fib
    F,B=est(np.arange(n)); Js=[est(np.setdiff1d(np.arange(n),I)) for I in idx]
    eF=np.sqrt((nb-1)*np.var([j[0] for j in Js],0)); eB=np.sqrt((nb-1)*np.var([j[1] for j in Js],0))
    print(pat,"n",n); print(" r   full_conn        fiber_cov        fiber/full")
    for r in range(len(F)): print(f" {r}  {F[r]:.3e}({eF[r]:.1e})  {B[r]:.3e}({eB[r]:.1e})  {B[r]/F[r]:.3f}")
