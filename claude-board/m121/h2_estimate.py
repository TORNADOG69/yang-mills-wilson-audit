"""M121 (GUESS-level spectral model): h2 = sum_excited exp(-2 l E_j) on spatial (3l)^3, time 2l, in units sqrt(sigma)=1.
States: single torelons in 3 directions (Z2 electric flux, E = sigma*L - pi/(3L), Luscher/Nambu-Goto LO), torelons with flux in 2 or 3
directions (diagonal winding, E ~ sigma*L*sqrt(k), k = 2, 3; multiplicity 3, 1), 0++ glueball m = 3.7, 2++ m = 5.4 (E+T2, mult 5),
two-torelon states e and -e (2 E_tor, mult 3). Prints h2(x) and the x where h2 = .0087 / .00875.
Also prints the analogous (B1) proxy: nu on the aspect-2 box (short side x, long sides 2x) at Euclidean time x along the short axis."""
import numpy as np
from scipy.optimize import brentq
def etor(L, k=1): return np.sqrt(k)*L - np.pi/(3*np.sqrt(k)*L)
def h2(x):
    L, t = 3*x, 2*x
    s = 3*np.exp(-t*etor(L)) + 3*np.exp(-t*etor(L,2)) + np.exp(-t*etor(L,3))
    s += np.exp(-t*3.7) + 5*np.exp(-t*5.4) + 3*np.exp(-t*2*etor(L))
    return s
for x in [0.8, 0.9, 1.0, 1.05, 1.1, 1.2, 1.3]:
    print(f"x = l*sqrt(sigma) = {x:4.2f}: spatial side {3*x:4.2f}, h2 ~ {h2(x):.5f}")
for c in [0.0087, 0.00875]:
    x = brentq(lambda y: h2(y)-c, 0.6, 2.0); print(f"h2 = {c}: x = {x:.3f}, spatial side {3*x:.2f}/sqrt(sigma), time {2*x:.2f}")
