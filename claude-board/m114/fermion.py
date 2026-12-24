"""M114 item 2(c): free massless Wilson fermion (r = 1, m = 0), ANTIPERIODIC in all four axes. Z(L) = det D_W = prod_p (M_p^2 + s_p^2)^2,
M_p = sum_mu (1 - cos p_mu), s_p^2 = sum_mu sin^2 p_mu, p_mu in (2Z+1) pi / L_mu. Symmetric in the axes. Identity (checked below):
for time axis t and slice S, Z = prod_{p_s} (M_s+1)^{2t} e^{2tE}(1 + e^{-tE})^4, cosh E = ((M_s+1)^2 + 1 + s_s^2) / (2(M_s+1)),
i.e. Z(t,S) = C_S^t * (Fock trace over 4 fermionic modes per spatial momentum): hypothesis (T) in every direction, exactly.
Variants (also (T) as functions of shape, same symmetric product with exponent 4 -> 2 -> 1): Z^{1/2} ('Majorana'), Z^{1/4} (one mode).
Run: python3 fermion.py"""
import numpy as np, math, itertools
def moms(L): return (2*np.arange(L) + 1)*np.pi/L
def logdet4(L, r=1.0):
    ks = np.meshgrid(*[moms(l) for l in L], indexing="ij")
    M = sum(r*(1 - np.cos(k)) for k in ks); s2 = sum(np.sin(k)**2 for k in ks)
    return 2*np.sum(np.log(M*M + s2))
def slice_E(S):
    ks = np.meshgrid(*[moms(l) for l in S], indexing="ij")
    Ms = sum(1 - np.cos(k) for k in ks).ravel(); s2 = sum(np.sin(k)**2 for k in ks).ravel()
    E = np.arccosh(((Ms + 1)**2 + 1 + s2)/(2*(Ms + 1)))
    return E, Ms
def logZ_ham(t, S):
    E, Ms = slice_E(S)
    return np.sum(2*t*np.log(Ms + 1) + 2*t*E + 4*np.log1p(np.exp(-t*E)))
def zk(n, k, mult=4):
    l = int(round(k*n)); E, _ = slice_E((l, l, l))
    f = lambda t: mult*np.sum(np.log1p(np.exp(-t*E)))
    return 2*f(n) - f(2*n), E.min()
if __name__ == "__main__":
    err = 0.0
    for L in [(3, 2, 4, 5), (2, 2, 2, 2), (6, 3, 3, 3), (4, 5, 2, 7)]:
        for ax in range(4):
            S = tuple(L[i] for i in range(4) if i != ax)
            err = max(err, abs(logdet4(L) - logZ_ham(L[ax], S))/abs(logdet4(L)))
    print(f"Check 1: det D_W = C^t * Fock trace in every direction, max rel. error {err:.1e}")
    print("Check 3 (Dot's V theorems must not fire on this gapless theory): min over n of z^(2), z^(4), Dirac (4 modes) and one-mode Z^{1/4}")
    for k, thr in ((2, 0.0232), (4, 0.194)):
        for mult in (4, 1):
            m = min(zk(n, k, mult)[0] for n in range(2, 13) if k*n <= 48)
            print(f"   k={k}, modes={mult}: min z = {m:.4f} (threshold {thr}) {'OK' if m > thr else 'CONTRADICTION'}")
    print("Table z^(k)(n) [Dirac = 4 modes; Z^{1/4} = 1 mode is exactly 1/4 of it]; lowest slice level E1 * l; asymptote 2*mult*8*e^{-sqrt3 pi/k}")
    for k, ns in ((0.25, (4, 8, 16, 32, 64, 128, 192)), (0.5, (2, 4, 8, 16, 32, 64, 128)), (1.0, (1, 2, 4, 8, 16, 32, 64))):
        row = []
        for n in ns:
            z, E1 = zk(n, k, 4)
            row.append(f"n={n}: {z:.3e} (E1*l={E1*k*n:.3f})")
        print(f"  k={k}: " + "; ".join(row) + f"; asympt Dirac {64*math.exp(-math.sqrt(3)*math.pi/k):.3e}")
    print("Max over n >= 2 (k = 1/2, n = 2..128 even) and min:")
    vals = [(zk(n, 0.5, 4)[0], n) for n in range(2, 130, 2)]
    print(f"  Dirac: max {max(vals)[0]:.4e} at n={max(vals)[1]}, min {min(vals)[0]:.4e} at n={min(vals)[1]}; one-mode: max {max(vals)[0]/4:.4e}, min {min(vals)[0]/4:.4e}")
    vals = [(zk(n, 0.25, 4)[0], n) for n in range(4, 196, 4)]
    print(f"  k=1/4 Dirac: max {max(vals)[0]:.4e} at n={max(vals)[1]}, min {min(vals)[0]:.4e}; one-mode: max {max(vals)[0]/4:.4e}")
