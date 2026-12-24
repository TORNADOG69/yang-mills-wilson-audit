# ln Z(x) = -sum_k ln(1 - e^{-x omega_k}) for a free lattice scalar of mass m on a periodic P^3 box (lattice units), and at fixed physical box with a -> 0.
import numpy as np
def lnZ(P,m,x):
    k=2*np.pi*np.arange(P)/P; s=4*np.sin(k/2)**2
    w2=m*m+s[:,None,None]+s[None,:,None]+s[None,None,:]; w=2*np.arcsinh(np.sqrt(w2)/2)   # lattice dispersion, transfer-matrix energies
    return -np.log1p(-np.exp(-x*w)).sum()
m=0.5
for x in [4.0,8.0,12.0]:
    print(f"x={x} (x*m={x*m}): ln Z for P=4,8,16,32:", [round(lnZ(P,m,x),3) for P in [4,8,16,32]], " ratio to P^3 at P=32:", round(lnZ(32,m,x)/32**3,6))
# fixed physical box Lphys=8/m... a -> 0: P = Lphys/a, m_lat = m a, x_lat = x_phys/a
print("fixed physical box (P*m_lat = 4), fixed physical x*m = 4, a -> 0:")
for P in [8,16,32,64]:
    ml=4.0/P; print(f"  P={P}: ln Z = {lnZ(P,ml,4.0/ml):.5f}")
