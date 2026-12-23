# Test C: provable weighted-floor rates vs the path-entropy threshold of M66/M74's path sum.
import numpy as np
from scipy.optimize import brentq
d = 4
print("path sum sum_l (2d)^l (e^-tau + p')^l converges only if tau > ln(2d) =", np.log(2*d))
# #118 Lemma W (full fiber, b-coordinates): lambda_gamma = 2/121 - C (cosh g - 1), C = 74 (one direction) or 94.5 (sup-distance)
for C in (74., 94.5):
    gmax = np.arccosh(1 + (2/121)/C)
    print("#118 Lemma W, C=%.1f: lambda_gamma > 0 needs gamma < %.4f per block (before the e^gamma*delta loss)" % (C, gmax))
# Lane B B14 (Lemma P, Gaussian operator, M-scaled): alpha = (c - eps_mu)/(1+c), eps_mu = d mu^2 cosh mu + (a/2)(d mu)^2 cosh(d mu), c = min(4,a)
a = 4; c = min(4, a)
f = lambda mu: c - (d*mu**2*np.cosh(mu) + (a/2)*(d*mu)**2*np.cosh(d*mu))
mumax = brentq(f, 1e-6, 2.0)
print("B14 P2 (Gaussian, d=4, a=4): alpha > 0 needs mu < %.4f per block; board uses mu = 0.2 (alpha = %.3f)" %
      (mumax, (c - (d*.04*np.cosh(.2) + 2*(0.8)**2*np.cosh(0.8)))/(1+c)))
# C5 (1-form, Lane C): eps_mu <= 2(12d-8) mu^2 cosh 2mu + (a/2)(d+1)^2 mu^2 cosh((d+1)mu), c_* = 0.930 at a=4
cst = 0.930
g = lambda mu: cst - (2*(12*d-8)*mu**2*np.cosh(2*mu) + (a/2)*(d+1)**2*mu**2*np.cosh((d+1)*mu))
print("C5 (1-form floor, d=4, a=4): positive floor needs mu < %.4f per block" % brentq(g, 1e-6, 2.0))
print("numerical G decay 1.75-3.6 per block (B14 'N') is NOT a weighted-floor rate; Lemma WC/HS only deliver the floor rate.")
