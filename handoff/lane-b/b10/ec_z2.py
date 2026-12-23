import sys
import numpy as np, sys
sys.path.insert(0, "/mnt/project-files/yang-mills/lanes-20261221/lane-b/b10")
from z2_3d_tm import mass
bs=[0.3,0.4,0.5,0.55,0.6,0.65,0.683,0.7,0.72,0.74,0.76,0.78,0.8,0.836,0.9]
def mp(b): return np.arctanh(np.tanh(2*b)**4)
for L in [2,3,4]:
    for b in bs:
        w=mass(b,L); m=np.log(w[0]/w[1]); bp=mp(b)
        w2=mass(bp,L); m2=np.log(w2[0]/w2[1])
        Lc=L//2
        m2c=np.nan
        if Lc>=2: w3=mass(bp,Lc); m2c=np.log(w3[0]/w3[1])
        print(f"L={L} beta={b:.3f} m(beta)={m:.4f}  beta'={bp:.4f} m(beta',L)={m2:.4f} m(beta',L/2)={m2c:.4f}  2m - m' (same L) = {2*m-m2:+.4f}",flush=True)
