import numpy as np, itertools, sys
from w_closed import W
grid=np.linspace(0,np.pi,25)
for K in (4,6,8,12,16,24,32,48):
    best=(1e9,None); crude=(1e9,None)
    for c in itertools.combinations_with_replacement(grid,3):
        c=np.array(sorted(c,reverse=True)); 
        if c[0]<1e-9: continue
        w=W(c,K); b=2*c[0]+c[1]
        if b+w<best[0]: best=(b+w,tuple(np.round(c,3)))
        if c.sum()+w<crude[0]: crude=(c.sum()+w,tuple(np.round(c,3)))
    print(f"K={K}: W(pi,0,0)={W((np.pi,0,0),K):+.4f}  min sharpened barrier (2c_max+c_2nd+W) = {best[0]:+.4f} at {best[1]}  | crude (sum|c|+W) min = {crude[0]:+.4f} at {crude[1]}",flush=True)
