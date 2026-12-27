import numpy as np, subprocess, sys
sys.path.insert(0,'.'); from rd import load; from z2exact import exact
def run(d,n,beta,bc,nme,seed,fd=None):
    a=['/tmp/bx',str(d),str(n),str(beta),bc,'200',str(nme),str(seed),'1']
    if fd is not None: a+=[str(fd),'1']
    subprocess.run(a,stdout=open('/tmp/z.bin','wb'),stderr=subprocess.DEVNULL); return load('/tmp/z.bin')
for (d,n,beta) in [(2,3,0.7),(2,4,1.0),(3,2,1.0)]:
    Lt=n+2
    def sco(s):
        x=[0]*d
        for m in range(d-1,-1,-1): x[m]=s%Lt; s//=Lt
        return x
    bnd=lambda l: -1.0 if (l[1]==0 and sco(l[0])[1]==0) else 1.0
    ex,pcs=exact(d,n,beta,bnd)
    pc,jc,F,D=load('/dev/null') if False else run(d,n,beta,'center',200000,7)
    mc=F.mean(0); er=F.std(0)/np.sqrt(len(F))*3  # (crude, ~3x for autocorr)
    order=[ [tuple(p) for p in pc].index(tuple(q)) for q in pcs]
    z=(mc[order]-ex)/er[order]
    print(d,n,beta,"faces",len(ex),"exact",np.round(ex[:4],4),"mc",np.round(mc[order][:4],4),"max|z| (3x naive err)",np.abs(z).max().round(2))
