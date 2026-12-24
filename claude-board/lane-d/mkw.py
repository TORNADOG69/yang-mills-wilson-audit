# One MK step (d=4,b=2) of the Wilson weight exp(beta cos th); tabulate log rho_M(x), x = cos th, for the coarse MC.
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
from scipy.special import iv
N=3000; t,w=leggauss(N); th=(t+1)*np.pi/2; wt=w*np.pi/2; haar=(2/np.pi)*np.sin(th)**2*wt
J=300; chi=np.array([np.sin((j+1)*th)/np.sin(th) for j in range(J)])
def co(rho): z=(rho*haar).sum(); return np.array([(rho*chi[j]*haar).sum()/((j+1)*z) for j in range(J)])
def wilson_c1(b): return iv(2,b)/iv(1,b)   # c_{1/2} = <cos-ish>: I2/I1 for SU(2) fundamental
for beta in map(float,sys.argv[1].split(',')):
    rho=np.exp(beta*(np.cos(th)-1)); c=co(rho)
    r1=rho**4; c1=co(r1); c2=c1**4; c2[0]=1
    # evaluate rho_M on a grid of x
    xs=np.linspace(-1,1,4001); thx=np.arccos(np.clip(xs,-1,1)); s=np.sin(thx); s[s<1e-12]=1e-12
    chx=np.array([np.sin((j+1)*thx)/s for j in range(J)]); chx[:,-1]=np.arange(1,J+1); chx[:,0]=(np.arange(1,J+1))*((-1)**np.arange(J))
    rm=(c2[:,None]*(np.arange(J)+1)[:,None]*chx).sum(0)
    print(f"beta={beta} c1 fine {c[1]:.4f} (Wilson I2/I1={wilson_c1(beta):.4f}) coarse c1 {c2[1]:.4f} c2 {c2[2]:.4f} c3 {c2[3]:.4f} min rho_M {rm.min():.3e} max {rm.max():.3e}")
    # Wilson beta with same c1
    from scipy.optimize import brentq
    be=brentq(lambda b: wilson_c1(b)-c2[1],1e-3,50); print(f"   Wilson beta with same coarse c1: {be:.4f}")
    lr=np.log(np.maximum(rm,1e-300)); lr-=lr.max()
    np.savetxt(f"logrho_b{beta}.txt",lr)
