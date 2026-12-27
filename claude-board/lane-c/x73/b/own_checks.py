"""Independent numerical checks of the load-bearing steps of SlabInnovation (reviewer's own code)."""
import numpy as np
from scipy import integrate

rng = np.random.default_rng(1)

# (1) affinity constant: (int sqrt(w_sigma) dm)^2 <= sqrt(2/pi) sigma
print("(1) wrapped-Gaussian affinity vs sqrt(2/pi)*sigma")
th = np.linspace(-np.pi, np.pi, 200001)
for s in [0.02, 0.1, 0.3, 0.6, 1.0, 1.25, 2.0, 4.0]:
    n = np.arange(-60, 61)[:, None]
    w = 2*np.pi*np.exp(-(th[None, :]+2*np.pi*n)**2/(2*s*s)).sum(0)/np.sqrt(2*np.pi*s*s)
    aff2 = (np.trapezoid(np.sqrt(w), th)/(2*np.pi))**2
    print(f"  sigma={s:5.2f} affinity^2={aff2:.6f} bound={np.sqrt(2/np.pi)*s:.6f} ratio={aff2/(np.sqrt(2/np.pi)*s):.4f}")

# (2) Stein / characteristic-function bound on a mixture of transverse shells
print("(2) |phi_t(xi)-exp(-m* xi^2/2)| vs xi^2(mu-m*)/2 + 2|xi|/sqrt(T)")
b = 1.0
def law(T, eps_list, cw):
    ms = min(eps_list); out = []
    for eps, c in zip(eps_list, cw):
        def E(p, eps=eps): return np.sqrt(eps*eps+p*p)
        def w(p, eps=eps, c=c):
            e = np.sqrt(eps*eps+p*p)
            return c*np.exp(-T*(e-ms))*(1-np.exp(-b*e))**2/max(e, 1e-300)
        out.append((eps, w, E))
    return out
worst = 0
for eps_list, cw in [([0.5, 1.0, 2.0], [1, 3, 5]), ([0.0, 0.7], [1, 1]), ([0.2], [1]), ([1.0, 1.05, 3.0], [2, 1, 9])]:
    for T in [2.0, 8.0, 50.0, 400.0]:
        sh = law(T, eps_list, cw)
        L = 40/np.sqrt(T) + 40/T
        Z = sum(integrate.quad(w, -L, L, limit=400, points=[0])[0] for _, w, _ in sh)
        mu = sum(integrate.quad(lambda p, w=w, E=E: w(p)*E(p), -L, L, limit=400, points=[0])[0] for _, w, E in sh)/Z
        ms = min(eps_list)
        for xi in [0.3, 1.0, 2.5, 6.0]:
            re = sum(integrate.quad(lambda p, w=w: w(p)*np.cos(xi*np.sqrt(T)*p), -L, L, limit=800, points=[0])[0] for _, w, _ in sh)/Z
            err = abs(re-np.exp(-ms*xi*xi/2))  # imaginary part is 0 by symmetry
            bd = xi*xi*(mu-ms)/2+2*xi/np.sqrt(T)
            worst = max(worst, err/bd)
            if err > bd + 1e-9:
                print("  VIOLATION", eps_list, T, xi, err, bd)
print(f"  max err/bound over grid = {worst:.4f}")

# (3) exact finite identities of the 'same-period normalization' on a random positive symmetric transfer
print("(3) ||M||_HS^2/Z = B(u+b)+B(u-b)-2B(u) and h = M/K_H has that norm under density K_H^2/Z")
n = 6
G = rng.normal(size=(n, n)); Hm = G@G.T/n + 0.3*np.eye(n)
ev, V = np.linalg.eigh(Hm)
K = lambda s: (V*np.exp(-s*ev))@V.T
Xr = rng.normal(size=(n, n)); X = (Xr+Xr.T)/2
for (P, b_, u) in [(24, 2, 4), (40, 4, 6), (32, 2, 2)]:
    H = P//2; i = (u+2-b_)//2; j = H-2-b_-i; assert j > 0
    D = K(b_)@X-X@K(b_); M = K(i)@D@K(j)
    Z = np.trace(K(P))
    B = lambda s: np.trace(K(s+2-4+2)@X@K(P-(s+2-4+2)-4)@X)/Z  # center separation s+4 -> gap s
    def Bsep(sep):  # X width two at both ends, kernel gap = sep-2
        g = sep-2; return np.trace(K(g)@X@K(P-4-g)@X)/Z  # widths: slab X includes its own width-two kernel
    # with X as width-two slab operator, total period P = gaps + 2 + 2
    lhs = np.sum(M*M)/Z
    t = u+4
    rhs = Bsep(t+b_-0)+Bsep(t-b_)-2*Bsep(t)
    KH = K(H); dens = KH**2/Z; h = M/KH
    print(f"  P={P} b={b_} u={u}: HS/Z={lhs:.10e} 2nd diff={rhs:.10e} sum dens={dens.sum():.6f} ||h||^2={np.sum(dens*h*h):.10e}")
