# M176 (C, comparator only): mutual information between two complete spatial cuts in the free (Gaussian, abelianized) comparator
# that CutDensity linearizes to: 3 colours x 2 transverse polarizations per spatial frequency k != 0, energy cosh E = 1 + s/2,
# s = sum_i |e^{ik_i}-1|^2, periodic time P, cuts at 0 and j. Zero modes (k = 0) excluded; in SU(2) they are compact holonomy rotors.
import numpy as np
def I(W,P,j):
    k=2*np.pi*np.arange(W)/W; s1=2-2*np.cos(k)
    s=(s1[:,None,None]+s1[None,:,None]+s1[None,None,:]).ravel()[1:]
    E=np.arccosh(1+s/2); c=(np.exp(-E*j)+np.exp(-E*(P-j)))/(1+np.exp(-E*P))
    return 6*(-0.5*np.log1p(-c**2)).sum()
print(" W   fixed aspect P=W, j=W/2   |  SpatialProduct torus P=2r, j=r, r=floor(sqrt W)  | W^3")
for W in [8,16,32,64,96,128]:
    r=int(np.sqrt(W)); print(f"{W:4d}   {I(W,W,W//2):10.3f}              |  {I(W,2*r,r):12.1f}   (/W^1.5 = {I(W,2*r,r)/W**1.5:.3f})      | {W**3}")
