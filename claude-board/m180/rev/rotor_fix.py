# M177 rotor with quaternion convention: link exp(phi*i), action beta*(1-cos) per plaquette -> holonomy phase Phi=W*phi,
# period 2pi, per-step variance g^2/(4W) (M177 used g^2/W on period 2pi, i.e. theta=2*Phi on the wrong period). Weyl: -log2 for the triple.
import numpy as np
def kern(x,v,M=40):
    n=np.arange(-M,M+1); return np.exp(-(x[:,None]+2*np.pi*n)**2/(2*v)).sum(1)/np.sqrt(2*np.pi*v)
def mi(v1,v2,n=8192):
    x=np.linspace(-np.pi,np.pi,n,endpoint=False); p=kern(x,v1)*kern(x,v2); p/=p.sum()*(2*np.pi/n); m=p>0
    return float(np.log(2*np.pi)+(p[m]*np.log(p[m])).sum()*(2*np.pi/n))
for beta in [2.5,4,8,16]:
    g2=4/beta; old=3*mi(g2/2,g2/2); new=3*mi(g2/8,g2/8)-np.log(2)
    print(f"beta {beta:5.1f}  M177 {old:.3f}  corrected {new:.3f}  diff {new-old:+.3f}")
