"""D40 fold-in (GUESS): M121 model with D40's measured 0++ = 3.5(3), 2++ = 5.3(4) (units sqrt(sigma)) and an extra multiplicity factor g for
one-glueball momentum states (D40 GUESS ~10 total one-glueball states). Prints the threshold l*sqrt(sigma) where h2 = .0087."""
import numpy as np
from scipy.optimize import brentq
def etor(L, k=1): return np.sqrt(k)*L - np.pi/(3*np.sqrt(k)*L)
def h2(x, m0, m2, g):
    L, t = 3*x, 2*x
    s = 3*np.exp(-t*etor(L)) + 3*np.exp(-t*etor(L,2)) + np.exp(-t*etor(L,3))
    return s + g*(np.exp(-t*m0) + 5*np.exp(-t*m2)) + 3*np.exp(-t*2*etor(L))
for m0, m2 in [(3.7,5.4),(3.5,5.3),(3.2,4.9),(3.8,5.7)]:
    for g in (1, 10):
        x = brentq(lambda y: h2(y,m0,m2,g)-0.0087, 0.6, 2.5)
        print(f"0++ {m0}, 2++ {m2}, glueball mult x{g}: threshold l sqrt(sigma) = {x:.3f} (spatial {3*x:.2f}/sqrt(sigma))")
