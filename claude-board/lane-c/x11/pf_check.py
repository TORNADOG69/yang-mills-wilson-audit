#!/usr/bin/env python3
"""X11 (d = 3 testbed, method check at beta_3 = 3). Lemma PF: for the pivot block map (coarse link V = U1 U2 along a straight 2-link path,
pivot U2 = U1^{-1} V), the conditional law of U1 given everything else in the fiber is the Wilson heat-bath law
dmu(U1) propto exp((beta/2) tr(U1 M)) dU1 with M = sum of the 4 staples of U1 + sum over the 4 plaquettes of U2 of C^{-1} V^{-1}
(C the product of the other three links of that plaquette, read from U2). Its partition function is 2 I_1(beta k)/(beta k), k = |M|.
Checks: (1) the identity tr(U2 C) = tr(U1 C^{-1} V^{-1}) for U2 = U1^{-1} V (all SU(2)); (2) the partition function by quadrature
over Haar U1 vs the Bessel form for random M; (3) single-site Dobrushin influences: the exact TV between heat-bath laws for M_rest = 0,
s = 1 vs s' = -1 (a lower bound for the sup influence of one neighbour link), its upper bound tanh(beta) (osc <= 4 beta), and the
resulting Dobrushin sum over the 20 distinct neighbouring links (4 middle-site transverse links shared by a U1 and a U2 plaquette)."""
import numpy as np
from scipy.special import iv
from scipy.integrate import quad
rng = np.random.default_rng(11)
def rand_su2(n=None):
    q = rng.normal(size=(4,) if n is None else (n, 4)); q /= np.linalg.norm(q, axis=-1, keepdims=True); return q
def mat(q):
    a, b, c, d = q; return np.array([[a + 1j*d, c + 1j*b], [-c + 1j*b, a - 1j*d]])
ok = 0
for _ in range(2000):
    U1, V, C = (mat(rand_su2()) for _ in range(3)); U2 = np.linalg.inv(U1)@V
    assert abs(np.trace(U2@C).real - np.trace(U1@np.linalg.inv(C)@np.linalg.inv(V)).real) < 1e-12; ok += 1
beta = 3.0
for _ in range(5):
    qs = rand_su2(8); k = np.linalg.norm(qs.sum(0))          # sum of 8 SU(2) elements = k * (unit quaternion)
    Z_exact = 2*iv(1, beta*k)/(beta*k)
    th = np.linspace(0, np.pi, 200001); dens = (2/np.pi)*np.sin(th)**2   # Haar density of the class angle
    Z_num = np.trapezoid(dens*np.exp(beta*k*np.cos(th)), th)              # (beta/2) tr(U kW) = beta k cos(theta)
    assert abs(Z_num/Z_exact - 1) < 1e-8; ok += 1
f = lambda th, sgn: (2/np.pi)*np.sin(th)**2*np.exp(sgn*beta*np.cos(th))
Zp = quad(lambda t: f(t, 1), 0, np.pi)[0]; Zm = quad(lambda t: f(t, -1), 0, np.pi)[0]
TV = 0.5*quad(lambda t: abs(f(t, 1)/Zp - f(t, -1)/Zm), 0, np.pi, limit=200)[0]
print(f"Lemma PF identity and Bessel partition function: {ok} PASS")
print(f"beta_3 = {beta}: single-neighbour influence: lower bound TV = {TV:.4f} (M_rest = 0, s = +1 vs -1), upper bound tanh(beta) = {np.tanh(beta):.4f}")
print(f"Dobrushin sum over 20 neighbours (16 in one staple, 4 shared in two): lower bound >= {20*TV:.1f}  (Dobrushin needs < 1)")
for b in [0.5, 1.0, 2.0, 3.0]:
    Zp = quad(lambda t: (2/np.pi)*np.sin(t)**2*np.exp(b*np.cos(t)), 0, np.pi)[0]; Zm = quad(lambda t: (2/np.pi)*np.sin(t)**2*np.exp(-b*np.cos(t)), 0, np.pi)[0]
    tv = 0.5*quad(lambda t: abs((2/np.pi)*np.sin(t)**2*(np.exp(b*np.cos(t))/Zp - np.exp(-b*np.cos(t))/Zm)), 0, np.pi, limit=200)[0]
    print(f"  beta {b}: TV lower {tv:.4f}, 20 x TV = {20*tv:.2f}")
