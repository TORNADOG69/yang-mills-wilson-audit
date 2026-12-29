# M177 (C, weak-coupling comparator): cut information carried by the compact zero modes of SU(2) on a spatial torus W^3.
# At weak coupling the flat directions are the 3 Cartan holonomy angles (one per spatial direction); the non-Cartan zero modes are lifted
# by the quartic commutator potential and are ignored here (C). Constant mode A_i = theta/W per link gives kinetic (W/(2g^2)) thetadot^2,
# so over j time steps theta diffuses with variance sigma^2 = g^2 j / W (Wilson SU(2): beta = 4/g^2). Periodic time P.
import numpy as np
def kern(x,v,M=40):
    n=np.arange(-M,M+1); return np.exp(-(x[:,None]+2*np.pi*n)**2/(2*v)).sum(1)/np.sqrt(2*np.pi*v)
def mi_angle(v1,v2,n=4096):
    x=np.linspace(-np.pi,np.pi,n,endpoint=False); p=kern(x,v1)*kern(x,v2); p/=p.sum()*(2*np.pi/n)  # density of theta_j - theta_0
    m=p>0; return float(np.log(2*np.pi)+(p[m]*np.log(p[m])).sum()*(2*np.pi/n))   # I = h(uniform) - h(difference)
print(" beta    W   fixed aspect P=W,j=W/2 (3 angles)   SpatialProduct P=2r,j=r (3 angles)")
for beta in [2.5,4,8,16]:
    g2=4/beta
    for W in [16,64,256,1024]:
        r=int(np.sqrt(W))
        a=3*mi_angle(g2*(W/2)/W,g2*(W/2)/W); b=3*mi_angle(g2*r/W,g2*r/W)
        print(f"{beta:5.1f} {W:5d}        {a:8.3f}                          {b:8.3f}")
