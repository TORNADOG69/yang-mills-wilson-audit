"""M125: one-mode free Wilson fermion (M114: (T)-valid, gapless) seed value z^(k)(n) = sum_p [2 log(1+x) - log(1+x^2)], x = e^{-nE_p},
slice side l = k n (antiperiodic), as a cap on any uniform-form theorem's threshold at aspect k (M114 §2), and the resulting flux floor of M124:
seed needs nu(T) <= c = e^{e}-1 (r = 2), so T*E1(M) >= log(3/c); with E1(M) <= sigma M (C) and T = M/k: sigma M^2 >= k log(3/c).
Floating point (M114 certified k = 1/2, 1/4 by intervals; here N for other k). Run: python3 fermion_cap_all_k.py"""
import numpy as np
def z_onemode(l, n):
    p = np.pi*(2*np.arange(l)+1)/l
    c, s2 = np.cos(p), np.sin(p)**2
    C = c[:,None,None]+c[None,:,None]+c[None,None,:]; S2 = s2[:,None,None]+s2[None,:,None]+s2[None,None,:]
    Ms = 3 - C; ch = ((Ms+1)**2 + 1 + S2)/(2*(Ms+1)); E = np.arccosh(ch)
    x = np.exp(-n*E); return float(np.sum(2*np.log1p(x) - np.log1p(x*x)))
for k in [0.25, 0.5, 0.75, 1.0, 1.5, 2.0]:
    vals = []
    for l in [16, 24, 32, 48]:
        n = int(round(l/k)); vals.append(z_onemode(l, n))
    cap = min(vals)
    c = np.expm1(cap); floor = np.sqrt(k*np.log(3/c))
    print(f"k = {k:4.2f}: one-mode z at l = 16..48: {['%.3e' % v for v in vals]}; cap ~ {cap:.3e}; flux floor M*sqrt(sigma) >= {floor:.2f}")
