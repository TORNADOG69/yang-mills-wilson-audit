import numpy as np, subprocess, sys
sys.path.insert(0,'.'); from rd import load; from z2exact import exact
for (d,n,beta) in [(2,3,0.7),(2,4,1.0),(3,2,1.0),(3,2,0.5)]:
    Lt=n+2
    def sco(s):
        x=[0]*d
        for m in range(d-1,-1,-1): x[m]=s%Lt; s//=Lt
        return x
    bh=lambda l: -1.0 if (((l[0]*d+l[1])*2654435761)>>16)&1 else 1.0
    ex,pcs=exact(d,n,beta,bh); ec,_=exact(d,n,beta,lambda l:1.0)
    subprocess.run(['/tmp/bx',str(d),str(n),str(beta),'hash','200','200000','11','1'],stdout=open('/tmp/z.bin','wb'),stderr=subprocess.DEVNULL)
    pc,jc,F,D=load('/tmp/z.bin'); mc=F.mean(0)
    # binned error
    b=F[:len(F)//50*50].reshape(50,-1,F.shape[1]).mean(1); er=b.std(0)/np.sqrt(50)
    o=[[tuple(p) for p in pc].index(tuple(q)) for q in pcs]
    print(d,n,beta,"exact-hash",np.round(ex,4),"\n   exact-cold",np.round(ec,4),"\n   mc",np.round(mc[o],4),"max|z|",np.abs((mc[o]-ex)/er[o]).max().round(2))
