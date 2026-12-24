import numpy as np, itertools
from w_closed import W
grid=np.linspace(0,np.pi,25)[1:]
for K in (4,8,16,48):
    r=min(((2*c[0]+c[1]+W(c,K))/c[0],tuple(np.round(c,2))) for c in (np.array(sorted(t,reverse=True)) for t in itertools.combinations_with_replacement(np.concatenate([[0],grid]),3)) if c[0]>0)
    print(f"K={K}: min over the Cartan chart of (2c_max + c_2nd + W(c))/c_max = {r[0]:.4f} at {r[1]};  at c=(pi,0,0): {(2*np.pi+W((np.pi,0,0),K))/np.pi:.4f}",flush=True)
print("continuum check W(pi,0,0) K=96:",W((np.pi,0,0),96))
