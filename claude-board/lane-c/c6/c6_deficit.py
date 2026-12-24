#!/usr/bin/env python3
"""C6 (N): the twisted (1,1,1) box e = 0 A1 level against the two-quantum threshold 2 x (measured flux quantum), from Lane D's D7, D8+D9
and the beta 4 addendum (board numbers, copied by hand; errors combined in quadrature, flux error included).
deficit = 1 - E_A1 / (2 E_flux). Also g^2(P) from one-loop running off the bare coupling, 1/g^2(P) = 1/g^2(a) - 2 b0 ln L, b0 = 22/(48 pi^2)
(lattice scheme; a scheme indicator only, GUESS as a physical coupling)."""
import numpy as np
b0 = 22/(48*np.pi**2)
_bt = np.array([2.3, 2.4, 2.5, 2.6, 2.7, 2.85]); _as = np.log([0.369, 0.268, 0.185, 0.133, 0.0965, 0.0634])
def beta_of(P, L): return float(np.interp(-np.log(P/L), -_as, _bt))  # D7's interpolation of a sqrt(sigma)(beta), log-linear (approximate)
rows = [  # (label, P sqrt(sigma), L, beta, A1, dA1, flux, dflux)
 ("D7", 1.0, 4, beta_of(1.0, 4), 4.9, .1, 3.8, .1), ("D7", 1.0, 6, beta_of(1.0, 6), 6.5, .4, 4.1, .1), ("D7", 1.0, 12, beta_of(1.0, 12), 8.6, 1.0, 4.2, .1),
 ("D7", 0.7, 6, beta_of(0.7, 6), 7.0, .4, 4.1, .1),
 ("D7", 0.7, 8, 2.735, 7.1, .3, 4.0, .1), ("D7", 1.0, 8, 2.619, 6.3, .3, 4.05, .07), ("D7", 1.5, 8, 2.496, 7.7, .7, 4.35, .10),
 ("D9", 0.26, 4, 2.85, 6.5, .4, 4.07, .02), ("D9", 0.26, 6, 3.0, 7.4, .4, 4.24, .03), ("D9", 0.26, 8, 3.13, 6.9, .4, 4.2, .1),
 ("D9+", 0.26, 12, 3.33, 9.4, 1.1, 4.34, .11), ("b4", 0.02, 6, 4.0, 7.85, .47, 4.26, .02), ("b4", 0.03, 8, 4.0, 8.41, .58, 4.37, .04)]
byP = {}
for lab, P, L, beta, a1, da1, fl, dfl in rows:
    thr = 2*fl; d = 1 - a1/thr; dd = np.hypot(da1/thr, a1*2*dfl/thr**2)
    g2a = 4/beta; g2P = 1/(1/g2a - 2*b0*np.log(L))
    print(f"{lab:4s} P sqrt(sigma) {P:5.3f} L {L:2d} beta {beta:5.3f} g2(a) {g2a:.2f} g2(P)~{g2P:.2f}: threshold {thr:.2f} A1 {a1:.2f} deficit {100*d:5.1f} +- {100*dd:4.1f} %  vs 8.89: {100*(1 - a1/(2*np.sqrt(2)*np.pi)):5.1f} %")
    if L >= 6: byP.setdefault(P, []).append((d, dd))
print("weighted mean deficit by P sqrt(sigma), L >= 6 only (L 4 is coarse; A1 rises with L):")
for P in sorted(byP):
    d = np.array(byP[P]); w = 1/d[:, 1]**2
    m = (d[:, 0]*w).sum()/w.sum(); e = 1/np.sqrt(w.sum()); chi = ((d[:, 0] - m)**2*w).sum()
    print(f"  {P:5.3f}: {100*m:5.1f} +- {100*e:3.1f} %  (chi2 {chi:.1f} on {len(d) - 1} dof); max 1-sigma upper end {100*max(d[:,0]+d[:,1]):.1f} %")
