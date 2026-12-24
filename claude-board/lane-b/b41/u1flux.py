import numpy as np
# C-level: weak-coupling compact U(1) (Villain), electric-flux sectors on spatial torus N=2n.
# flux k per direction, energy e^2 k^2/(2N) (Hamiltonian H=(e^2/2)sum E^2, uniform E=k/N^2 on N^3 links)
def theta(x): # sum_k exp(-x k^2)
    k=np.arange(-2000,2001); return np.exp(-x*k*k).sum()
for e2 in [2.0,1.0,0.5,0.1,0.01]:
    # t=n: x = n*e2/(2*2n) = e2/4 ; t=2n: x=e2/2  (independent of n)
    zf=3*(2*np.log(theta(e2/4))-np.log(theta(e2/2)))
    print(f"e^2={e2}: z_flux={zf:.4f}  asympt (3/2)log(8pi/e^2)={1.5*np.log(8*np.pi/e2):.4f}")
