import numpy as np,sys
sys.path.insert(0,'lane-d/d42'); from rd import depth
from lineE import bmeans
R='lane-d/d42-raw'
n=4
pc,Mc=bmeans(f'{R}/C_n4_cold_rot0_sel1.bin'); _,Mv=bmeans(f'{R}/C_n4_vortex_rot0_sel1.bin')
d=Mv-Mc; mu=d.mean(0); er=d.std(0,ddof=1)/np.sqrt(len(d)); r=depth(pc,n)
o=np.argsort(-np.abs(mu/er))
print("vortex - cold, n=4 central-line plaquettes (CRN, 10 batches); top |z|:")
for i in o[:12]: print("  face",pc[i],"depth",r[i],f"cold {Mc.mean(0)[i]:.4f} vortex {Mv.mean(0)[i]:.4f} diff {mu[i]:+.4f}({er[i]:.4f}) z {mu[i]/er[i]:+.1f}")
for rr in sorted(set(r)):
    k=r==rr; print(f" depth {rr}: rms z {np.sqrt(((mu[k]/er[k])**2).mean()):.2f} max|diff| {np.abs(mu[k]).max():.4f}")
