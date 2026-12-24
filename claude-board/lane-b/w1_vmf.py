# Chordal W1 Lipschitz constant of V -> vMF(beta V) on S^3, per unit beta|dV|, for dV = a*Vhat + b*u (u perp V).
# Reduce by symmetry to (theta, psi): w = (cos th, sin th cos ps, sin th sin ps * m), m in S^1; orbits are circles.
import numpy as np, ot
from scipy.special import ive
def run(kappa, ang, n1=36, n2=24):
    th=(np.arange(n1)+0.5)*np.pi/n1; ps=(np.arange(n2)+0.5)*np.pi/n2
    T,P=np.meshgrid(th,ps,indexing='ij'); T=T.ravel(); P=P.ravel()
    # Haar on S^3 in these coords: sin^2 th * sin ps dth dps (dm uniform on circle of radius sin th sin ps)
    hw=np.sin(T)**2*np.sin(P)
    p=np.exp(kappa*np.cos(T))*hw; p/=p.sum()
    A=(p*np.cos(T)).sum()
    a,b=np.cos(ang),np.sin(ang)
    g=(a*(np.cos(T)-A)+b*np.sin(T)*np.cos(P))*p   # signed perturbation, total mass 0
    pos=np.clip(g,0,None); neg=np.clip(-g,0,None); s=pos.sum()
    # cost between orbits: min chordal distance between circles, attained with aligned m
    X=np.stack([np.cos(T),np.sin(T)*np.cos(P),np.sin(T)*np.sin(P)],1)
    C=np.sqrt(((X[:,None,:]-X[None,:,:])**2).sum(-1))
    return ot.emd2(pos/s,neg/s,C)*s
for kappa in (0.0,0.5,1,2,3,5,8,15):
    vals=[run(kappa,ang) for ang in np.linspace(0,np.pi/2,7)]
    print(f"kappa={kappa}: max over directions W1/(beta|dV|) = {max(vals):.4f}  (per dir: {' '.join(f'{v:.3f}' for v in vals)})")
