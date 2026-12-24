#!/usr/bin/env python3
"""C5 explicit constants for LEMMA P on Balaban's adjoint 1-form operator near the twisted vacua (arithmetic of the bounds in the
note; V as arithmetic).
  c_*(a)  : flat floor, M^2 inf spec F_{U0} >= c_* for the flat twisted vacuum and the flat untwisted operator, all M >= 2:
            c_* = max_{eta, th2} min( a(1-eta), 2 th2, 4(1-th2) - a(1/eta - 1) ).
  eps_mu  : weighted real-part loss, Re e^phi F_U e^-phi >= F_U - eps_mu/M^2 for every background U (phi Lipschitz mu/M, l1):
            eps_mu <= 2(12d-8) mu^2 cosh(2mu) + (a/2)(d+1)^2 mu^2 cosh((d+1)mu).
  global (small boxes, links within delta of the vacuum in one gauge):  c_U >= (sqrt(c_*) - M K delta)^2, K = sqrt(3d-2 + a(d+1)^2);
            alpha' = (c_U - eps_mu)/(1 + c_U) w.r.t. T_U = F_U + M^-2, and >= alpha'/2 w.r.t. T_flat = F_{U0} + M^-2 when M K delta <= 1/sqrt2;
            g_T <= 2 C_d, so |F_U^{-1}(l,l')| <= (2 C_d/alpha') e^{-mu dist/M}.
  localized (large boxes, plaquettes |Ad U_p - I| <= eps_p): c_U >= (sqrt(c_*) - K(d-1)(2kap+4) M^2 eps_p)^2 - (d pi^2/(2 kap^2))((3d-2)+a);
            g_T <= 2 C_d if additionally (d pi^2/(2 kap^2))((3d-2)+a) <= 1/4 and K(d-1)(2kap+4) M^2 eps_p <= 1/2; box >= 3 kap blocks."""
import numpy as np
Cd = {3: 0.253, 4: 0.155}            # lattice Green function at 0 (B14 P3; image corrections omitted here, see B14)
def cstar(a):
    best = 0
    for eta in np.linspace(1e-4, 0.99999, 40000):
        c = a*(1/eta - 1); th2 = max(0.0, min(1.0, (4 - c)/6))
        best = max(best, min(a*(1 - eta), 2*th2, 4 - 4*th2 - c))
    return best
def epsmu(mu, d, a): return 2*(12*d - 8)*mu**2*np.cosh(2*mu) + 0.5*a*(d + 1)**2*mu**2*np.cosh((d + 1)*mu)
print("d  a   c_*     mu     eps_mu   | global: M*delta  c_U    alpha'(T_U)  alpha'(T_flat)  prefactor 2C_d/alpha'")
for d in (3, 4):
    for a in (1.0, 4.0):
        cs = cstar(a); K = np.sqrt(3*d - 2 + a*(d + 1)**2)
        for mu in (0.02, 0.05):
            e = epsmu(mu, d, a)
            Md = 0.05*np.sqrt(cs)/K; cU = (np.sqrt(cs) - Md*K)**2; al = (cU - e)/(1 + cU)
            print(f"{d}  {a:.0f}  {cs:.4f}  {mu:.2f}   {e:.4f}   |   {Md:.4f}   {cU:.4f}   {al:.4f}       {al/2:.4f}         {2*Cd[d]/al:.2f}")
print("\nlocalized regime: kappa chosen so the localization error is <= 1/2 (also needed for g_T), then M^2 eps_p admissible for c_U >= c_*/2")
for d in (3, 4):
    for a in (1.0, 4.0):
        cs = cstar(a); K = np.sqrt(3*d - 2 + a*(d + 1)**2)
        kap = np.ceil(np.sqrt(d*np.pi**2*((3*d - 2) + a)/(2*min(0.25, cs/4))))
        loc = d*np.pi**2/(2*kap**2)*((3*d - 2) + a); lam = K*(d - 1)*(2*kap + 4)
        x = min((np.sqrt(cs) - np.sqrt(cs/2 + loc))/lam, 0.5/lam)
        e = epsmu(0.02, d, a); cU = cs/2; al = (cU - e)/(1 + cU)
        print(f"d={d} a={a:.0f}: kappa={kap:.0f} (box >= {3*kap:.0f} blocks), loc={loc:.3f}, M^2 eps_p <= {x:.2e}, then c_U >= {cU:.3f}, alpha'(mu=0.02) = {al:.3f}")
