"""M146: convergence ceiling of Dot's high-degree loop-gas pin (beta-half note §2): weight w = r1(beta)^2 * 4^(c), c = chord fraction
(55/81 on 3^3; -> 2/3 on n^3 as n grows), summed as det(I - wB)^(-1/2) over nonbacktracking circuits of the 6-regular cubic torus graph.
The Hashimoto matrix B of a 6-regular graph has spectral radius 5, so the loop gas converges iff w < 1/5. Prints beta* where w = 1/5."""
import numpy as np
from scipy.special import iv
from scipy.optimize import brentq
r1 = lambda b: iv(2,b)/iv(1,b)
for c, lab in [(55/81, "3^3 (chord fraction 55/81)"), (2/3, "large n^3 (chord fraction -> 2/3)")]:
    f = lambda b: r1(b)**2 * 4**c - 0.2
    bs = brentq(f, 0.1, 3.0)
    print(f"{lab}: w(beta) = 1/5 at beta* = {bs:.4f}  (r1 = {r1(bs):.4f}); w at beta = 0.5, 0.62, 1: {[round(float(r1(b)**2*4**c),4) for b in (0.5,0.62,1.0)]}")
# D = int mu^2 factor (AM-GM/HS step): log D ~ N_plaq * phi(beta), phi = log(c0(2b)/c0(b)^2), c0(b) = 2 I1(b)/b (normalized one-plaquette weight)
c0 = lambda b: 2*iv(1,b)/b * np.exp(-b)   # weight normalization for S = b*sum(1 - 1/2 tr), Haar-normalized
phi = lambda b: np.log(c0(2*b)/c0(b)**2)
for b in (0.5, 0.62, 1.0):
    w = r1(b)**2*4**(55/81)
    print(f"beta={b}: phi = {phi(b):.4f} per plaquette (3^3: C^81 = {np.exp(81*phi(b)):.4g})")
    for n in (3,4,5,6):
        Np = 3*n**3; D = np.exp(Np*phi(b)); tail = 1512*(n/3)**3 * w**6
        print(f"   n={n}: D ~ {D:.3g}, deg-6 tail ~ {tail:.3g}, D*tail ~ {D*tail:.3g} (needs << .01)")
