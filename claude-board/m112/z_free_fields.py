"""M112: purity defect z(n) = 2 log(1+nu(n)) - log(1+nu(2n)) on the seed shape (time n, space (2n)^d') for free lattice fields.
nu(t) = prod_k (1 - e^{-t w_k})^{-pol} - 1 (Fock space, vacuum subtracted); lattice dispersion sinh^2(w/2) = m^2/4 + sum sin^2(k/2).
Shows: (i) for a massive scalar with small m, z(n) INCREASES with n for a while (no monotonicity in n);
(ii) 3D massless photon (1 polarization, k != 0) value, the limit a 3D U(1) continuum path approaches (M112 C3).
Run: python3 z_free_fields.py"""
import math, itertools
def logtr(t, n, m, dsp, pol, skip0):
    L=2*n; s=0.0
    for ks in itertools.product(range(L), repeat=dsp):
        if skip0 and all(k==0 for k in ks): continue
        q=m*m/4+sum(math.sin(math.pi*k/L)**2 for k in ks)
        w=2*math.asinh(math.sqrt(q))
        s+=-pol*math.log1p(-math.exp(-t*w))
    return s
def z(n, m, dsp=3, pol=1, skip0=False):
    return 2*logtr(n,n,m,dsp,pol,skip0)-logtr(2*n,n,m,dsp,pol,skip0)
if __name__=="__main__":
    print("4D massive scalar, m = 0.05 (lattice units):")
    zs=[(n,z(n,0.05)) for n in (2,3,4,6,8,10)]
    for n,v in zs: print(f"  n={n:2d} z={v:.4f}")
    print("4D massive scalar, m = 1.0:")
    for n in (2,3,4,6,8): print(f"  n={n:2d} z={z(n,1.0):.4e}")
    print("3D massless photon (1 polarization, k != 0):")
    for n in (2,4,8,16): print(f"  n={n:2d} z={z(n,0.0,dsp=2,pol=1,skip0=True):.4f}")

def maxwell4(n):
    # 4D lattice Maxwell, 2 transverse polarizations, spatial momenta k != 0 on (2n)^3 (zero modes / flux sectors omitted)
    return z(n,0.0,dsp=3,pol=2,skip0=True)
if __name__=="__main__":
    print("4D Maxwell (2 pol, k != 0):")
    for n in (2,3,4,6,8,10,12): print(f"  n={n:2d} z={maxwell4(n):.4f}")
