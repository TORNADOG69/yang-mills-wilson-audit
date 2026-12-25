"""M119: core/mismatch split of the -1 holonomy per coarse sheet cell (classical, |A|=1, abelian embedding; C).
Core flux phi spread over 4 fine slices x 4 fine plaquettes: 16 beta (1 - cos(phi/4)).
Mismatch angle pi - phi, cheapest geometry = tightest pair (D=1, one shared link, cost kappa(1-cos psi) per pair -> /2 per cell),
or an isolated pair at separation D: kappa*m_D*(1-cos psi)/(1-cos pi)*... approximated by the harmonic scaling m_D (psi/pi)^2 (C).
Prints the optimal core fraction phi/pi and the residual mismatch angle for kappa/beta = r."""
import numpy as np
from scipy.optimize import minimize_scalar
mD = {1: 1.0, 2: 1.679, 4: 2.280, 8: 2.850, 16: 3.453}   # from mismatch_energy.py, per sheet cell, at psi = pi
for D, m in mD.items():
    for r in [1, 2, 4, 4.7, 8, 13, 32]:
        if D == 1:
            g = lambda ph: 16*(1-np.cos(ph/4)) + r*(1-np.cos(np.pi-ph))/2
        else:
            g = lambda ph: 16*(1-np.cos(ph/4)) + r*m*((np.pi-ph)/np.pi)**2
        res = minimize_scalar(g, bounds=(0, np.pi), method='bounded')
        print(f"D={D:2d} kappa/beta={r:5.1f}  core fraction={res.x/np.pi:.3f}  residual mismatch angle={np.pi-res.x:.3f}  cost/beta={res.fun:.3f}")
