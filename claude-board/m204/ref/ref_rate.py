# Referee recomputation of M204 sec 2 (independent of rate.py).
# F9 eq (3): S_tame(x) <= 48 u^6 e^{12x} + 3[q - 4u'^6(1-3q)^12] r^10,  r = 2^{1/3}(u/u')(e^x/(1-3q))^2 <= 1.
# Derivation re-checked from F9 sec 1-4: per vertex ratio [2^{k/4} E^{1/2}(u/u')^{k/4}(e^x/(1-3q))^{m/2}],
# cube corner k=3, m=3, E=2^{2-3}=1/2 -> r = 2^{1/3}(u/u')(e^x/(1-3q))^2.  12 cubes per link, 4 per plaquette, 6 plaquettes per link.
from scipy.special import iv
from scipy.optimize import minimize_scalar, brentq
import math
u = iv(2,1.0)/iv(1,1.0)
print("u = I2(1)/I1(1) = %.6f" % u)
# cube corner E exactly: E = int tr(g1 g2^-1) tr(g2 g3^-1) tr(g3 g1^-1) = 8 * (1/16) = 1/2
print("cube-corner E = 1/2 (exact, via <x,y1><x,y2> -> <y1,y2>/4 on S^3); cube |w| = 4u^6 = %.6g" % (4*u**6))
def r_of(x,up,q): return 2**(1/3)*(u/up)*(math.exp(x)/(1-3*q))**2
def S(x,up,q):
    return 48*u**6*math.exp(12*x) + 3*(q-4*up**6*(1-3*q)**12)*r_of(x,up,q)**10
def mu_max(up,q):
    xr = brentq(lambda x: r_of(x,up,q)-1, -1, 1)      # r <= 1  <=>  x <= xr
    res = minimize_scalar(lambda x: -(x-S(x,up,q)), bounds=(0,xr), method='bounded', options={'xatol':1e-10})
    x = res.x
    return x-S(x,up,q), x, xr, S(x,up,q)
print("\n u'    q        mu_max    x*       x(r=1)   S(x*)")
for up,q in [(.34,.00787),(.35,.00963),(.36,.01186),(.37,.01476),(.35,.0100),(.35,.0105),(.35,.0110)]:
    m,x,xr,s = mu_max(up,q); print("%.2f  %.5f  %.5f  %.5f  %.5f  %.5f" % (up,q,m,x,xr,s))
# break-even certified q at u'=.35 (mu_max = 0)
qz = brentq(lambda q: mu_max(.35,q)[0], .0101, .02); print("\nq(.35) with mu_max = 0: %.5f" % qz)
# M204 theorem quotes delta_c, delta_s 'at x = .041'; check r there
for x in (.0406,.0407,.041):
    print("u'=.35 q=.0105: x=%.4f r=%.6f" % (x, r_of(x,.35,.0105)))
# monotonicity in beta: u(beta) and u_j(beta)=I_{2j+1}/I_1 nondecreasing on [0,1]
import numpy as np
b = np.linspace(1e-4,1,4001)
ok = all(np.all(np.diff(iv(n,b)/iv(1,b))>0) for n in range(2,41))
print("\nu_j(beta) strictly increasing on (0,1] for 2j+1 = 2..40:", ok)
# S_tame bound at fixed (x,u',q) as a function of u: both terms increase with u; tameness test r_v/r is u-free
for uu in (0.15,0.20,u):
    print("u=%.4f  S_tame(.0407,.35,.0105) = %.5f" % (uu, 48*uu**6*math.exp(12*.0407)+3*(.0105-4*.35**6*(1-3*.0105)**12)*(2**(1/3)*(uu/.35)*(math.exp(.0407)/(1-3*.0105))**2)**10))
