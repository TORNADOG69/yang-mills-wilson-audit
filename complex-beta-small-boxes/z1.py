import sys
pre,z0,rng=sys.argv[1:4]
from final import *
for tw in (0,1):
    E,R=load(tw)
    if not R: continue
    nb=R[0][1].shape[0]; d=wham(E,[(b,h.sum(0)) for b,h in R]); z=zero(d,z0c:=complex(z0)); J=np.array([zero(wham(E,[(b,h.sum(0)-h[k]) for b,h in R]),z) for k in range(nb)]); er=lambda v:np.sqrt((nb-1)/nb*((v-v.mean())**2).sum())
    print(pre,'Ztw' if tw else 'Z','%.4f%+.4fi err %.4f %.4f'%(z.real,z.imag,er(J.real),er(J.imag)))
