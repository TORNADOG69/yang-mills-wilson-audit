# M199 (C/N): how far in beta the cube-tree sector alone allows a Kotecky-Preiss solution, with the rigorous animal bound (e*Delta, Delta = 60)
# and with an optimistic branching (Delta, no e), for the weight w = 4u^6 per elementary cube; plus the thin plaquette-glued chain ratio 18.6 u^4.
import numpy as np
from scipy.special import iv
def S(a,w,branch): r=branch*w*np.exp(12*a); return (12*w*np.exp(12*a)/(1-r)) if r<1 else np.inf
for beta in np.arange(0.8,2.01,0.1):
    u=iv(2,beta)/iv(1,beta); w=4*u**6
    ok_r=any(S(a,w,np.e*60)<=a for a in np.linspace(1e-3,0.5,500))
    ok_o=any(S(a,w,60)<=a for a in np.linspace(1e-3,0.5,500))
    print(f"beta {beta:.1f}  u {u:.4f}  cube-tree KP (e*60): {'yes' if ok_r else 'no '}   (60, optimistic): {'yes' if ok_o else 'no '}   thin-chain ratio 18.6u^4 = {18.6*u**4:.3f}")
