# 't Hooft twist free energy on L^3 cubes (P = L), L = 2, 3: locate the crossing (finite-size estimate of beta_c).
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np
from scipy.optimize import brentq
from vt import logspec, vortex
def F(L, beta, key='tx'):
    return vortex(logspec(L, L, beta), L)[0][key]
for beta in np.arange(0.5, 1.01, 0.05):
    f2, f3 = F(2, beta), F(3, beta)
    print(f"beta={beta:.2f} F_tx(2^3)={f2:.4f} F_tx(3^3)={f3:.4f} F_xy(3^3)={F(3,beta,'xy'):.4f}", flush=True)
bc = brentq(lambda b: F(2, b) - F(3, b), 0.5, 1.0, xtol=1e-6)
print(f"crossing F_tx(2^3)=F_tx(3^3) at beta = {bc:.5f}; duality value beta_c = atanh(exp(-2*0.2216546)) = {np.arctanh(np.exp(-2*0.2216546)):.5f}")
