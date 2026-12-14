#!/usr/bin/env python3
"""Three-body decoupling: smooth global extension of the small-field fiber potential and tree decay of the
third cumulant (second-order weighted Helffer-Sjostrand).

Run:  python3 -W error::RuntimeWarning check_fiber_three_body_20261214.py     (~20 s, numpy)

Checks
 1. Term counts on 8^4 (exact enumeration): max |D_p| = 42, max_l sum_{p ni l} |D_p| = 379,
    max #{p : l in D_p} = 18, pivot sets 21 / 42 / 2. These enter the Schur bounds for Hess and the 3-tensor.
 2. Radial retraction T(b) = h(|b|) b/|b|: |DT| <= 1, |D^2 T| <= (6 + 15/8 * s0/w)/s0 (proved),
    |D^3 T| <= 77/s0^2 for w = s0 (checked by finite differences on a grid of radii and directions).
 3. Theorem 3C on an exactly solvable non-Gaussian toy chain (asymmetric cosines, so third cumulants are
    nonzero): exact |kappa_3(x_a, x_b, x_c)| <= B3(gamma) e^{-gamma * span} for all triples, all admissible gamma.
 4. Corollary 3B on the toy: exact third mixed difference of log Z for three local tilts vs the integrated bound.
 5. Wilson-fiber constants: beta at which the global extension keeps lambda'(2 gamma) >= lambda_(2gamma)/2,
    the 3-tensor constant tau3, the per-link tail exponent of Lemma P, and the three-body prefactor.
"""
import itertools, sys, os, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_fiber_pivot_analyticity_20261213 as G

LAM = 2/121
FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

# ---------------------------------------------------------------- 1. counts
def check_counts():
    lat = G.Lat(8, 0.0); fib = set(lat.fiber)
    dep = {}
    for e, p in lat.pivot.items():
        s = set()
        for pa in lat.paths[e]: s |= {l for l, _ in pa if l in fib}
        dep[p] = s
    Dp = []
    for pl in lat.plaq:
        links = set()
        for l, _ in pl:
            if l in fib: links.add(l)
            elif l in dep: links |= dep[l]
        if links: Dp.append(links)
    cnt, ssum = collections.Counter(), collections.Counter()
    for s in Dp:
        for l in s: cnt[l] += 1; ssum[l] += len(s)
    jc, js = collections.Counter(), collections.Counter()
    for s in dep.values():
        for l in s: jc[l] += 1; js[l] += len(s)
    c = dict(Dmax=max(map(len, Dp)), S=max(ssum.values()), N=max(cnt.values()),
             Jmax=max(map(len, dep.values())), JS=max(js.values()), JN=max(jc.values()))
    report(c == dict(Dmax=42, S=379, N=18, Jmax=21, JS=42, JN=2), f"term counts {c}")
    return c

# ---------------------------------------------------------------- 2. retraction profile
def smooth(x):   # C2 quintic smoothstep on [0,1]
    x = np.clip(x, 0, 1); return x**3*(10 - 15*x + 6*x*x)
def h_of(s, s0, w):
    # h(s) = s for s <= s0; h' = 1 - S((s - s0)/w)
    if s <= s0: return s
    xs = np.linspace(0, min((s - s0)/w, 1), 4001)
    val = s0 + w*np.trapezoid(1 - smooth(xs), xs)
    if s > s0 + w: val += 0.0
    return val
def T_map(b, s0, w):
    s = np.linalg.norm(b); return b if s <= s0 else b*h_of(s, s0, w)/s

def check_profile():
    s0 = w = 1.0; rng = np.random.default_rng(11)
    D1 = D2 = D3 = 0.0; hstep = 1e-3
    for s in np.linspace(0.6, 2.4, 37):
        for _ in range(6):
            u = rng.normal(size=3); u /= np.linalg.norm(u); b = s*u
            vs = [rng.normal(size=3) for _ in range(3)]; vs = [v/np.linalg.norm(v) for v in vs]
            f = lambda x: T_map(x, s0, w)
            d1 = (f(b + hstep*vs[0]) - f(b - hstep*vs[0]))/(2*hstep)
            d2 = (f(b + hstep*(vs[0]+vs[1])) - f(b + hstep*(vs[0]-vs[1])) - f(b - hstep*(vs[0]-vs[1])) + f(b - hstep*(vs[0]+vs[1])))/(4*hstep**2)
            H = 2e-2
            d3 = 0
            for e in itertools.product((1, -1), repeat=3):
                d3 = d3 + np.prod(e)*f(b + H*(e[0]*vs[0] + e[1]*vs[1] + e[2]*vs[2]))
            d3 = d3/(8*H**3)
            D1 = max(D1, np.linalg.norm(d1)); D2 = max(D2, np.linalg.norm(d2)); D3 = max(D3, np.linalg.norm(d3))
    b2 = 6 + 15/8; b3 = 77.0
    report(D1 <= 1 + 1e-6 and D2 <= b2 and D3 <= b3, f"retraction (s0 = w = 1): sampled |DT| {D1:.3f} <= 1, |D2T| {D2:.3f} <= {b2:.3f}, |D3T| {D3:.2f} <= {b3}")
    return b2, b3

# ---------------------------------------------------------------- 3a. the kappa_3 identity, exactly in 1D
def check_identity():
    """kappa_3(X,Y,Z) = Cov(Z, X' u) + Cov(X, Z' u),  u = phi_Y',  L phi_Y = Y - EY  (1D, explicit u)."""
    x = np.linspace(-12, 12, 200001); hh = x[1] - x[0]
    worst = 0.0
    for V, X, Y, Z, dX, dZ in [
        (x*x/2 + 0.3*np.cos(x - 0.7), x, np.sin(x), x*x, np.ones_like(x), 2*x),
        (x**4/4 + x*x/2 + 0.5*np.sin(2*x), np.cos(x), x + 0.2*x**3, np.tanh(x), -np.sin(x), 1/np.cosh(x)**2),
        (0.8*x*x + 0.4*np.cos(3*x - 1), x*x, x*x, x*x, 2*x, 2*x)]:
        w = np.exp(-(V - V.min())); w /= w.sum()
        E = lambda f: (f*w).sum()
        c = lambda f: f - E(f)
        k3 = E(c(X)*c(Y)*c(Z))
        u = np.zeros_like(x); mk = w > 1e-250  # e^{-V} u = -int_{-inf}^x (Y - EY) e^{-V}
        u[mk] = -hh*np.cumsum(c(Y)*w)[mk]/w[mk]   # w is a mass, so dividing by w/hh gives the density
        rhs = E(c(Z)*c(dX*u)) + E(c(X)*c(dZ*u))
        worst = max(worst, abs(k3 - rhs)/max(abs(k3), 1e-12))
    report(worst < 1e-3, f"kappa_3 = Cov(Z, X'u) + Cov(X, Z'u) with u = grad phi_Y, three 1D tests, worst relative error {worst:.1e}")

# ---------------------------------------------------------------- 3./4. toy chain, global measure
class Toy:
    def __init__(s, m0=1.0, k=0.6, eps=0.25, eps2=0.08, a1=0.7, a2=0.4, X=9.0, ng=1500):
        s.m0, s.k, s.eps, s.eps2 = m0, k, eps, eps2
        s.x = np.linspace(-X, X, ng); hh = s.x[1]-s.x[0]
        s.w = np.exp(-m0*s.x**2/2 - eps*np.cos(s.x - a1))*hh
        d = s.x[:, None]-s.x[None, :]; s.T = np.exp(-k*d**2/2 - eps2*np.cos(d - a2))
        s.tau3 = np.sqrt((eps + 4*eps2)*(eps + 8*eps2))
    def lam(s, g): return s.m0 - 2*s.k*(np.cosh(g)-1) - s.eps - 2*s.eps2*(1+np.exp(g))
    def E(s, n, ins):
        """E[prod_site f_site(x_site)] on the open chain 0..n; ins: dict site -> vector."""
        one = np.ones_like(s.x)
        V = [s.w*ins.get(0, one), s.w*one]
        for i in range(1, n+1):
            f = ins.get(i, one)
            V = [s.w*f*(s.T @ V[0]), s.w*(s.T @ V[1])]
            m = V[1].max(); V = [V[0]/m, V[1]/m]
        return V[0].sum()/V[1].sum()
    def k3(s, n, a, b, c):
        x = s.x; E = lambda d: s.E(n, d)
        ea, eb, ec = E({a: x}), E({b: x}), E({c: x})
        return E({a: x-ea, b: x-eb, c: x-ec}) if len({a, b, c}) == 3 else None
    def B3(s, g):
        l1, l2 = s.lam(g), s.lam(2*g)
        if l1 <= 0 or l2 <= 0: return np.inf
        Om = np.exp(2*g)*s.tau3/l2/(2*l1)
        return 2*Om/l1

def check_toy():
    t = Toy(); n = 14; ok = True; lines = []
    gs = np.linspace(0.005, 2, 400)
    worst = 0
    for a, b, c in [(0, 1, 2), (0, 3, 6), (0, 5, 10), (2, 7, 12), (0, 7, 14), (1, 2, 13), (0, 1, 14)]:
        k = t.k3(n, a, b, c); span = c - a
        bnd = min(t.B3(g)*np.exp(-g*span) for g in gs)
        ok &= abs(k) <= bnd; worst = max(worst, abs(k)/bnd)
        lines.append(f"({a},{b},{c}): {abs(k):.2e} <= {bnd:.2e}")
    report(ok, "Theorem 3C on the toy (exact third cumulants, global measure): " + "; ".join(lines[:5]) + f"; worst ratio {worst:.2e}")
    k = t.k3(n, 0, 1, 2)
    report(abs(k) > 1e-4, f"toy third cumulants are genuinely nonzero: kappa_3(x0,x1,x2) = {k:.3e}")
    return t

def check_mixed(t):
    # three local tilts e^{-a cos(x_i)} at sites 0, m, n: third mixed difference of log Z = int_{[0,1]^3} kappa_3(U_0,U_m,U_n)
    a = 0.2; gs = np.linspace(0.005, 2, 400); ok = True; lines = []
    f = np.exp(-a*np.cos(t.x))
    def B(g):
        # U_i = a cos(x_i): |grad| <= a, |Hess| <= a; tilted measures have Hessian floor lowered by a
        l1, l2 = t.lam(g) - a, t.lam(2*g) - a
        if l1 <= 0 or l2 <= 0: return np.inf
        Om = (a + np.exp(2*g)*(t.tau3 + a)*a/l2)/(2*l1)
        return 2*a*(a*a/l1 + a*Om)/l1
    for n, m in ((2, 1), (3, 1), (4, 2), (6, 3), (8, 1)):
        def logZ(s1, s2, s3):
            ins = {}
            if s1: ins[0] = f
            if s2: ins[m] = f
            if s3: ins[n] = f
            return np.log(t.E(n, ins))
        mix = sum((-1)**(3 - s1 - s2 - s3)*logZ(s1, s2, s3) for s1, s2, s3 in itertools.product((0, 1), repeat=3))
        bnd = min(B(g)*np.exp(-g*n) for g in gs)
        ok &= abs(mix) <= bnd; lines.append(f"(0,{m},{n}): {abs(mix):.2e} <= {bnd:.2e}")
    report(ok, "Corollary 3B on the toy (third mixed difference of log Z, three tilts a = 0.2): " + "; ".join(lines))

def check_toy_full(t):
    """Theorem 3C' (per-slot weights): |kappa_3| <= 2 e^{2g} tau3 / (2 lambda'(g)^3) * e^{-g * Steiner}, only lambda'(g) > 0 needed."""
    n = 14; gs = np.linspace(0.005, 3, 600); ok = True; lines = []; worst = 0
    def Bf(g):
        l = t.lam(g); return np.inf if l <= 0 else np.exp(2*g)*t.tau3/l**3
    gmax = max(g for g in gs if t.lam(g) > 0)
    for a, b, c in [(0, 1, 2), (0, 5, 10), (2, 7, 12), (0, 7, 14), (1, 2, 13), (0, 13, 14)]:
        k = t.k3(n, a, b, c); bnd = min(Bf(g)*np.exp(-g*(c - a)) for g in gs)
        ok &= abs(k) <= bnd; worst = max(worst, abs(k)/bnd); lines.append(f"({a},{b},{c}): {abs(k):.2e} <= {bnd:.2e}")
    ks = [abs(t.k3(n, 0, 1, s)) for s in range(9, 14)]
    rate = -np.diff(np.log(ks)).min()
    report(ok and rate >= gmax, f"Theorem 3C' on the toy (full rate, admissible gamma up to {gmax:.3f} vs 3C's {gmax/2:.3f}): " + "; ".join(lines[:4]) + f"; worst ratio {worst:.1e}; true rate {rate:.3f} >= {gmax:.3f}")

def check_k4(t):
    """Evidence for the general-k claim: exact kappa_4 on the toy decays in the Steiner length at a rate above the HS rate."""
    n = 14; x = t.x
    def k4(sites):
        E = lambda d: t.E(n, d)
        m = {s: E({s: x}) for s in sites}
        c = {s: x - m[s] for s in sites}
        def Ec(ss):
            d = {}
            for s in ss: d[s] = d.get(s, 1)*c[s]
            return E(d)
        a, b, cc, dd = sites
        return Ec(sites) - Ec((a, b))*Ec((cc, dd)) - Ec((a, cc))*Ec((b, dd)) - Ec((a, dd))*Ec((b, cc))
    vals = [abs(k4((0, 1, 2, s))) for s in range(6, 14)]
    rate = -np.diff(np.log(vals)).min()
    gmax = max(g for g in np.linspace(0.005, 3, 600) if t.lam(g) > 0)
    v0 = abs(k4((0, 1, 2, 3)))
    report(v0 > 1e-5 and rate >= gmax, f"kappa_4 on the toy: kappa_4(x0,x1,x2,x3) = {v0:.2e} (nonzero), decay in the span {rate:.3f} per site >= full HS rate {gmax:.3f} (consistent with the general-k claim, not a proof)")

# ---------------------------------------------------------------- 5a. l-infinity norm of K^-1 (for Lemma P's mean shift)
def check_Kinv_inf():
    import check_wilson_integer_flat_kernel_20261213 as K80
    KK = {d: np.array(A, float)/4 for d, A in K80.kernel4().items()}
    vals = []
    for L in (6, 8):
        ks = 2*np.pi*np.arange(L)/L
        P = np.stack(np.meshgrid(ks, ks, ks, ks, indexing="ij"), -1).reshape(-1, 4)
        Kh = np.zeros((len(P), 45, 45), complex)
        for d, A in KK.items(): Kh += np.exp(1j*P@np.array(d))[:, None, None]*A
        lmin = np.linalg.eigvalsh(Kh).min()
        Gd = np.fft.fftn(np.linalg.inv(Kh).reshape(L, L, L, L, 45, 45), axes=(0, 1, 2, 3)).real/L**4
        vals.append(np.abs(Gd).sum(axis=(0, 1, 2, 3, 5)).max()); del Kh, Gd
    ok = lmin >= LAM and abs(vals[1] - vals[0]) < 0.05
    report(ok, f"flat ||K^-1||_(inf->inf) on the 6^4 / 8^4 torus: {vals[0]:.3f} / {vals[1]:.3f} (10^4: 22.242), lambda_min on the grid {lmin:.4f} >= 2/121; Lemma P uses 22.5")
    return 22.5

# ---------------------------------------------------------------- 5. Wilson constants
def jfun(t):
    u = 1.5*t/16; return (t*t/8)/(1-t*t/4) + 3*u/(1-u)

def wilson(c, b2T, b3T, Ginf):
    Mc = 4.424; S_off = 94.5
    rho = np.sqrt(14220)               # #93: per-bad-block cost e^{-10}
    s0 = 2*rho; w = 2*rho; rhoT = s0 + w   # smooth partition up to 2 rho, retraction saturates by 4 rho
    D2T, D3T = b2T/s0, b3T/s0**2
    out = []
    for name, R in (("flat", 0.0345), ("twisted", 0.0345/np.sqrt(2))):
        g2 = 0.0177 if name == "flat" else 0.0177/np.sqrt(np.sqrt(2))      # 2 gamma (sup weight)
        Cw = S_off if name == "flat" else S_off*np.sqrt(2)
        lam2 = LAM - Cw*(np.cosh(g2)-1); g = g2/2; lam1 = LAM - Cw*(np.cosh(g)-1)
        budget = lam2/2/np.exp(g2)
        def consts(beta):
            t = np.sqrt(3)*rhoT/(R*np.sqrt(beta))
            c1 = np.sqrt(beta)*8*Mc*t*t/(R*(1-2*t))            # |d_b (beta r_p)| per coordinate
            c2 = 2*27*Mc*t/(R*R*(1-3*t))                       # |d2_b (beta r_p)|
            c3 = 384*Mc/(R**3*(1-4*t))/np.sqrt(beta)            # |d3_b (beta r_p)|
            jj = jfun(t + 0.5)
            cJ1, cJ2, cJ3 = jj/(R/4)/np.sqrt(beta), 2*jj/(R/4)**2/beta, 6*jj/(R/4)**3/beta**1.5
            delta = 3*c['S']*c2 + 3*c['JS']*cJ2 + 3*c['N']*3*c1*D2T + 3*c['JN']*3*cJ1*D2T + 1/beta
            c3e = c3 + 9*c2*D2T + 3*c1*D3T
            cJ3e = cJ3 + 9*cJ2*D2T + 3*cJ1*D3T
            tau3 = np.sqrt(3*c['S']*c3e*9*c['Dmax']*c['S']*c3e) + np.sqrt(3*c['JS']*cJ3e*9*c['Jmax']*c['JS']*cJ3e) + beta**-1.5
            return t, delta, tau3, c1, cJ1
        lo, hi = 20.0, 60.0
        for _ in range(200):
            mid = (lo+hi)/2
            if consts(10**mid)[1] <= budget: hi = mid
            else: lo = mid
        beta = 10**hi; t, delta, tau3, c1, cJ1 = consts(beta)
        mshift = Ginf*(c['N']*c1 + c['JN']*cJ1)          # |E b_l| <= ||K^-1||_inf sup|d_k R(T b)|
        l1 = lam1 - np.exp(g)*delta; l2 = lam2 - np.exp(g2)*delta
        lam0 = LAM - delta
        tail = lam0*(rho - np.sqrt(3/lam0) - mshift)**2/2
        # three-body prefactor for corridor observables X_i = v.grad_{C_i} V: |g| <= 176+delta, H <= tau3
        # corridor observables per unit field: |grad| <= gx, |Hess| <= hx (quadratic part of the corridor terms)
        gx = hx = 176 + delta
        Om = (hx + np.exp(2*g)*tau3*gx/l2)/(2*l1)
        B3 = 2*(gx*(hx*gx/l1 + gx*Om))/l1                       # Theorem 3C, rate gamma = g2/2
        lf = l2                                                    # Theorem 3C': only lambda'(g2) is needed
        B3f = 2*(hx*gx*gx/lf**2 + (gx/lf)*(np.exp(g2)*hx + np.exp(2*g2)*tau3*gx/lf)/(2*lf)*gx)   # rate g2, Steiner tree
        out.append((name, beta, g, l1, l2, delta, tau3, tail, B3, mshift, g2, B3f))
        print(f"   {name:8s} beta >= 10^{np.log10(beta):.2f}: delta' = {delta:.2e}, tau3 = {tau3:.2e}, mean shift {mshift:.1e}, Lemma P tail e^-{tail:.1f} per link;"
              f" Thm 3C rate {g:.4f} prefactor {B3:.2e}; Thm 3C' rate {g2:.4f} (lambda' = {lf:.5f}) prefactor {B3f:.2e}")
    report(all(o[3] > 0 and o[4] > 0 and o[7] > 50 for o in out),
           f"constants: three-body decay rate {out[0][10]:.4f} (flat) / {out[1][10]:.4f} (twisted) per block of Steiner length (3C'; 3C gives half) at beta >= 10^{np.log10(out[0][1]):.2f} / 10^{np.log10(out[1][1]):.2f}; tails e^-{out[0][7]:.0f} per link after mean shift {out[0][9]:.1e}")

if __name__ == "__main__":
    c = check_counts()
    b2T, b3T = check_profile()
    check_identity()
    t = check_toy()
    check_toy_full(t)
    check_k4(t)
    check_mixed(t)
    Ginf = check_Kinv_inf()
    wilson(c, b2T, b3T, Ginf)
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}")
    sys.exit(1 if FAIL else 0)
