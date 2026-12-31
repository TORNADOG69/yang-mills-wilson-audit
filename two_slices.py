"""E49: z = -log E BC^2, z <= J = I + Lautum, on the 2D Ising torus L x 2L (period L, circle 2L), and for one oscillator."""
import numpy as np
def ising(L,beta):
    n=2*L; s=1-2*((np.arange(2**n)[:,None]>>np.arange(n))&1)
    h=np.exp(beta/2*(s*np.roll(s,1,1)).sum(1)); return h[:,None]*np.exp(beta*(s@s.T))*h[None]
def nums(T,L):
    K=np.linalg.matrix_power(T/np.linalg.eigvalsh(T)[-1],L//2); P=K*K; P/=P.sum(); q=P.sum(1)
    TL=K@K; z=2*np.log(np.trace(TL))-np.log((TL*TL).sum())
    R=np.sqrt(P/q[:,None]); bc2=(R@R.T)**2  # computed from the conditional laws P_u themselves
    z2=-np.log(q@bc2@q)
    W=np.log(P)-np.log(np.outer(q,q)); I=(P*W).sum(); La=-(q@W@q)
    return z,z2,I,La
if __name__=="__main__":
    print("beta L  z  -logE[BC^2]  I  J=I+Lautum")
    for b in(.2,.3,.4407,.6):
        for L in(2,4):
            z,z2,I,La=nums(ising(L,b),L); print(b,L,*(f"{v:.4g}" for v in(z,z2,I,I+La)))
    print("oscillator omega L: z, I, J"); 
    for a in(np.pi,2*np.pi):
        x=np.exp(-a); print(f"{a:.3f}",*(f"{v:.4f}" for v in(np.log((1+x)/(1-x)),-np.log(np.tanh(a/2)),1/np.sinh(a/2)**2)))
