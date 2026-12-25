"""M119: minimal kernel-mismatch energy of a coarse center-vortex pair (one transverse coarse plane).
Mismatch field M = coarse gauge transform of V (W flat), cost kappa*sum_l (1 - cos phi_l), SU(2) holonomy -1 <=> abelian angle pi.
Abelian embedding assumed (C). Two pi-flux plaquettes at separation D on an L x L torus; minimize over site angles phi.
Prints E_min/kappa per transverse plane (shared by the two sheets) and the per-sheet-cell value E/2."""
import numpy as np, sys
from scipy.optimize import minimize
def emin(L, D):
    # string of pi on vertical links crossing between plaquettes (y0, x0..x0+D-1)
    ax = np.zeros((L, L)); ay = np.zeros((L, L))   # ax[x,y]: link (x,y)->(x+1,y); ay: (x,y)->(x,y+1)
    x0, y0 = L//2 - D//2, L//2
    for x in range(x0+1, x0+D+1): ay[x, y0] = np.pi   # flux pi at plaquettes (x0,y0) and (x0+D,y0)
    def f(p):
        p = p.reshape(L, L)
        dx = p - np.roll(p, -1, 0) + ax; dy = p - np.roll(p, -1, 1) + ay
        e = np.sum(1-np.cos(dx)) + np.sum(1-np.cos(dy))
        gx = np.sin(dx); gy = np.sin(dy)
        g = gx - np.roll(gx, 1, 0) + gy - np.roll(gy, 1, 1)
        return e, g.ravel()
    best = None
    for s in range(4):
        r = minimize(f, np.random.default_rng(s).normal(0, 0.1, L*L), jac=True, method='L-BFGS-B', options={'maxiter': 20000, 'gtol': 1e-10})
        best = r.fun if best is None else min(best, r.fun)
    return best
L = int(sys.argv[1]) if len(sys.argv) > 1 else 64
for D in [1, 2, 3, 4, 6, 8, 12, 16, 24]:
    E = emin(L, D)
    print(f"L={L} D={D:3d}  E/kappa={E:.4f}  per sheet cell={E/2:.4f}  (pi/4)log D + c fit ref={np.pi/4*np.log(D):.4f}")
