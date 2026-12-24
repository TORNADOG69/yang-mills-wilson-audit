import numpy as np
from ninf import Ginf, z0
from n1 import z1
def bet(Lm,n): m=Lm/n; return Ginf((2*np.sinh(m/2))**2)
def z0c(Lm,n=256): return z0(bet(Lm,n),n)
for Lm in (2,3,4,5,6,8):
    h=0.01; d=(z0c(Lm+h)-z0c(Lm-h))/(2*h)
    zs={n:z1(bet(Lm,n),n) for n in (16,32,64,128,256)}
    cs=[(zs[2*n]-zs[n])/(np.log(2)*Lm*d) for n in (16,32,64,128)]
    print("Lm=%g z0=%.5g  Lm*z0'=%.5g  c(n->2n), n=16..128:"%(Lm,z0c(Lm),Lm*d)," ".join("%.4f"%c for c in cs))
