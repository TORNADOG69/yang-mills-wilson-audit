"""M124 (GUESS-level spectral model as in m121/h2_estimate.py): for each available seed entry point, the smallest physical box
(largest torus side M, units 1/sqrt(sigma)) at which the model meets the entry condition. Spatial torus side M, transfer along the short axis.
nu(t, M) = sum_excited exp(-t E_j(M)): torelons (k = 1, 2, 3 windings, mult 3, 3, 1), 0++ 3.7, 2++ 5.4 (mult 5), two-torelon (mult 3).
Entries: (B1) r = 2:   2 log(1+nu(M/2)) - log(1+nu(M)) <= 0.0232 (M123, certified threshold)
         (B1)'         same with 0.022 (M106)
         odd-3^3 r=3/2: nu(2M/3) <= 0.0087 (Dot, h2 cap; chain replayed by Dot's reviewer, B66 pending)
         4^3 r=4/3:    (4/3) log(1+nu(3M/4)) - log(1+nu(M)) <= 0.0047 (Dot's mixed-aspect chain)
         4^3 h3 r=4/3: nu(3M/4) <= 0.00453 (Dot's cross-cancellation chain; needs 0.0232, certified M123)"""
import numpy as np
from scipy.optimize import brentq
def etor(L, k=1): return np.sqrt(k)*L - np.pi/(3*np.sqrt(k)*L)
def nu(t, M):
    return (3*np.exp(-t*etor(M)) + 3*np.exp(-t*etor(M,2)) + np.exp(-t*etor(M,3))
            + np.exp(-3.7*t) + 5*np.exp(-5.4*t) + 3*np.exp(-2*t*etor(M)))
entries = {
 "(B1) r=2, 0.0232": lambda M: 2*np.log1p(nu(M/2, M)) - np.log1p(nu(M, M)) - 0.0232,
 "(B1) r=2, 0.022":  lambda M: 2*np.log1p(nu(M/2, M)) - np.log1p(nu(M, M)) - 0.022,
 "odd-3^3 h2 r=3/2": lambda M: nu(2*M/3, M) - 0.0087,
 "4^3 z(3,4) r=4/3": lambda M: (4/3)*np.log1p(nu(3*M/4, M)) - np.log1p(nu(M, M)) - 0.0047,
 "4^3 h3 r=4/3":     lambda M: nu(3*M/4, M) - 0.00453,
}
for name, f in entries.items():
    M = brentq(f, 1.0, 8.0)
    print(f"{name:20s}: largest side M = {M:.2f}/sqrt(sigma); short side {M/{'r=2':2,'3/2':1.5,'4/3':4/3}[[k for k in ('r=2','3/2','4/3') if k in name][0]]:.2f}")
