# split boundary links into classes and give the noise-corrected rms |grad| per class and distance bin
import numpy as np,sys; sys.path.insert(0,'lane-d/d42/review2')
from recompute import load
n=int(sys.argv[1]); bc=sys.argv[2]; R='lane-d/d42-raw'
pc,jc,Cb,mF,per=load(f'{R}/A_n{n}_{bc}.bin'); B=len(Cb); C=Cb.mean(0); E2=Cb.var(0,ddof=1)/B
M2=(C**2).sum(2); N2=E2.sum(2); z2=M2/N2
cls=[]
for x in jc:
    mu=int(np.argmax(x%2)); s=x.copy()//2; e=s.copy(); e[mu]+=1   # start, end sites
    si=all(1<=v<=n for v in s); ei=all(1<=v<=n for v in e)
    if si or ei:
        v=s if si else e; nbl=sum((v[m]==1)+(v[m]==n) for m in range(4))  # number of boundary links at that surface site
        cls.append(('perp-start-int' if si else 'perp-end-int')+('-corner' if nbl>1 else '-flat'))
    else: cls.append('outer')
cls=np.array(cls)
dist=np.sqrt((((pc[:,None,:]-jc[None,:,:])/2.0)**2).sum(2))
for c in sorted(set(cls)):
    k=cls==c; m2=M2[:,k]; n2=N2[:,k]; d=dist[:,k]
    near=d<1.5
    v=(m2-n2)[near].mean() if near.any() else np.nan
    print(f'{c:22s} links {k.sum():4d}  rms z (all pairs) {np.sqrt(z2[:,k].mean()):.2f}  d<1.5: pairs {near.sum():5d} noise-corr rms {np.sign(v)*np.sqrt(abs(v)):.5f}  max|grad| {np.sqrt(m2.max()):.4f}')
