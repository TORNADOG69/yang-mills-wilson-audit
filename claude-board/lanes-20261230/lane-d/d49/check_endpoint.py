# D49 check: for a Perron-normalized self-adjoint T >= 0 (top eigenvalue 1, vector Omega > 0) and any unit psi,
#   (1 - l1^(2d)) (1 - <Omega,psi>^2) <= 1 - ||T^d psi||^2 <= 1 - <Omega,psi>^2 ;
# with psi = |phi| >= 0 and g = psi/Omega: <Omega,psi> = E_pi|g|, ||psi||^2 = E_pi g^2 (pi = Omega^2).
import numpy as np
rng=np.random.default_rng(1); worst=[0,0]
for trial in range(2000):
    n=rng.integers(2,12); A=rng.random((n,n)); A=A+A.T            # positive symmetric kernel
    A=A@A                                                           # make it PSD (reflection-positive like)
    w,V=np.linalg.eigh(A); A=A/w[-1]; w=w/w[-1]; Om=np.abs(V[:,-1])
    phi=rng.normal(size=n); psi=np.abs(phi); psi/=np.linalg.norm(psi)
    d=int(rng.integers(1,6)); Td=V@np.diag(w**d)@V.T
    loss=1-np.linalg.norm(Td@psi)**2; c2=(Om@psi)**2; l1=w[-2]
    lo=(1-l1**(2*d))*(1-c2); hi=1-c2
    worst[0]=max(worst[0],lo-loss); worst[1]=max(worst[1],loss-hi)
    g=psi/Om; pi=Om**2; assert abs((pi*np.abs(g)).sum()-Om@psi)<1e-12 and abs((pi*g*g).sum()-1)<1e-12
print("max violation of lower bound",worst[0]," of upper bound",worst[1])
import math; s=math.sqrt(3)-1; print("TV threshold: sqrt(eps)+eps/2 < 1 iff eps <",s*s," i.e. kappa >",1-s*s); print("Gaussian kappa = 2/pi =",2/math.pi)
