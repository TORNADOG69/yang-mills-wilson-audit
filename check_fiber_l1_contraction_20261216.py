#!/usr/bin/env python3
"""Checker for Fiber-L1-Contraction-2026-12-16.md (stacked on #160).

#91's tree bound pays, on every BKAR tree edge, a sum over all (|B|N)^2 coordinate pairs of the two windows, each pair
bounded by K e^{2mr} e^{-mL} times per-coordinate Cauchy bounds. Lemma C contracts the tree from the leaves with
sup-norm directions instead: every vertex costs eps (d/delta)^d and every edge costs max|G| = K e^{2mr} e^{-mL},
with no coordinate count. So #91's W = (|B|N)^2 K e^{2mr} becomes K e^{2mr}.

Lines:
  1. Lemma C1 (l1 gradient): sum_u |d_u f(b)| <= eps/delta for f analytic and bounded by eps on the strip (random tests).
  2. Lemma C on random trees, brute force over all index assignments: |contraction| <= prod eps (d/delta)^d prod max|G|.
  3. #91/#123 KP thresholds with W = K e^{2mr}: #123's 10^34.15 -> new value; #155 route's KP 10^29.35 -> new value.
  4. Flat coarse background (#150-#155 route, x = 0): with #160's cost at x = 0 and Lemma C; Case A/B conditions at the
     new eta.
  5. Coarse background (#157-#160): rerun of #160's self-consistent loop with Lemma C; Lemma G share.
Run: python3 check_fiber_l1_contraction_20261216.py   (about 3 minutes)
"""
import sys, os, math, itertools, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

FAIL = []
def report(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg); sys.stdout.flush()
    if not ok: FAIL.append(msg)

# ---------------- toy analytic functions ----------------
class ExpSum:
    """f(psi) = eps * sum_j a_j exp(i v_j . psi) / Z, Z = sum_j |a_j| exp(delta |v_j|_1). On the strip |Im psi_u| <= delta,
    |exp(i v.(psi + i chi))| = exp(-v.chi) <= exp(delta |v|_1), so sup |f| <= eps there."""
    def __init__(s, rng, n, J, eps, delta, scale):
        s.v = rng.normal(size=(J, n))*scale*rng.uniform(0.2, 1.0, size=(J, 1))
        s.a = rng.normal(size=J) + 1j*rng.normal(size=J)
        s.Z = float(np.sum(np.abs(s.a)*np.exp(delta*np.abs(s.v).sum(1)))); s.eps = eps
    def tensor(s, psi, d):
        """d-th derivative tensor at real psi, shape (n,)*d."""
        c = s.eps/s.Z*s.a*(1j**d)*np.exp(1j*s.v@psi)
        T = np.zeros((s.v.shape[1],)*d, complex)
        for j in range(len(c)):
            t = c[j]
            for _ in range(d): t = np.multiply.outer(t, s.v[j])
            T = T + t
        return T

def check_C1(trials=400, seed=1):
    rng = np.random.default_rng(seed); worst = 0.0
    for _ in range(trials):
        n = int(rng.integers(2, 12)); delta = float(rng.uniform(0.1, 3.0)); eps = 1.0
        f = ExpSum(rng, n, int(rng.integers(1, 6)), eps, delta, float(rng.uniform(0.1, 3.0))/delta)
        psi = rng.normal(size=n)*3
        worst = max(worst, np.abs(f.tensor(psi, 1)).sum()/(eps/delta))
    report(worst <= 1.0, f"Lemma C1 (l1 gradient by one-variable Cauchy along a phase direction): max sum_u |d_u f| / (eps/delta) = {worst:.4f} "
           f"over {trials} random strip-bounded functions")

def random_tree(rng, k):
    """Uniform labelled tree on k vertices from a random Pruefer code."""
    if k == 1: return []
    if k == 2: return [(0, 1)]
    code = list(rng.integers(0, k, size=k - 2)); deg = [1]*k
    for c in code: deg[c] += 1
    edges = []
    for c in code:
        leaf = min(i for i in range(k) if deg[i] == 1)
        edges.append((leaf, int(c))); deg[leaf] -= 1; deg[c] -= 1
    u, w = [i for i in range(k) if deg[i] == 1]
    edges.append((u, w)); return edges

def contraction(fs, psis, edges, Gs, n):
    """Brute force: sum over every index assignment (one index per edge end) of prod_l G_l[z_l, w_l] prod_x T_x[indices]."""
    k = len(fs); slots = {x: [] for x in range(k)}
    for e, (x, y) in enumerate(edges): slots[x].append((e, 0)); slots[y].append((e, 1))
    T = {x: fs[x].tensor(psis[x], len(slots[x])) for x in range(k)}
    tot = 0.0 + 0.0j
    for idx in itertools.product(range(n), repeat=2*len(edges)):
        val = 1.0 + 0.0j
        for e in range(len(edges)): val *= Gs[e][idx[2*e], idx[2*e + 1]]
        for x in range(k):
            val *= T[x][tuple(idx[2*e + s] for e, s in slots[x])]
        tot += val
    return tot, {x: len(slots[x]) for x in range(k)}

def check_C(trials=120, seed=2):
    rng = np.random.default_rng(seed); worst = 0.0; worst_crude = 0.0; tested = 0; adv = 0.0
    for t in range(trials):
        k = int(rng.integers(2, 6)); n = 3 if k >= 5 else int(rng.integers(2, 5))
        delta = float(rng.uniform(0.2, 2.0)); edges = random_tree(rng, k)
        fs = [ExpSum(rng, n, int(rng.integers(1, 4)), 1.0, delta, float(rng.uniform(0.3, 3.0))/delta) for _ in range(k)]
        psis = [rng.normal(size=n)*2 for _ in range(k)]
        if t % 3 == 0:
            Gs = [np.ones((n, n))*rng.uniform(0.5, 2) for _ in edges]           # aligned signs: worst case for l1 sums
        else:
            Gs = [rng.normal(size=(n, n)) for _ in edges]
        V, deg = contraction(fs, psis, edges, Gs, n)
        bound = np.prod([(deg[x]/delta)**deg[x] for x in range(k)])*np.prod([np.abs(G).max() for G in Gs])
        crude = bound*n**(2*len(edges))
        worst = max(worst, abs(V)/bound); worst_crude = max(worst_crude, abs(V)/crude); tested += 1
    # near-extremal case: one exponential per vertex with |v|_1 = d/delta, all v >= 0, G = ones
    for k in (2, 3, 4):
        n = 3; delta = 1.0; edges = random_tree(rng, k); deg = {x: 0 for x in range(k)}
        for x, y in edges: deg[x] += 1; deg[y] += 1
        fs = []
        for x in range(k):
            f = ExpSum(rng, n, 1, 1.0, delta, 1.0); f.v = np.full((1, n), deg[x]/(delta*n)); f.a = np.array([1.0 + 0j])
            f.Z = float(np.exp(delta*np.abs(f.v).sum())); fs.append(f)
        V, _ = contraction(fs, [np.zeros(n)]*k, edges, [np.ones((n, n))]*len(edges), n)
        bound = np.prod([(deg[x]/delta)**deg[x] for x in range(k)])
        adv = max(adv, abs(V)/bound)
    report(worst <= 1.0 and adv > 0.01, f"Lemma C (tree contraction from the leaves with sup-norm directions): over {tested} random trees "
           f"(k <= 5 vertices, n <= 4 coordinates per window, brute force over all index assignments) max |V| / "
           f"(prod eps (d/delta)^d prod max|G|) = {worst:.3f}; #91's crude bound (x n^(2(k-1))) is loose by >= {1/worst_crude:.1e} on "
           f"these; near-extremal family reaches {adv:.3f} of the new bound (prod e^-d)")

# ---------------- KP thresholds ----------------
import check_fiber_multistep_interface_20261216 as MI
TR, S, SS = MI.TR, MI.S, MI.SS
def lref_W(m1, K1, dfl, R, delta, nfac, rhoT=238.6):
    """#91's KP condition as coded in #155's lref_delta, with W = nfac K1 e^{2 m1} (nfac = (|B|N)^2 = (81*135)^2 in #91/#123,
    nfac = 1 with Lemma C)."""
    M = 4.42; NPL = 45*18; NPIV = 4; NLINK = 45
    r = np.arange(0, 400000); cnt = (2*r + 1.0)**4 - np.maximum(2*r - 1.0, 0)**4
    s1 = float((cnt*(1 + r)*np.exp(-delta*r)).sum())
    Wc = nfac*K1*math.exp(2*m1); coef = 8*math.e**2*Wc*s1/dfl**2
    def epsf(beta):
        t = math.sqrt(3)*rhoT/(R*math.sqrt(beta))
        return math.expm1(NPL*M*t**3/(1 - t) + (NPIV*0.439 + NLINK*4.1e-4)*t**2), t
    lo, hi = 5.0, 80.0
    for _ in range(200):
        mid = (lo + hi)/2; e_, t_ = epsf(10**mid)
        if t_ < 0.5 and math.e*coef*e_ <= 0.5 and e_*math.e/(1 - math.e*coef*e_) <= 0.5: hi = mid
        else: lo = mid
    return hi
NOLD = (81*135)**2

def check_kp():
    a_old = lref_W(TR.m123, TR.K123, SS.DF, 0.0345, TR.m123/2, NOLD); a_new = lref_W(TR.m123, TR.K123, SS.DF, 0.0345, TR.m123/2, 1)
    b_old = lref_W(MI.GS, 1/MI.LSC, SS.DF - 0.03, 0.0345, 0.04, NOLD); b_new = lref_W(MI.GS, 1/MI.LSC, SS.DF - 0.03, 0.0345, 0.04, 1)
    ref = MI.lref_delta(MI.GS, 1/MI.LSC, SS.DF - 0.03, 0.0345, 0.04)
    report(abs(a_old - TR.BP) < 1e-9 and abs(b_old - ref) < 1e-9 and abs(a_old - 34.15) < 0.02,
           f"#91 KP threshold with W = K e^(2mr) (Lemma C): #123's constants 10^{a_old:.2f} -> 10^{a_new:.2f}; #155 route's constants "
           f"(rate 0.1, K 14.5, delta 0.04) 10^{b_old:.2f} -> 10^{b_new:.2f}, i.e. -log10((81*135)^2) = -{math.log10(NOLD):.2f} decades")
    return a_old, a_new

def patch():
    MI.lref_delta = lambda m1, K1, dfl, R, delta, rhoT=238.6: lref_W(m1, K1, dfl, R, delta, 1, rhoT)

# ---------------- flat coarse background ----------------
CW = 1075/168                              # #160: 2KM = 1075/168 exactly (same units as #160 line 7: CB0 = CW (1 + 1e-6)/(cos T - theta)^2)
THETA = 1e-4; GAMMA = 106.0
def flat_route():
    """x = 0: background links are the identity, omega = mu = 0, so #160's negative Bregman shares vanish (they are
    proportional to omega). Case B: 12^2 eps1^2 Gamma = theta eta (no mu term), cost >= delta^2 (cos T - theta)^2/CW.
    Case A: cost >= eps1^2/10 needs >= eta^2/C_B, i.e. eps1 >= eta sqrt(10/C_B)."""
    base = S.C_bad; res = []
    for R in (0.0345, 0.0345/math.sqrt(2)):
        eta = 1e-12
        for _ in range(40):
            e1 = math.sqrt(THETA*eta/(12.0001**2*GAMMA)); T = 12.0001*e1
            CB = CW*(1 + 1e-6)/(math.cos(T) - THETA)**2
            S.C_bad = CB; r = MI.route_dt(0.04, 0.0, R)[0]; S.C_bad = base
            eta_new = r['rc']/math.sqrt(10**r['logb'])
            if abs(eta_new - eta) < 1e-9*eta: break
            eta = eta_new
        res.append((r['logb'], CB, e1/eta, math.sqrt(10/CB), r['dstar'], r['rc']))
    return res

def check_flat(kp):
    base = S.C_bad
    S.C_bad = base; old = (MI.route_dt(0.04, 0.0, 0.0345)[0]['logb'], MI.route_dt(0.04, 0.0, 0.0345/math.sqrt(2))[0]['logb'])
    patch()
    mid = (MI.route_dt(0.04, 0.0, 0.0345)[0]['logb'], MI.route_dt(0.04, 0.0, 0.0345/math.sqrt(2))[0]['logb'])
    (lf, CB, rf, need, ds, rc), (lt, _, rt, _, _, rct) = flat_route()
    ok = rf >= need and rt >= need and lt < 31.1 and abs(old[1] - 41.47) < 0.01
    report(ok, f"flat coarse background (x = 0, #155's route, delta 0.04, tau 0): #155 10^{old[0]:.2f} / 10^{old[1]:.2f}; with Lemma C "
           f"(#93's flat cost) 10^{mid[0]:.2f} / 10^{mid[1]:.2f}; with #160's cost at x = 0 (C_bad {CB:.3f}, Case A margin eps1/eta "
           f"{rf:.2f} flat, {rt:.2f} twisted, need {need:.2f}) 10^{lf:.2f} flat / 10^{lt:.2f} twisted, d* {ds}")
    return lf, lt

# ---------------- coarse background ----------------
def delta_neg(C, K, om, d0s, NC):
    """#160 checker section 7, copied: #159's negative Bregman terms over a bad block's cost delta^2/C."""
    corr = C*0.5*om*K['c20']*NC; best = None
    for d0, c2 in d0s.items():
        tay = C*0.5*om*c2*(2*K['nB'] + K['nout'])*(1/(1 - d0**2/24))**2
        lin = (576*om*K['nlk']*math.pi/2 + C*om*K['c1']*(K['nB'] + K['nout']*1e-11/d0))/d0 if d0 > 1e-6 else math.inf
        kept = tay if lin == math.inf else max(tay, lin)
        if best is None or kept < best[0]: best = (kept, d0, tay, lin)
    return corr, best

def bg_at(xi, BR):
    om = BR.OMEGA[xi]; K = BR.check_constants(xi, BR.USTAR[xi]); ksum = 1.0      # #160: max sum |kappa| = 1 (exact)
    mu = (5*om + ksum*math.sqrt(3)*xi)/(1 - 7.4e-4)
    CA = 1440*1.0002*math.pi**2/4
    cA, kA = delta_neg(CA, K, om, K['tab'], BR.NC_96); dA = cA + kA[0]
    eta = xi/10
    e1 = (-1272*mu + math.sqrt((1272*mu)**2 + 4*12.0001*1272*THETA*eta))/(2*12.0001*1272); T = mu + 12.0001*e1
    CB0 = CW*(1 + 1e-6)/(math.cos(T) - THETA)**2
    cB, kB = delta_neg(CB0, K, om, {12.0001*e1: K['c20']*1.0001}, BR.NC_96); dBB = cB + kB[0]; CB = CB0/(1 - dBB)
    netA = (1 - dA)*e1**2/10
    return dict(K=K, om=om, mu=mu, dA=dA, e1=e1, CB=CB, dBB=dBB, netA=netA, eta=eta)

def check_background():
    """#160's costs with Lemma C. #160's Case A negative Bregman share is proportional to omega (not to eta), so it caps the
    coarse radius: it is 0.81 at |x| <= 1.8e-12 and above 1 at 4e-12. With xi = 1.8e-12 and eta <= xi/10 the step needs
    beta >= (10 rho_c/xi)^2 whatever the KP threshold: Lemma C does not move the background step, which is now limited
    only by the coarse radius. Lemma G share (1/sqrt(beta)) with #160's Lemma H' gradient."""
    import check_fiber_background_bregman_20261216 as BR
    far = bg_at(max(BR.OMEGA), BR); xi = min(BR.OMEGA); b = bg_at(xi, BR); eta = b['eta']; CB = b['CB']
    base = S.C_bad; S.C_bad = CB
    rf = MI.route_dt(0.04, 0.0, 0.0345)[0]; rt = MI.route_dt(0.04, 0.0, 0.0345/math.sqrt(2))[0]; S.C_bad = base
    lxf = 2*math.log10(10*rf['rc']/xi); lxt = 2*math.log10(10*rt['rc']/xi)
    lbf, lbt = max(rf['logb'], lxf), max(rt['logb'], lxt)
    K = b['K']; lam = 0.1047 - 0.0063; half = 0.5*K['c3']/lam; gradH = 4.2e-6          # #160 Lemma H'
    nsum = 1.0 + sum(((2*d + 1)**4 - (2*d - 1)**4)*math.exp(-0.07*d) for d in range(1, 40000))
    kapD = 135*nsum*155.9; ga = gradH + 176*kapD*(gradH + half) + half
    shareG = CB*BR.NC_96*math.sqrt(3)*ga/math.sqrt(10**lbt)/rt['rc']
    ok = b['netA'] >= eta**2/CB and b['dA'] < 1 and far['dA'] > 1 and b['dBB'] < 0.01 and shareG < 0.01 and lbt <= 39.12 and lxt > rt['logb']
    report(ok, f"coarse background (#157-#160): Case A negative share {b['dA']:.3f} at |x| <= {xi:.1e}, {far['dA']:.2f} at "
           f"{max(BR.OMEGA):.0e} (fails), so the radius stays at {xi:.1e}; with Lemma C the KP route alone would give 10^{rf['logb']:.2f} / "
           f"10^{rt['logb']:.2f}, but 10 rho_c/sqrt(beta) <= {xi:.1e} needs 10^{lxf:.2f} / 10^{lxt:.2f}: background step unchanged at "
           f"10^{lbf:.2f} flat / 10^{lbt:.2f} twisted, now limited only by the coarse radius (C_bad {CB:.3f}, net Case A "
           f"{b['netA']/eta**2:.0f} eta^2, Case B share {b['dBB']:.1e}, Lemma G share {shareG:.1e})")
    return lbf, lbt

if __name__ == "__main__":
    t0 = time.time()
    check_C1(); check_C()
    kp = check_kp()
    lf, lt = check_flat(kp)
    check_background()
    print(f"\n{'ALL PASS' if not FAIL else str(len(FAIL)) + ' FAIL'}  ({time.time() - t0:.0f} s)")
    sys.exit(1 if FAIL else 0)
