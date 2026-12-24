"""M113 (b), GUESS-level: where the aspect-k seed would sit for SU(2), from an ideal Boltzmann gas of glueballs plus ground-state torelons
on the spatial torus (kL)^3 (units sqrt(sigma) = 1), with all electric-flux sectors kept (as in Z = Tr P_G T^t).
z^(k)(L) = 2 lnZ_gas(t=L) - lnZ_gas(t=2L) (vacuum energy cancels). Glueball masses/spins as in Lane B's B42 (Teper-type SU(2) values).
Torelon: one SU(2) flux state per spatial direction, Nambu-Goto D = 4 ground state E0 = sigma*l*sqrt(1 - 2 pi/(3 sigma l^2)), l = kL,
with momenta in the two transverse directions. Run: python3 su2_gas_k.py"""
import numpy as np, itertools
GB = [(3.78, 0), (5.45, 2), (6.46, 0), (6.53, 0), (7.46, 2)]
def lnZ1(t, box, with_torelon=True):
    r = np.arange(-10, 11)
    a, b, c = np.meshgrid(r, r, r, indexing="ij")
    p2 = (2*np.pi/box)**2 * (a*a + b*b + c*c)
    s = sum((2*J + 1) * np.exp(-t*np.sqrt(m*m + p2)).sum() for m, J in GB)
    if with_torelon:
        l = box; x = 1 - 2*np.pi/(3*l*l)
        E0 = l*np.sqrt(x) if x > 0 else 0.0
        a2, b2 = np.meshgrid(r, r, indexing="ij")
        q2 = (2*np.pi/box)**2 * (a2*a2 + b2*b2)
        s += 3 * np.exp(-t*np.sqrt(E0*E0 + q2)).sum()
    return s
def zk(L, k, tor=True):
    box = k*L
    return 2*lnZ1(L, box, tor) - lnZ1(2*L, box, tor)
def cross(k, thr, tor=True):
    lo, hi = 0.5, 6.0
    for _ in range(60):
        mid = (lo + hi)/2
        if zk(mid, k, tor) > thr: lo = mid
        else: hi = mid
    return hi
if __name__ == "__main__":
    for k, thrs in ((2, (0.022, 0.0232)), (4, (0.18, 0.194))):
        for thr in thrs:
            print(f"k={k} threshold {thr}: L*sqrt(sigma) = {cross(k, thr):.3f} with torelons, {cross(k, thr, False):.3f} glueballs only; "
                  f"spatial side kL = {k*cross(k, thr):.2f}/sqrt(sigma)")
    for L in (1.6, 1.8, 2.0, 2.2):
        print(f"L={L}: z2={zk(L,2):.4f} z4={zk(L,4):.4f} ratio={zk(L,4)/zk(L,2):.2f}")
